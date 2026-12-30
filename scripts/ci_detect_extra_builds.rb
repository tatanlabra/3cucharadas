#!/usr/bin/env ruby
# frozen_string_literal: true

require 'date'
require 'json'
require 'optparse'
require 'time'
require 'yaml'

# Detecta de forma determinista y fail-closed si el árbol fuente tiene posts con
# fecha futura (_posts/) o borradores publicables (_drafts/) que justifiquen
# ejecutar los builds extra `--future` y `--drafts --future` en GitLab CI.
module CiExtraBuilds
  CONTENT_EXTENSIONS = %w[.md .markdown .html].freeze
  FRONT_MATTER_RE = /\A---\r?\n(.*?)\r?\n---(?:\r?\n|\z)/m.freeze
  FILENAME_DATE_RE = /\A(\d{4})-(\d{2})-(\d{2})-/.freeze

  def self.parse_front_matter(path)
    content = File.read(path, encoding: 'UTF-8')
    match = FRONT_MATTER_RE.match(content)
    return { status: :none, data: {} } unless match

    data = YAML.safe_load(match[1], permitted_classes: [Date, Time], aliases: true)
    data = {} if data.nil?
    raise 'front matter is not a mapping' unless data.is_a?(Hash)

    { status: :ok, data: data }
  rescue StandardError => error
    { status: :error, error: error.message }
  end

  def self.extract_post_time(path, data)
    raw = data['date']
    if raw.is_a?(Time)
      return raw.utc
    elsif raw.is_a?(Date)
      return Time.utc(raw.year, raw.month, raw.day, 23, 59, 59)
    elsif raw.is_a?(String) && !raw.strip.empty?
      str = raw.strip
      return Time.parse(str).utc if str.include?(':')

      parsed = Date.iso8601(str)
      return Time.utc(parsed.year, parsed.month, parsed.day, 23, 59, 59)
    end

    basename = File.basename(path)
    if (m = FILENAME_DATE_RE.match(basename))
      return Time.utc(m[1].to_i, m[2].to_i, m[3].to_i, 23, 59, 59)
    end

    nil
  rescue ArgumentError
    :parse_error
  end

  def self.content_files(dir)
    return [] unless Dir.exist?(dir)

    Dir.glob(File.join(dir, '**', '*')).select do |path|
      File.file?(path) && CONTENT_EXTENSIONS.include?(File.extname(path).downcase)
    end.sort
  end

  def self.inspect_root(root, now: Time.now.utc)
    now_utc = now.utc
    future_posts = []
    publishable_drafts = []
    parse_errors = []

    content_files(File.join(root, '_posts')).each do |path|
      rel = path.delete_prefix("#{root}/")
      fm = parse_front_matter(path)
      if fm[:status] == :error
        parse_errors << "#{rel}: #{fm[:error]}"
        future_posts << rel
        next
      end
      next if fm[:data]['published'] == false

      post_time = extract_post_time(path, fm[:data])
      if post_time == :parse_error
        parse_errors << "#{rel}: invalid date"
        future_posts << rel
      elsif post_time && post_time > now_utc
        future_posts << rel
      end
    end

    content_files(File.join(root, '_drafts')).each do |path|
      rel = path.delete_prefix("#{root}/")
      fm = parse_front_matter(path)
      if fm[:status] == :error
        parse_errors << "#{rel}: #{fm[:error]}"
        publishable_drafts << rel
        next
      end
      next if fm[:data]['published'] == false

      publishable_drafts << rel
    end

    {
      future_posts: future_posts,
      publishable_drafts: publishable_drafts,
      parse_errors: parse_errors,
      run_future: !future_posts.empty?,
      run_drafts: !publishable_drafts.empty?
    }
  end
end

if __FILE__ == $PROGRAM_NAME
  options = {
    root: File.expand_path('..', __dir__),
    check: nil,
    now: Time.now.utc,
    json: false
  }

  OptionParser.new do |opts|
    opts.on('--root PATH', 'Raíz del repositorio Jekyll') { |v| options[:root] = File.expand_path(v) }
    opts.on('--check MODE', %w[future drafts], 'Devuelve RUN o SKIP para future o drafts') { |v| options[:check] = v }
    opts.on('--now ISO8601', 'Timestamp UTC de referencia') { |v| options[:now] = Time.iso8601(v).utc }
    opts.on('--json', 'Salida JSON completa') { options[:json] = true }
  end.parse!
  abort 'Unexpected arguments' unless ARGV.empty?

  result = CiExtraBuilds.inspect_root(options[:root], now: options[:now])

  if options[:json]
    puts JSON.pretty_generate(result)
  elsif options[:check] == 'future'
    warn "ci_detect_extra_builds[future]: #{result[:future_posts].length} future post(s)"
    puts(result[:run_future] ? 'RUN' : 'SKIP')
  elsif options[:check] == 'drafts'
    warn "ci_detect_extra_builds[drafts]: #{result[:publishable_drafts].length} publishable draft(s)"
    puts(result[:run_drafts] ? 'RUN' : 'SKIP')
  else
    abort 'Specify --check future|drafts or --json'
  end
end
