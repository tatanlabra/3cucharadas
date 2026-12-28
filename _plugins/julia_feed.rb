# frozen_string_literal: true

# jekyll-polyglot narrows site.posts to the active language. This generator
# reads source posts once and prepares explicit, root-level distribution feeds.
module DistributionFeeds
  class Generator < Jekyll::Generator
    safe true
    priority :lowest

    def generate(site)
      return unless site.active_lang == site.default_lang

      collection = site.collections.fetch("posts")
      documents = post_paths(collection).map do |path|
        document = Jekyll::Document.new(path, :site => site, :collection => collection)
        document.read
        document
      end
      site.data["julia_feed_posts"] = build_feed(site, documents, method(:julia_eligible?))
      site.data["dev_feed_posts"] = build_feed(site, documents, method(:dev_eligible?))
      site.data["geo_feed_posts"] = build_summary_feed(site, documents, method(:geo_eligible?))
      site.data["python_feed_posts"] = build_summary_feed(site, documents, method(:python_eligible?))
      site.data["r_feed_posts"] = build_feed(site, documents, method(:r_eligible?))
    end

    private

    GEO_TAGS = %w[geo geospatial gis qgis voronoi maup administrative-boundaries].freeze

    def post_paths(collection)
      Dir.glob(File.join(collection.directory, "**", "*")).select do |path|
        File.file?(path) && %w[.md .markdown .mkdown].include?(File.extname(path))
      end
    end

    def build_feed(site, documents, predicate)
      documents.filter_map do |document|
        next unless predicate.call(document)

        document.data["layout"] = "none"
        rendered_content = sanitize_rss_html(document.renderer.run, site)
        url = absolute_url(site, localized_path(site, document))
        {
          "title" => document.data.fetch("title"),
          "url" => url,
          "date" => document.date,
          "description" => document.data.fetch("description", ""),
          "summary" => clean_summary(document),
          "categories" => summary_categories(document),
          "content" => absolutize_urls(rendered_content, site),
          "tags" => Array(document.data["tags"]).map(&:to_s),
        }
      end.sort_by { |post| post.fetch("date") }.reverse
    end

    def build_summary_feed(site, documents, predicate)
      documents.filter_map do |document|
        next unless predicate.call(document)

        url = absolute_url(site, localized_path(site, document))
        {
          "title" => document.data.fetch("title"),
          "url" => url,
          "date" => document.date,
          "summary" => clean_summary(document),
          "categories" => summary_categories(document),
        }
      end.sort_by { |post| post.fetch("date") }.reverse
    end

    def topic_base_eligible?(document)
      document.data["published"] != false &&
        document.data["lang"] == "en" &&
        document.data["author"] == "clabra"
    end

    def distribution_feeds(document)
      distribution = document.data["distribution"]
      return [] unless distribution.is_a?(Hash)

      Array(distribution["feeds"]).map { |feed| feed.to_s.downcase }
    end

    def normalized_categories(document)
      Array(document.data["categories"]).map { |cat| cat.to_s.downcase }
    end

    def normalized_tags(document)
      Array(document.data["tags"]).map { |tag| tag.to_s.downcase }
    end

    def geo_eligible?(document)
      return false unless topic_base_eligible?(document)

      distribution_feeds(document).include?("geo") ||
        (normalized_categories(document) & %w[territory territorio]).any? ||
        (normalized_tags(document) & GEO_TAGS).any?
    end

    def python_eligible?(document)
      return false unless topic_base_eligible?(document)

      # Exige opt-in explícito (`distribution.feeds: [python]`) o categoría principal `python`,
      # evitando incluir posts donde Python solo aparece como tag secundario (ej. plasmoids KDE/QML).
      distribution_feeds(document).include?("python") ||
        normalized_categories(document).include?("python")
    end

    def r_eligible?(document)
      return false unless topic_base_eligible?(document)

      distribution_feeds(document).include?("r") ||
        (normalized_tags(document) & %w[rstats r-lang]).any? ||
        document.data["entorno"].to_s.match?(/\bR\s*\(/)
    end

    def qgis_eligible?(document)
      distribution = document.data["distribution"]
      return true if distribution.is_a?(Hash) && distribution["qgis"] == true

      normalized_tags(document).include?("qgis") ||
        document.data["entorno"].to_s.match?(/\bQGIS\b/i)
    end

    def clean_summary(document)
      raw_excerpt = document.data["excerpt"]
      source = if raw_excerpt.is_a?(String) && !raw_excerpt.strip.empty?
                 raw_excerpt
               else
                 document.data["description"].to_s
               end
      source = raw_excerpt.to_s if source.strip.empty? && raw_excerpt
      source.gsub(/<[^>]+>/, " ").gsub(/\s+/, " ").strip
    end

    def summary_categories(document)
      raw = Array(document.data["categories"]).map { |c| c.to_s.strip }.reject(&:empty?)
      seen = {}
      categories = []
      if qgis_eligible?(document)
        categories << "QGIS"
        seen["qgis"] = true
      end
      raw.each do |cat|
        key = cat.downcase
        next if seen[key]

        seen[key] = true
        categories << cat
      end
      categories
    end

    def julia_eligible?(document)
      document.data["lang"] == "en" &&
        document.data["author"] == "clabra" &&
        Array(document.data["tags"]).map { |tag| tag.to_s.downcase }.include?("julia")
    end

    def dev_eligible?(document)
      distribution = document.data["distribution"]
      return false unless distribution.is_a?(Hash)

      document.data["lang"] == "en" &&
        Array(distribution["republish"]).map { |target| target.to_s.downcase }.include?("dev")
    end

    def localized_path(site, document)
      path = document.url
      lang = document.data.fetch("lang", site.default_lang)
      return path if lang == site.default_lang || path.start_with?("/#{lang}/")

      "/#{lang}#{path.start_with?("/") ? path : "/#{path}"}"
    end

    def absolute_url(site, path)
      root = "#{site.config.fetch("url")}#{site.config.fetch("baseurl", "")}".sub(%r{/$}, "")
      "#{root}/#{path.sub(%r{^/}, "")}"
    end

    def sanitize_rss_html(content, site)
      cleaned = content.to_s
      # 1. Strip inline <style> blocks (RSS / WordPress aggregators discard or leak CSS)
      cleaned = cleaned.gsub(%r{<style\b[^>]*>.*?</style>}mi, "")
      # 2. Strip interactive glossary hint (click-to-open JS does not run in RSS)
      cleaned = cleaned.gsub(%r{<p\s+class="fc-gloss-hint[^"]*"[^>]*>.*?</p>}mi, "")
      # 3. Collapse interactive gloss-term bubbles (both 3-span gloss-term.html and 2-span inline fc-gloss)
      cleaned = cleaned.gsub(
        %r{<span\s+class="fc-gloss"><button\b[^>]*>(.*?)</button><span\s+class="fc-bubble"[^>]*><span\s+class="fc-bubble__head">.*?</span></span></span>}mi,
        '\1'
      )
      cleaned = cleaned.gsub(
        %r{<span\s+class="fc-gloss"><button\b[^>]*>(.*?)</button><span\s+class="fc-bubble"[^>]*>.*?</span></span>}mi,
        '\1'
      )
      # 4. Drop interactive Cinema Mode toolbar and legacy dark-mode duplicate videos
      cleaned = cleaned.gsub(%r{<div\s+class="cinema-bar"[^>]*>.*?</div>}mi, "")
      cleaned = cleaned.gsub(%r{<button\b[^>]*class="[^"]*\bcinema-trigger\b[^"]*"[^>]*>.*?</button>}mi, "")
      cleaned = cleaned.gsub(%r{<video\b[^>]*bho-video--dark[^>]*>.*?</video>}mi, "")
      cleaned = cleaned.gsub(%r{<video\b([^>]*)>.*?</video>}mi) do
        attrs = Regexp.last_match(1)
        poster = attrs[/poster="([^"]+)"/, 1]
        label = attrs[/aria-label="([^"]+)"/, 1] || "Animation preview"
        poster ? "<img src=\"#{poster}\" alt=\"#{label}\" />" : ""
      end
      # 5. Prefer sibling PNG over SVG in <img src="..."> when available on disk (WordPress/R-bloggers)
      cleaned = cleaned.gsub(%r{(<img\b[^>]*\ssrc=")(/assets/[^"]+)\.svg(")}i) do
        prefix, rel_no_ext, suffix = Regexp.last_match(1), Regexp.last_match(2), Regexp.last_match(3)
        png_disk = File.join(site.source, "#{rel_no_ext.sub(%r{\A/}, "")}.png")
        File.file?(png_disk) ? "#{prefix}#{rel_no_ext}.png#{suffix}" : Regexp.last_match(0)
      end
      cleaned
    end

    def absolutize_urls(content, site)
      root = "#{site.config.fetch("url")}#{site.config.fetch("baseurl", "")}".sub(%r{/$}, "")
      content
        .gsub('href="/', "href=\"#{root}/")
        .gsub('src="/', "src=\"#{root}/")
        .gsub('srcset="/', "srcset=\"#{root}/")
        .gsub('poster="/', "poster=\"#{root}/")
        .gsub('data-light-src="/', "data-light-src=\"#{root}/")
        .gsub('data-dark-src="/', "data-dark-src=\"#{root}/")
        .gsub('data-light-href="/', "data-light-href=\"#{root}/")
        .gsub('data-dark-href="/', "data-dark-href=\"#{root}/")
        .gsub('data-light-srcset="/', "data-light-srcset=\"#{root}/")
        .gsub('data-dark-srcset="/', "data-dark-srcset=\"#{root}/")
        .gsub("]]>", "]]]]><![CDATA[>")
    end
  end
end
