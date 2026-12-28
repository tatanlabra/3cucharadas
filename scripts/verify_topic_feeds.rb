#!/usr/bin/env ruby
# frozen_string_literal: true

require "rexml/document"
require "rexml/xpath"
require "time"
require "yaml"

site_dir = File.expand_path(ARGV[0] || "_site")
abort "Site directory does not exist: #{site_dir}" unless Dir.exist?(site_dir)

REPO_ROOT = File.expand_path("..", __dir__)
RFC822_STRICT_RE = /\A(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4} \d{2}:\d{2}:\d{2} [+-]\d{4}\z/

def valid_rfc822?(raw)
  return false unless RFC822_STRICT_RE.match?(raw)
  Time.rfc2822(raw)
  true
rescue ArgumentError
  false
end

def load_source_qgis_map(repo_root)
  map = {}
  Dir.glob(File.join(repo_root, "_posts", "**", "*-en.md")).each do |path|
    text = File.read(path, encoding: "UTF-8")
    m = text.match(/\A---\s*\n(.*?)\n---/m)
    next unless m
    fm = YAML.safe_load(m[1], permitted_classes: [Date, Time]) || {}
    next unless fm.is_a?(Hash)
    permalink = fm["permalink"].to_s
    slug = File.basename(path, ".md").sub(/\A\d{4}-\d{2}-\d{2}-/, "").sub(/-en\z/, "")
    key = permalink.empty? ? slug : permalink.sub(%r{\A/}, "").sub(%r{/\z}, "")
    tags = Array(fm["tags"]).map { |t| t.to_s.downcase }
    dist = fm["distribution"].is_a?(Hash) ? fm["distribution"] : {}
    entorno = fm["entorno"].to_s
    is_qgis = tags.include?("qgis") || dist["qgis"] == true || entorno.match?(/\bQGIS\b/i)
    map[key] = is_qgis
    map[slug] = is_qgis
  end
  map
end

ATOM_NS = { "atom" => "http://www.w3.org/2005/Atom" }.freeze
BASE_URL = "https://3cucharadas.cl"
EN_PREFIX = "#{BASE_URL}/en/"
MAX_DESCRIPTION_CHARS = 1200

FEEDS = {
  "geo" => "feed-geo.xml",
  "python" => "feed-python.xml",
  "r" => "feed-r.xml",
}.freeze

parsed_items = {}
errors = []

FEEDS.each do |topic, filename|
  path = File.join(site_dir, filename)
  localized_copy = File.join(site_dir, "en", filename)

  if File.exist?(localized_copy)
    errors << "#{filename}: localized duplicate exists at en/#{filename}"
  end

  unless File.file?(path)
    errors << "#{filename}: missing file at #{path}"
    next
  end

  xml_text = File.read(path, encoding: "UTF-8")
  begin
    doc = REXML::Document.new(xml_text)
  rescue REXML::ParseException => e
    errors << "#{filename}: invalid XML (#{e.message.lines.first.to_s.strip})"
    next
  end

  channel = REXML::XPath.first(doc, "/rss/channel")
  unless channel
    errors << "#{filename}: missing /rss/channel root structure"
    next
  end

  expected_self = "#{BASE_URL}/#{filename}"
  self_href = REXML::XPath.first(channel, "atom:link[@rel='self']", ATOM_NS)&.attributes&.[]("href")
  if self_href != expected_self
    errors << "#{filename}: atom:link[@rel='self'] is #{self_href.inspect}, expected #{expected_self.inspect}"
  end

  language = REXML::XPath.first(channel, "language")&.text.to_s.strip
  if language != "en"
    errors << "#{filename}: <language> is #{language.inspect}, expected \"en\""
  end

  last_build = REXML::XPath.first(channel, "lastBuildDate")&.text.to_s.strip
  unless valid_rfc822?(last_build)
    errors << "#{filename}: <lastBuildDate> is not strict RFC 822 (#{last_build.inspect})"
  end

  items = REXML::XPath.match(channel, "item")
  if items.empty?
    errors << "#{filename}: feed has 0 <item> entries (vacuous)"
    next
  end

  feed_records = []
  items.each_with_index do |item, idx|
    title = REXML::XPath.first(item, "title")&.text.to_s.strip
    link = REXML::XPath.first(item, "link")&.text.to_s.strip
    guid = REXML::XPath.first(item, "guid")&.text.to_s.strip
    pub_date = REXML::XPath.first(item, "pubDate")&.text.to_s.strip
    description = REXML::XPath.first(item, "description")&.text.to_s.strip
    categories = REXML::XPath.match(item, "category").map { |c| c.text.to_s.strip }

    unless valid_rfc822?(pub_date)
      errors << "#{filename} item[#{idx}] (#{link}): <pubDate> is not strict RFC 822 (#{pub_date.inspect})"
    end

    content_el = item.elements.find do |el|
      el.expanded_name == "content:encoded" || (el.prefix == "content" && el.name == "encoded")
    end
    if topic == "r"
      # feed-r.xml uses full-content RSS (content:encoded) for R-bloggers compatibility.
      if content_el.nil? || content_el.text.to_s.strip.empty?
        errors << "#{filename} item[#{idx}] (#{link}): missing or empty <content:encoded> required for R-bloggers"
      else
        html_body = content_el.text.to_s
        if html_body.match?(/(?:src|href|poster)="\/(?!\/)/)
          errors << "#{filename} item[#{idx}] (#{link}): relative asset/link URL leaked inside <content:encoded>"
        end
        if html_body.include?("fc-bubble") || html_body.include?("fc-gloss-hint")
          errors << "#{filename} item[#{idx}] (#{link}): interactive gloss markup leaked inside <content:encoded>"
        end
        if html_body.match?(/<style\b/i) || html_body.include?("bho-video--dark") || html_body.include?("cinema-trigger") || html_body.include?("cinema-bar")
          errors << "#{filename} item[#{idx}] (#{link}): theme <style>, dark video, or cinema toolbar leaked inside <content:encoded>"
        end
        html_body.scan(/<img\b[^>]*\ssrc="#{Regexp.escape(BASE_URL)}(\/assets\/[^"]+)\.svg"/i).each do |m|
          rel_png = "#{m[0].sub(%r{\A/}, "")}.png"
          if File.file?(File.join(REPO_ROOT, rel_png)) || link.include?("bayes-hiperparametros-r")
            errors << "#{filename} item[#{idx}] (#{link}): SVG <img src> inside <content:encoded> despite PNG fallback (#{rel_png})"
          end
        end
      end
    elsif !content_el.nil?
      errors << "#{filename} item[#{idx}] (#{link}): forbidden <content:encoded> present"
    end

    unless link.start_with?(EN_PREFIX)
      errors << "#{filename} item[#{idx}]: <link> must start with #{EN_PREFIX} (got #{link.inspect})"
    end
    unless guid.start_with?(EN_PREFIX)
      errors << "#{filename} item[#{idx}]: <guid> must start with #{EN_PREFIX} (got #{guid.inspect})"
    end

    if link.include?("utm_") || guid.include?("utm_") || description.include?("utm_")
      errors << "#{filename} item[#{idx}] (#{link}): contains forbidden utm_ parameter"
    end

    if description.empty?
      errors << "#{filename} item[#{idx}] (#{link}): <description> is empty"
    elsif description.length > MAX_DESCRIPTION_CHARS
      errors << "#{filename} item[#{idx}] (#{link}): <description> length #{description.length} exceeds #{MAX_DESCRIPTION_CHARS}"
    end

    unless !link.empty? && description.include?(link)
      errors << "#{filename} item[#{idx}] (#{link}): <description> does not contain canonical <link>"
    end

    feed_records << {
      title: title,
      link: link,
      guid: guid,
      categories: categories,
    }
  end

  parsed_items[topic] = feed_records
end

if parsed_items["geo"]
  geo_items = parsed_items["geo"]
  qgis_map = load_source_qgis_map(REPO_ROOT)

  geo_items.each do |it|
    rel = it[:link].delete_prefix(EN_PREFIX).sub(%r{/\z}, "")
    slug = rel.split("/").last.to_s
    expected_qgis = qgis_map.key?(rel) ? qgis_map[rel] : qgis_map[slug]
    if expected_qgis.nil?
      errors << "feed-geo.xml: could not resolve source metadata for #{it[:link]}"
    elsif expected_qgis && !it[:categories].include?("QGIS")
      errors << "feed-geo.xml: #{rel} declares QGIS in source but lacks literal <category>QGIS</category>"
    elsif !expected_qgis && it[:categories].include?("QGIS")
      errors << "feed-geo.xml: #{rel} does not declare QGIS in source but unexpectedly emits <category>QGIS</category>"
    end
  end

  fronteras = geo_items.find { |it| it[:link].include?("fronteras-chile") }
  if fronteras.nil?
    errors << "feed-geo.xml: missing fronteras-chile item"
  elsif !fronteras[:categories].include?("QGIS")
    errors << "feed-geo.xml: fronteras-chile missing literal <category>QGIS</category> (has #{fronteras[:categories].inspect})"
  end
end

if parsed_items["r"]
  r_items = parsed_items["r"]
  unless r_items.any? { |it| it[:link].include?("fronteras-chile") }
    errors << "feed-r.xml: missing fronteras-chile item"
  end
  if r_items.any? { |it| it[:link].include?("nushell") }
    errors << "feed-r.xml: nushell post leaked into R feed"
  end
end

if parsed_items["python"]
  py_items = parsed_items["python"]
  expected_py = %w[fronteras-chile avaluo-vulnerabilidad bayes-hiperparametros]
  expected_py.each do |slug|
    unless py_items.any? { |it| it[:link].include?(slug) }
      errors << "feed-python.xml: missing expected item matching #{slug}"
    end
  end
  if py_items.any? { |it| it[:link].include?("ai-quota-hud-kde") }
    errors << "feed-python.xml: ai-quota-hud-kde leaked into Python-focused feed"
  end
  if py_items.length != 3
    errors << "feed-python.xml: expected 3 items, got #{py_items.length} (#{py_items.map { |i| i[:link] }.join(', ')})"
  end
end

unless errors.empty?
  warn "Topic feeds verification FAILED (#{errors.length} error(s)):"
  errors.each { |err| warn "  - #{err}" }
  exit 1
end

summary = FEEDS.keys.map { |k| "#{FEEDS[k]}=#{parsed_items[k].length}" }.join(", ")
puts "Topic feeds verification PASSED: #{summary}"
