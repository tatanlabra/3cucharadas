#!/usr/bin/env ruby
# frozen_string_literal: true

# Numeric consistency only, not semantic equivalence or publication verification.
# Explicit scope is required: REF or --all-declared (metadata-backed packages).
# Legacy ref-prefixed MD/HTML remain supported. Headings and fenced code in
# social Markdown are editorial scaffolding, excluded as in the historical gate.
require "set"
require "yaml"
require "json"
require "date"
require "bigdecimal"
require "optparse"

module DiffusionCoherence
  # Historical exclusions: dates, single-digit counts and common media sizes.
  # These limits are reported; this gate never proves every numeric claim.
  IGNORE = /\A(?:19|20)\d\d\z|\A0?\d\z|\A(?:1080|1350|1200|630|1600|900|640|360|280|300|500)\z/
  ADMIN = /\A(?:00-metadata|README|QA|AUDITORIA)(?:\.|\z)/i
  PRESENTATIONAL = /\s(?:media|style|sizes|srcset|width|height|viewBox)\s*=\s*(?:"[^"]*"|'[^']*')/i
  # Explicit historical filename alias; post lookup always uses its exact ref.
  LEGACY_PIECE_NAMES = { "multiagente-penta-agent-memoria-gobernada-poc" => "multiagente-penta-agent-memoria-gobernada" }.freeze
  EXTENSIONS = %w[.md .html .txt .json].freeze
  # These are the only methodological annexes authorized as numeric source for
  # their respective diffusion packages. The annex has its own ref, so a broad
  # ref lookup would silently miss it (or admit unrelated pages).
  THESIS_ANNEXES = {
    "replica-tesis-establecimientos-educacionales" => {
      ref: "tesis-post1-anexo-metodologico",
      paths: { "es" => "_pages/tesis-post1-anexo-metodologico.md", "en" => "_pages/tesis-post1-anexo-metodologico-en.md" }
    },
    "extender-tesis-no-es-agregar-anos" => {
      ref: "tesis-post2-anexo-metodologico",
      paths: { "es" => "_pages/tesis-post2-anexo-metodologico.md", "en" => "_pages/tesis-post2-anexo-metodologico-en.md" }
    },
    "costos-cierre-escolar-trayectorias" => {
      ref: "tesis-post3-anexo-metodologico",
      paths: { "es" => "_pages/tesis-post3-anexo-metodologico.md", "en" => "_pages/tesis-post3-anexo-metodologico-en.md" }
    },
    "cierre-escolar-educacion-superior-causal-ml" => {
      ref: "tesis-post4-anexo-metodologico",
      paths: { "es" => "_pages/tesis-post4-anexo-metodologico.md", "en" => "_pages/tesis-post4-anexo-metodologico-en.md" }
    },
    "vaciamiento-escolar-reconversion-cuidados" => {
      ref: "tesis-post5-anexo-metodologico",
      paths: { "es" => "_pages/tesis-post5-anexo-metodologico.md", "en" => "_pages/tesis-post5-anexo-metodologico-en.md" }
    }
  }.freeze

  def self.front_and_body(path)
    raw = File.read(path)
    match = raw.match(/\A---\s*\n(.*?)^---\s*$\n?/m)
    return [{}, raw] unless match
    front = YAML.safe_load(match[1], permitted_classes: [Date, Time], aliases: false) || {}
    raise "front matter inválido: #{path}" unless front.is_a?(Hash)
    [front, raw[match.end(0)..]]
  end

  # A post body read as prose: presentational attribute values and code are
  # markup or literals, not locale numbers (<source media="(max-width: 47.99em)">,
  # `=C2>2.5`). alt and visible text keep counting.
  def self.prose(body)
    body.gsub(/<(style|script)\b[^>]*>.*?<\/\1>/im, " ").gsub(/^```.*?^```[^\n]*$/m, " ").gsub(/`[^`\n]*`/, " ").gsub(PRESENTATIONAL, " ")
  end

  def self.number(token, lang = nil)
    token = token.gsub(/[\u00a0\u202f ]/, "")
    # Version-like tokens remain literal: 4.5.3 is not decimal 453.
    return "literal:#{token}" if token.count(".") > 1 && !token.include?(",") && !token.match?(/\A\d{1,3}(?:\.\d{3})+\z/)
    return "literal:#{token}" if token.count(",") > 1 && !token.include?(".") && !token.match?(/\A\d{1,3}(?:,\d{3})+\z/)
    decimal = lang.to_s.start_with?("es") ? "," : lang.to_s.start_with?("en") ? "." : nil
    if token.match?(/\A0[.,]\d+\z/)
      separator = token[1]
      puts "NORMALIZE decimal #{token} (#{lang})" if decimal && separator != decimal
      decimal = separator
    end
    if token.include?(".") && token.include?(",")
      decimal ||= token.rindex(".") > token.rindex(",") ? "." : ","
    elsif token.match?(/[.,]/)
      separator = token.include?(",") ? "," : "."
      # Locale-free bilingual Markdown: 0.xxx is decimal; repeated groups of
      # three are thousands. Explicit language disambiguates 1.234 vs 1,234.
      decimal ||= if token.match?(/\A0[.,]/) || !token.match?(/\A\d{1,3}(?:[.,]\d{3})+\z/)
                    separator
                  end
    end
    if decimal && token.include?(decimal == "." ? "," : ".")
      grouping = decimal == "." ? "," : "."
      integer = token.split(decimal).first
      if integer.include?(grouping) && !integer.match?(/\A\d{1,3}(?:#{Regexp.escape(grouping)}\d{3})+\z/)
        raise "separador incompatible con idioma #{lang}: #{token}"
      end
    end
    clean = token.gsub(/[.,]/) { |s| s == decimal ? "." : "" }
    BigDecimal(clean).to_s("F").sub(/\.0+\z/, "").sub(/(\.\d*?)0+\z/, '\\1')
  end

  def self.numbers(text, lang = nil)
    # TeX decimal braces are punctuation, not distinct numeric tokens.
    text = text.gsub(/\{([.,])\}/, '\\1').gsub(%r{https?://[^\s<>]+}, "")
    # Two-component software/protocol versions (RSS 2.0, QGIS 4.4, Python 3.11),
    # release tags (v3.2), and Creative Commons license slugs (cc-by-nc-2.5,
    # cc-by-4.0) are identifiers, not Spanish decimals. Normalize them to the
    # literal-version branch, without capturing measurements followed by units
    # such as "Python 9.11 s".
    text = text.gsub(/\b(?:RSS|QGIS|Python)\s+(\d+)\.(\d+)\b(?!\s*(?:ms|s|%|×|x|segundos?|seconds?)\b)/i, '\\1.\\2.0')
    text = text.gsub(/\bv(\d+)\.(\d+)\b/i, 'v-tag-\\1.\\2.0')
    text = text.gsub(/\bcc-(?:by|zero)(?:-[a-z]+)*-(\d+)\.(\d+)\b/i, 'cc-license-\\1.\\2.0')
    # Quoted Spanish Chilean statutory titles inside English posts (e.g.,
    # "Ley N.º 21.805") use dot thousands separators, not English decimals.
    text = text.gsub(/\bLey\s+(?:N\.º\s*)?(\d{1,2})\.(\d{3})\b/i, 'Ley \1\2')
    text.scan(/\d+(?:[.,]\d+)*(?:[\u00a0\u202f]\d{3})*/).map { |n| number(n, lang) }
        .reject { |n| n.match?(IGNORE) }.to_set
  end

  def self.copy_parts(path, lang)
    text = File.read(path)
    raise "copy vacío: #{path}" if text.strip.empty?
    if File.basename(path) == "reddit-target.md"
      labels = ["TÍTULO PROVISIONAL", "URL PROPUESTA", "PRIMER COMENTARIO PROPUESTO"]
      sections = labels.map do |label|
        match = text.match(/^#{Regexp.escape(label)}:\s*\n(.*?)(?=^[A-ZÁÉÍÓÚÑ ][A-ZÁÉÍÓÚÑ ]+:\s*$|\z)/m)
        raise "sección publicable ausente: #{label} en #{path}" unless match
        raise "sección publicable vacía: #{label} en #{path}" if match[1].strip.empty?
        match[1]
      end
      puts "EXTRACTION #{path}: título, URL y primer comentario; reglas y recordatorios son notas operativas"
      return [[sections.join("\n"), nil]]
    end
    if path.end_with?(".json")
      data = JSON.parse(text)
      # Current social.json contract: localized public copy, not metadata values.
      unless data.is_a?(Hash) && !data.empty? && data.keys.all? { |k| %w[es en].include?(k) } && data.values.all? { |v| v.is_a?(String) && !v.strip.empty? }
        raise "JSON de copy no reconocido: #{path}; declarar extracción antes de afirmar cobertura"
      end
      return data.map { |locale, copy| [copy, locale] }
    end
    if path.end_with?(".html")
      text = text.gsub(/<(style|script)\b[^>]*>.*?<\/\1>/m, "").gsub(/<[^>]+>/, " ")
    elsif path.end_with?(".md")
      _, text = front_and_body(path)
      text = text.gsub(/^```.*?^```[^\n]*$/m, "").lines.reject { |line| line.start_with?("#") }.join
    end
    raise "copy extraído vacío: #{path}" if text.strip.empty?
    [[text, (path.end_with?(".txt") && File.basename(path) != "hn.txt") ? lang : nil]]
  end

  # Only explicit time expressions qualify for ms -> seconds rounding. No
  # tolerance is applied to arbitrary numbers, taxes or decimal rates. Matching
  # numeric sets does not assign values to claims, subjects or causal mechanisms.
  def self.milliseconds(text, lang)
    text.gsub("*", "").scan(/(\d+(?:[.,]\d+)*)\s*ms\b/).map { |item| BigDecimal(number(item.first, lang)) }
  end

  def self.rounded_seconds(text, lang, source_ms)
    text.gsub("*", "").scan(/(\d+(?:[.,]\d+)?)(?:\s*(?:a|to|→|and|y|–|-)\s*(\d+(?:[.,]\d+)?))?\s*(?:s|seconds?|segundos?)\b/).flatten.compact.filter_map do |token|
      value = number(token, lang)
      # Precision belongs to the written token: 6,20 asks for two decimal
      # places even though its canonical numeric value is 6.2.
      precision = token[/[.,](\d+)\z/, 1]&.length
      next unless precision
      origin = source_ms.find { |ms| (ms / 1000).round(precision) == BigDecimal(value) }
      if origin
        puts "EQUIVALENCE #{origin.to_s('F')} ms -> #{value} s (#{precision} decimales)"
        value
      end
    end.to_set
  end

  def self.source_numbers(front, body)
    public_front = %w[title subtitle excerpt description entorno].filter_map { |key| front[key] }.join("\n")
    numbers(prose(body) + "\n" + public_front, front["lang"]) | numbers(front.fetch("en_abstract", "").to_s, "en")
  end

  def self.annex_sources(root, ref, posts)
    contract = THESIS_ANNEXES[ref]
    return [] unless contract

    grouped = posts.group_by { |_path, front, _body| front["lang"] }
    unless grouped.keys.sort == %w[en es] && grouped.values.all? { |entries| entries.size == 1 }
      raise "corpus incompleto: se requiere un post ES y uno EN para #{ref}"
    end
    contract[:paths].map do |lang, relative|
      path = File.join(root, relative)
      raise "anexo ausente o enlace simbólico: #{relative}" unless File.file?(path) && !File.symlink?(path)

      front, body = front_and_body(path)
      post_front = grouped.fetch(lang).first[1]
      expected_route = "#{post_front.fetch('permalink')}anexo-metodologico/"
      unless front["ref"] == contract[:ref] && front["lang"] == lang && front["permalink"] == expected_route
        raise "identidad o ruta del anexo inválida: #{relative}"
      end
      puts "SOURCE #{relative} lang=#{lang} annex_of=#{ref}"
      [lang, front, body, source_numbers(front, body)]
    end
  end

  def self.check(root, ref)
    raise "ref inválida" unless ref.match?(/\A[a-zA-Z0-9_-]+\z/)
    posts = Dir.glob(File.join(root, "_posts", "*.md")).filter_map do |path|
      front, body = front_and_body(path)
      [path, front, body] if front["ref"] == ref
    end
    raise "sin cobertura: ningún post con ref exacta #{ref}" if posts.empty?
    puts "REF #{ref}"
    values = posts.map do |path, front, body|
      puts "SOURCE #{path.delete_prefix(root + '/')} lang=#{front['lang']}"
      source_numbers(front, body)
    end
    annexes = annex_sources(root, ref, posts)
    parity_values = if annexes.empty?
                      values
                    else
                      posts.map.with_index do |(_path, front, _body), index|
                        values[index] | annexes.find { |lang, _front, _body, _set| lang == front["lang"] }.last
                      end
                    end
    package = File.join(root, "difusion", "paquetes", ref)
    lang = "es"
    metadata = Dir.glob(File.join(package, "00-metadata.{json,yaml,yml}"))
    raise "metadata duplicada para #{ref}" if metadata.size > 1
    unless metadata.empty?
      data = metadata.first.end_with?(".json") ? JSON.parse(File.read(metadata.first)) : YAML.safe_load_file(metadata.first, permitted_classes: [Date, Time], aliases: false)
      raise "metadata inválida para #{ref}" unless data.is_a?(Hash)
      lang = data.fetch("language", "es")
    end
    basename = LEGACY_PIECE_NAMES.fetch(ref, ref)
    legacy = Dir.glob(File.join(root, "difusion", "**", "#{basename}-*")) + Dir.glob(File.join(root, "difusion", "**", "#{basename}.*"))
    # Archived editions preserve provenance, not current campaign coverage.
    # The same stale copy under an active directory must still fail.
    archive_root = File.join(root, "difusion", "historico") + File::SEPARATOR
    legacy.reject! { |path| path.start_with?(archive_root) }
    # Historical artifacts are MD/HTML; state JSON is a ledger, never public copy.
    legacy.select! { |path| %w[.md .html].include?(File.extname(path)) }
    pieces = Dir.glob(File.join(package, "*")) + legacy
    pieces = pieces.uniq.select { |path| File.file?(path) && EXTENSIONS.include?(File.extname(path)) && !File.basename(path).match?(ADMIN) }.sort
    raise "sin cobertura: no hay piezas para #{ref}" if pieces.empty?
    errors = []
    parity_values.drop(1).each_with_index do |set, index|
      difference = (parity_values[0] - set) | (set - parity_values[0])
      scope = annexes.empty? ? "paridad entre" : "paridad corpus post+anexo entre"
      errors << "#{scope} #{File.basename(posts[0][0])} y #{File.basename(posts[index + 1][0])}: #{difference.to_a.sort.first(12).join(', ')}" unless difference.empty?
    end
    universe = parity_values.reduce(:|)
    source_ms = posts.flat_map { |_path, front, body| milliseconds(body, front["lang"]) } +
                annexes.flat_map { |lang, _front, body, _set| milliseconds(body, lang) }
    pieces.each do |path|
      puts "COPY #{path.delete_prefix(root + '/')}"
      orphaned = copy_parts(path, lang).flat_map do |copy, locale|
        (numbers(copy, locale) - universe - rounded_seconds(copy, locale, source_ms)).to_a
      end.uniq
      source = annexes.empty? ? "post" : "corpus canónico"
      errors << "#{path.delete_prefix(root + '/')}: cifras ausentes del #{source}: #{orphaned.first(12).join(', ')}" unless orphaned.empty?
    end
    errors.each { |error| warn "- #{error}" }
    source_count = annexes.empty? ? "#{posts.size} posts" : "#{posts.size} posts, #{annexes.size} anexos"
    puts "COVERAGE #{ref}: #{source_count}, #{pieces.size} piezas, #{universe.size} cifras; excluye años, cifras enteras de un dígito, tamaños comunes y encabezados/código de copy Markdown"
    errors.empty?
  end

  def self.run(args)
    options = { root: File.expand_path("..", __dir__) }
    OptionParser.new do |parser|
      parser.on("--root PATH") { |value| options[:root] = File.expand_path(value) }
      parser.on("--all-declared") { options[:all] = true }
    end.parse!(args)
    raise "indicar REF o --all-declared, no ambos" unless (options[:all] && args.empty?) || (!options[:all] && args.length == 1)
    refs = if options[:all]
             Dir.glob(File.join(options[:root], "difusion", "paquetes", "*", "00-metadata.{json,yaml,yml}")).map { |path| File.basename(File.dirname(path)) }.uniq.sort
           else
             args
           end
    raise "sin cobertura: no hay paquetes declarados" if refs.empty?
    results = refs.map do |ref|
      begin
        check(options[:root], ref)
      rescue StandardError => error
        warn "FAIL #{ref}: #{error.message}"
        false
      end
    end
    puts "#{results.all? ? 'PASS' : 'FAIL'}: coherencia numérica; #{refs.size} ref(s) explícitas"
    results.all? ? 0 : 1
  rescue StandardError => error
    warn "FAIL: #{error.message}"
    1
  end
end

exit DiffusionCoherence.run(ARGV) if $PROGRAM_NAME == __FILE__
