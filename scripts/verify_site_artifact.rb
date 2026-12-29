#!/usr/bin/env ruby
# frozen_string_literal: true

require "cgi"
require "find"
require "json"
require "rexml/document"
require "rexml/xpath"

site_dir = File.expand_path(ARGV.fetch(0, "public"))
source_root = File.expand_path("..", __dir__)
# KaTeX CSS and its self-hosted WOFF2 font set are part of the public artifact.
# GitLab.com publica actualmente límites de 1000 MiB tanto para el sitio Pages
# como para el archivo del job. El total local mide el árbol descomprimido, que
# es la magnitud comparable con Pages. El límite base anterior era un presupuesto
# interno: queda disponible como override, pero no bloquea CI por defecto.
gitlab_pages_max_bytes = 1_000 * 1024 * 1024
total_max_bytes = Integer(ENV.fetch("SITE_ARTIFACT_MAX_BYTES", gitlab_pages_max_bytes.to_s))
total_max_entries = Integer(ENV.fetch("SITE_ARTIFACT_MAX_ENTRIES", "200000"))
base_max_bytes = ENV["SITE_BASE_ARTIFACT_MAX_BYTES"]&.then { |value| Integer(value) }
draft_fixture_mode = ENV["VERIFY_MATH_DRAFTS"] == "1"

abort "Artifact directory does not exist: #{site_dir}" unless Dir.exist?(site_dir)

required_files = %w[
  assets/css/main.css
  assets/js/site-core.js
  assets/js/theme-toggle.js
  assets/js/thesis-post2-map-loader.js
  assets/js/lunr/lunr-en.js
  assets/js/lunr/lunr-store.js
  assets/js/lunr/lunr.min.js
  assets/vendor/katex/0.17.0/katex.css
  assets/images/clabra2026-320.webp
  assets/images/teasers/teaser-ai-quota-hud-640.webp
  assets/images/teasers/teaser-bayes-hiperparametros-640.webp
  assets/images/teasers/teaser-casen-2024-640.webp
  assets/images/teasers/teaser-multiagentes-vscode-640.webp
  assets/images/teasers/teaser-rss-soberania-digital-640.webp
  assets/images/avaluo-vulnerabilidad-unidad-vecinal/sankey-pipeline.svg
  assets/images/avaluo-vulnerabilidad-unidad-vecinal/sankey-pipeline.webp
  assets/images/avaluo-vulnerabilidad-unidad-vecinal/violin-denominadores.svg
  assets/images/avaluo-vulnerabilidad-unidad-vecinal/violin-denominadores.webp
  assets/images/avaluo-vulnerabilidad-unidad-vecinal/hero-avaluo-vulnerabilidad-1600x900.webp
  assets/images/avaluo-vulnerabilidad-unidad-vecinal/og-avaluo-vulnerabilidad-1200x630.webp
  assets/images/teasers/teaser-avaluo-vulnerabilidad-1280x720.webp
  assets/images/teasers/teaser-avaluo-vulnerabilidad-640x360.webp
].freeze

pruned_files = %w[
  assets/images/extender-tesis-no-es-agregar-anos/resultados-v6-mr2-en.svg
  assets/images/extender-tesis-no-es-agregar-anos/resultados-v6-mr2-es.svg
  assets/images/catppuccin_latte-skin-archive-large.png
  assets/images/catppuccin_mocha-skin-archive-large.png
  assets/images/favicons/favicon.svg
  assets/js/_main.js
  assets/js/lunr/lunr-gr.js
  assets/js/lunr/lunr.js
  assets/js/main.min.js
  assets/js/main.min.js.map
  assets/js/plugins/gumshoe.js
  assets/js/vendor/jquery/jquery-3.6.0.js
].freeze

required_files.each do |relative|
  abort "Required runtime asset is missing: #{relative}" unless File.file?(File.join(site_dir, relative))
end

thesis_map_bundle_dir = File.join(site_dir, "assets", "dist", "thesis_post2_map")
thesis_map_manifest_path = File.join(thesis_map_bundle_dir, "manifest.json")
abort "Thesis Post II map manifest is missing" unless File.file?(thesis_map_manifest_path)
thesis_map_manifest = JSON.parse(File.read(thesis_map_manifest_path))
thesis_map_entry = thesis_map_manifest.fetch("assets/src/thesis_post2_map/main.ts")
abort "Thesis Post II map manifest entry is not marked as entry" unless thesis_map_entry["isEntry"] == true
thesis_map_files = [thesis_map_entry.fetch("file"), *thesis_map_entry.fetch("css", [])]
thesis_map_files.each do |relative|
  abort "Thesis Post II map asset is unsafe: #{relative}" if relative.start_with?("/") || relative.include?("..")
  abort "Thesis Post II map asset is missing: #{relative}" unless File.file?(File.join(thesis_map_bundle_dir, relative))
end
thesis_map_workers = Dir.glob(File.join(thesis_map_bundle_dir, "assets", "maplibre-gl-worker-*.js"))
abort "Thesis Post II map worker inventory drifted" unless thesis_map_workers.length == 1
entry_source = File.read(File.join(thesis_map_bundle_dir, thesis_map_entry.fetch("file")))
worker_name = File.basename(thesis_map_workers.first)
abort "Thesis Post II map entry does not reference its worker" unless entry_source.include?(worker_name)
abort "Thesis Post II map data is missing" unless File.file?(File.join(site_dir, "assets", "data", "thesis-extension-post2", "cases.json"))

microsite = "catastro_sii_brecha"
microsite_dir = File.join(site_dir, microsite)
catastro_data_dir = File.join(site_dir, "assets", "data", "catastro_sii")
catastro_bundle_dir = File.join(site_dir, "assets", "dist", "catastro_sii")
catastro_annex_dir = File.join(site_dir, "assets", "images", "catastro-anexo")
if Dir.exist?(microsite_dir)
  %w[index.html metodologia.html style.css app.js assets/map-config.js assets/site-ui.js assets/map-app-loader.js data/manifest.json data/comunas.json data/regiones.json data/quality.json data/metricas_comunales.parquet data/diccionario_metricas_comunales.json data/insights-v1.json data/agregados_territoriales.json].each do |relative|
    abort "Catastro SII Brecha asset is missing: #{relative}" unless File.file?(File.join(microsite_dir, relative))
  end
  %w[diego_de_almagro_03202_geom.png caldera_03102_geom.png].each do |relative|
    abort "Catastro SII Brecha annex image is missing: #{relative}" unless File.file?(File.join(catastro_annex_dir, relative))
  end
  abort "Catastro SII Brecha was localized under /en" if Dir.exist?(File.join(site_dir, "en", microsite))
  abort "Catastro SII Brecha lacks density cells" unless Dir.glob(File.join(microsite_dir, "data", "comunas", "*.json")).length == 346
  parcels_manifest_path = File.join(microsite_dir, "data", "capas_prediales", "manifest.json")
  abort "Catastro SII Brecha parcel-layer manifest is missing" unless File.file?(parcels_manifest_path)
  parcels_manifest = JSON.parse(File.read(parcels_manifest_path))
  abort "Catastro SII Brecha parcel-layer format is invalid" unless parcels_manifest["format"] == "mvt-directory"
  parcels_manifest.fetch("regions", {}).each do |region, layer|
    next unless layer["available"]

    abort "Catastro SII Brecha #{region} parcel layer has invalid format" unless layer["format"] == "mvt-directory"
    %w[tiles metadata].each do |field|
      value = layer[field].to_s
      abort "Catastro SII Brecha #{region} parcel layer has unsafe #{field}" if value.empty? || value.start_with?("/") || value.include?("..")
    end
    metadata_path = File.join(microsite_dir, "data", "capas_prediales", layer.fetch("metadata"))
    abort "Catastro SII Brecha #{region} parcel metadata is missing" unless File.file?(metadata_path)
    metadata = JSON.parse(File.read(metadata_path))
    embedded = JSON.parse(metadata.fetch("json"))
    vector_layer = embedded.fetch("vector_layers").first
    abort "Catastro SII Brecha #{region} parcel layer name is invalid" unless metadata["name"] == "predios_h" && vector_layer["id"] == "predios_h"
    abort "Catastro SII Brecha #{region} parcel fields are not minimized" unless vector_layer.fetch("fields").keys == ["dc_cod_destino"]
  end
  index = File.read(File.join(microsite_dir, "index.html"))
  abort "Catastro SII Brecha canonical URL is missing" unless index.include?("https://3cucharadas.cl/catastro_sii_brecha/")
  abort "Catastro SII Brecha unexpectedly exposes a configured MapTiler key" if index.match?(/maptiler[^<]{0,80}key=[A-Za-z0-9_-]{12,}/i)
  map_manifest_path = File.join(catastro_bundle_dir, "manifest.json")
  abort "Catastro SII Brecha Vite manifest is missing" unless File.file?(map_manifest_path)
  vite_manifest = JSON.parse(File.read(map_manifest_path))
  vite_entry = vite_manifest.fetch("assets/src/catastro_sii/main.ts")
  vite_file = vite_entry.fetch("file")
  abort "Catastro SII Brecha Vite entry is unsafe" if vite_file.start_with?("/") || vite_file.include?("..")
  abort "Catastro SII Brecha Vite entry is missing" unless File.file?(File.join(catastro_bundle_dir, vite_file))
  abort "Catastro SII Brecha tiles manifest is missing" unless File.file?(File.join(catastro_data_dir, "manifest.json"))
  insights_path = File.join(microsite_dir, "data", "insights-v1.json")
  insights = JSON.parse(File.read(insights_path))
  abort "Catastro SII insights schema is not v1" unless insights["schema_version"] == 1
  abort "Catastro SII insights UV universe drifted" unless insights.dig("universe", "uv") == 6_891
  abort "Catastro SII insights commune universe drifted" unless insights.dig("universe", "communes") == 346
  abort "Catastro SII insights source hash is invalid" unless insights["source_hash"].to_s.match?(/\A[0-9a-f]{64}\z/i)
  abort "Catastro SII insights exceeds 250 KB" if File.size(insights_path) > 250_000
  forbidden_insight_keys = %w[qa predio rol direccion avaluo_fiscal_clp geometry coordinates].freeze
  inspect_insights = lambda do |value|
    case value
    when Hash
      exposed = value.keys & forbidden_insight_keys
      abort "Catastro SII insights exposes forbidden keys: #{exposed.join(', ')}" unless exposed.empty?
      value.each_value { |child| inspect_insights.call(child) }
    when Array
      value.each { |child| inspect_insights.call(child) }
    end
  end
  inspect_insights.call(insights)
  territorial_path = File.join(microsite_dir, "data", "agregados_territoriales.json")
  territorial = JSON.parse(File.read(territorial_path))
  abort "Catastro SII territorial schema is not v1" unless territorial["schema_version"] == 1
  abort "Catastro SII territorial commune universe drifted" unless territorial.dig("national", "n_comunas") == 346
  abort "Catastro SII territorial published UV universe drifted" unless territorial.dig("national", "n_uv") == 6_888
  abort "Catastro SII territorial UV reconciliation drifted" unless territorial.dig("technical_notes", "uv_universe_reconciliation", "difference") == 3
  dictionary_path = File.join(microsite_dir, "data", "diccionario_metricas_comunales.json")
  dictionary = JSON.parse(File.read(dictionary_path))
  abort "Catastro SII Parquet dictionary schema is not v1" unless dictionary["schema_version"] == 1
  abort "Catastro SII Parquet dictionary field count drifted" unless dictionary.fetch("fields").length == 43
  microsite_bytes = 0
  Find.find(microsite_dir) { |entry| microsite_bytes += File.size(entry) if File.file?(entry) }
  catastro_max_bytes = Integer(ENV.fetch("CATASTRO_SITE_MAX_BYTES", total_max_bytes.to_s))
  abort "Catastro SII Brecha exceeds #{catastro_max_bytes} bytes: #{microsite_bytes}" if microsite_bytes > catastro_max_bytes
end

fronteras_dir = File.join(site_dir, "fronteras-explorador")
if Dir.exist?(fronteras_dir)
  %w[index.html data/explorer.json data/explorer.en.json data/current-communes.pmtiles fonts/FiraSans-Regular-sub.woff2].each do |relative|
    abort "Fronteras explorer asset is missing: #{relative}" unless File.file?(File.join(fronteras_dir, relative))
  end
  explorer_html = File.read(File.join(fronteras_dir, "index.html"))
  referenced_bundles = explorer_html.scan(/(?:src|href)="\.?\/?(assets\/[^"?#]+)"/).flatten.uniq
  abort "Fronteras explorer index.html declares no Vite bundles" if referenced_bundles.empty?
  referenced_bundles.each do |bundle_rel|
    abort "Fronteras explorer Vite bundle missing: #{bundle_rel}" unless File.file?(File.join(fronteras_dir, bundle_rel))
  end
  abort "Fronteras explorer was localized under /en" if Dir.exist?(File.join(site_dir, "en", "fronteras-explorador"))
  pmtiles_count = Dir.glob(File.join(fronteras_dir, "data", "**", "*.pmtiles")).length
  abort "Fronteras explorer PMTiles inventory drifted: #{pmtiles_count}" unless pmtiles_count == 79
end

%w[
  _drafts/2026-11-14-fronteras-chile.md
  _drafts/2026-11-14-fronteras-chile-en.md
].each do |draft_rel|
  draft_path = File.join(source_root, draft_rel)
  next unless File.file?(draft_path)

  head = File.read(draft_path)[/\A---\s*\n(.*?)\n---/m, 1] || ""
  if head.match?(/^data_provenance:\s*simulated\s*$/) && !head.match?(/^published:\s*false\s*$/)
    abort "Simulated draft must enforce published: false (INV-NO-PUBLISH-SIM): #{draft_rel}"
  end
end

avaluo_math_documents = {
  "datos/python/territorio/avaluo-vulnerabilidad-unidad-vecinal/index.html" => {
    post: "_posts/2026-07-26-avaluo-vulnerabilidad-unidad-vecinal.md",
    draft: "_drafts/2026-07-23-avaluo-vulnerabilidad-unidad-vecinal.md"
  }
}.freeze
raw_tex_delimiters = ["$$", "\\(", "\\)", "\\[", "\\]"].freeze

avaluo_math_documents.each do |relative, source|
  path = File.join(site_dir, relative)
  source_post = File.join(source_root, source.fetch(:post))
  source_draft = File.join(source_root, source.fetch(:draft))
  if File.file?(source_draft) && !File.file?(source_post)
    unless draft_fixture_mode
      abort "Draft Avalúo post leaked into public artifact: #{relative}" if File.file?(path)

      next
    end
  end

  abort "Avalúo post is missing: #{relative}" unless File.file?(path)

  body = File.read(path)
  abort "Avalúo post must render thirteen KaTeX expressions: #{relative}" unless body.scan('class="katex"').length == 13
  abort "Avalúo post must preserve thirteen MathML expressions: #{relative}" unless body.scan("<math").length == 13
  abort "Avalúo post display-math count drifted: #{relative}" unless body.scan("katex-display").length == 3
  abort "Avalúo post contains a KaTeX error: #{relative}" if body.include?("katex-error")
  delimiter = raw_tex_delimiters.find { |marker| body.include?(marker) }
  abort "Raw TeX delimiter #{delimiter.inspect} remains: #{relative}" if delimiter
  abort "Avalúo post must expose two clickable full-size figures: #{relative}" unless body.scan('class="image-popup"').length == 2
  abort "Avalúo post clickable figures must target WebP assets: #{relative}" unless body.scan(/<a class="image-popup" href="[^"]+\.webp"/).length == 2
end

pruned_files.each do |relative|
  abort "Pruned asset is present: #{relative}" if File.exist?(File.join(site_dir, relative))
end

source_maps = Dir.glob(File.join(site_dir, "**", "*.map"))
abort "Source maps are public: #{source_maps.join(', ')}" unless source_maps.empty?

# Los PMTiles de revisión viven en una ruta ignorada por Git. El origen público es R2,
# por lo que ningún artefacto —local o CI— puede incorporarlos por accidente.
local_tiles = Dir.glob(File.join(site_dir, "assets", "data", "catastro_sii", "local", "**", "*")).select { |entry| File.file?(entry) }
unless local_tiles.empty?
  abort "Local review tiles leaked into the deploy artifact (#{local_tiles.length} files): #{local_tiles.first(3).join(', ')}"
end

missing_references = []
extract_references = lambda do |body|
  values = body.scan(/\b(?:src|href|poster|content)=["']([^"']+)["']/i).flatten
  values.concat(body.scan(/\bsrcset=["']([^"']+)["']/i).flatten.flat_map { |srcset| srcset.split(",").map { |entry| entry.strip.split(/\s+/, 2).first } })
  values
end

Dir.glob(File.join(site_dir, "**", "*.{html,css}")).each do |document|
  extract_references.call(File.read(document)).each do |raw_value|
    value = CGI.unescapeHTML(raw_value)
    value = value.sub(%r{\Ahttps://3cucharadas\.cl}, "")
    next unless value.match?(%r{\A/(?:assets/|favicon\.ico)})

    relative = value.split(/[?#]/, 2).first.delete_prefix("/")
    missing_references << [document.delete_prefix("#{site_dir}/"), relative] unless File.file?(File.join(site_dir, relative))
  end
end

unless missing_references.empty?
  if draft_fixture_mode
    warn "Ignoring internal asset references from unrelated drafts in fixture mode"
  else
    missing_references.uniq.each { |document, relative| warn "Missing #{relative} referenced by #{document}" }
    abort "Rendered internal asset references are broken"
  end
end

katex_css = File.join(site_dir, "assets/vendor/katex/0.17.0/katex.css")
katex_font_paths = File.read(katex_css).scan(/url\(fonts\/([^\)]+)\)/).flatten.uniq
abort "KaTeX CSS does not reference versioned fonts" if katex_font_paths.empty?

katex_font_paths.each do |font|
  relative = File.join("assets/vendor/katex/0.17.0/fonts", font)
  abort "KaTeX font is missing: #{relative}" unless File.file?(File.join(site_dir, relative))
end

rendered_html = Dir.glob(File.join(site_dir, "**", "*.html"))
forbidden_runtime = {
  "window.MathJax" => "MathJax",
  "cdn.jsdelivr.net/npm/mathjax" => "MathJax",
  "pagead2.googlesyndication.com" => "AdSense",
  "adsbygoogle" => "AdSense"
}.freeze

forbidden_runtime.each do |needle, label|
  offender = rendered_html.find { |document| File.read(document).include?(needle) }
  abort "#{label} remains in rendered output: #{offender.delete_prefix("#{site_dir}/")}" if offender
end

unless draft_fixture_mode
  home = File.read(File.join(site_dir, "index.html"))
  abort "Home LCP card is not eager" unless home.include?('loading="eager"') && home.include?('fetchpriority="high"')
  abort "Home responsive teaser sources are absent" unless home.match?(/srcset=["'][^"']*teaser-[^"']+-(?:640|640x360)\.webp/)
  abort "Spanish home brand description is stale" unless home.include?("Datos abiertos, estadísticas, MLOps, curiosidades, economía aplicada y políticas sociales, con código reproducible.")

  home_en_path = File.join(site_dir, "en", "index.html")
  abort "English home is missing" unless File.file?(home_en_path)
  home_en = File.read(home_en_path)
  abort "English home brand description is stale" unless home_en.include?("Open data, statistics, MLOps, curiosities, applied economics, and social policy, with reproducible code.")

  hud_titles = {
    "ia/productividad/ai-quota-hud-kde/index.html" => "Cuotas de IA en 3 cucharadas: un HUD para el panel de KDE",
    "en/ia/productividad/ai-quota-hud-kde/index.html" => "AI quotas in three spoonfuls: a HUD for the KDE panel"
  }.freeze

  hud_titles.each do |relative, title|
    path = File.join(site_dir, relative)
    abort "HUD page is missing: #{relative}" unless File.file?(path)
    abort "HUD title is stale: #{relative}" unless File.read(path).include?(title)
  end

  math_documents = %w[
    mlops/bayes-hiperparametros/index.html
    en/mlops/bayes-hiperparametros/index.html
    datos/politica-publica/julia/casen/casen2024-julia-waffles-politica-publica/index.html
    en/datos/politica-publica/julia/casen/casen2024-julia-waffles-politica-publica/index.html
  ].freeze
  feed_math_documents = %w[feed.xml en/feed.xml].freeze
  raw_tex_delimiters = ["$$", "\\(", "\\)", "\\[", "\\]"].freeze

  (math_documents + feed_math_documents).each do |relative|
    path = File.join(site_dir, relative)
    abort "Static math document is missing: #{relative}" unless File.file?(path)

    body = File.read(path)
    requires_katex = if feed_math_documents.include?(relative)
                       feed_ids = body.scan(%r{<id>https://3cucharadas\.cl([^<]+)</id>}).flatten
                                      .reject { |url| url.end_with?(".xml") }
                       feed_ids.any? do |url|
                         entry_html = File.join(site_dir, url.delete_prefix("/"), "index.html")
                         File.file?(entry_html) && File.read(entry_html).include?('class="katex"')
                       end
                     else
                       true
                     end
    if requires_katex
      abort "KaTeX HTML is missing: #{relative}" unless body.include?('class="katex"')
      abort "MathML is missing: #{relative}" unless body.include?("<math")
    end
    abort "KaTeX render error is present: #{relative}" if body.include?("katex-error")
    delimiter = raw_tex_delimiters.find { |marker| body.include?(marker) }
    abort "Raw TeX delimiter #{delimiter.inspect} remains: #{relative}" if delimiter
  end

  feed_contracts = {
    "feed.xml" => {
      "lang" => "es",
      "self" => "https://3cucharadas.cl/feed.xml",
      "home" => "https://3cucharadas.cl/",
      "description" => "Datos abiertos, estadísticas, MLOps, curiosidades, economía aplicada y políticas sociales, con código reproducible."
    },
    "en/feed.xml" => {
      "lang" => "en",
      "self" => "https://3cucharadas.cl/en/feed.xml",
      "home" => "https://3cucharadas.cl/en/",
      "description" => "Open data, statistics, MLOps, curiosities, applied economics, and social policy, with reproducible code."
    }
  }.freeze
  atom = { "atom" => "http://www.w3.org/2005/Atom" }.freeze
  feed_contracts.each do |relative, expected|
    document = REXML::Document.new(File.read(File.join(site_dir, relative)))
    feed = document.root
    abort "Feed language is invalid: #{relative}" unless feed.attributes["xml:lang"] == expected["lang"]
    self_link = REXML::XPath.first(feed, "atom:link[@rel='self']", atom)&.attributes&.[]("href")
    home_link = REXML::XPath.first(feed, "atom:link[@rel='alternate']", atom)
    abort "Feed self link is invalid: #{relative}" unless self_link == expected["self"]
    abort "Feed home link is invalid: #{relative}" unless home_link&.attributes&.[]("href") == expected["home"]
    abort "Feed hreflang is invalid: #{relative}" unless home_link&.attributes&.[]("hreflang") == expected["lang"]
    abort "Feed id is invalid: #{relative}" unless REXML::XPath.first(feed, "atom:id", atom)&.text == expected["self"]
    abort "Feed subtitle is invalid: #{relative}" unless REXML::XPath.first(feed, "atom:subtitle", atom)&.text == expected["description"]
    REXML::XPath.each(feed, "atom:entry", atom) do |entry|
      link = REXML::XPath.first(entry, "atom:link[@rel='alternate']", atom)&.attributes&.[]("href")
      id = REXML::XPath.first(entry, "atom:id", atom)&.text
      content_base = REXML::XPath.first(entry, "atom:content", atom)&.attributes&.[]("xml:base")
      abort "Feed entry canonical is inconsistent: #{relative}" unless link && id == link && content_base == link
      next unless expected["lang"] == "en"

      abort "English feed entry is outside /en/: #{link}" unless link.start_with?("https://3cucharadas.cl/en/")
    end
  end
end

artifact_bytes = 0
artifact_entries = 0
Find.find(site_dir) do |entry|
  next if entry == site_dir

  artifact_entries += 1
  artifact_bytes += File.size(entry) if File.file?(entry)
end
unless draft_fixture_mode
  abort "Artifact exceeds #{total_max_bytes} bytes: #{artifact_bytes}" if artifact_bytes > total_max_bytes
  abort "Artifact exceeds #{total_max_entries} entries: #{artifact_entries}" if artifact_entries > total_max_entries

  if base_max_bytes
    catastro_bytes = [microsite_dir, catastro_data_dir, catastro_bundle_dir, catastro_annex_dir].sum do |directory|
      next 0 unless Dir.exist?(directory)

      bytes = 0
      Find.find(directory) { |entry| bytes += File.size(entry) if File.file?(entry) }
      bytes
    end
    base_artifact_bytes = artifact_bytes - catastro_bytes
    if base_artifact_bytes > base_max_bytes
      abort "Artifact outside Catastro SII Brecha exceeds #{base_max_bytes} bytes: #{base_artifact_bytes}"
    end
  end
end

puts "Artifact verification passed: #{artifact_bytes}/#{total_max_bytes} bytes, " \
     "#{artifact_entries}/#{total_max_entries} entries"
