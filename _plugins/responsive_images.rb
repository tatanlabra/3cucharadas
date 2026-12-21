# frozen_string_literal: true

# Agrega srcset/sizes a las <img> cuyo src tiene variantes en _data/image_variants.json
# (C3, auditoría UX 2026-10-17) y completa atributos width/height intrínsecos en imágenes
# locales que los omitan (auditoría SEO 2026-12-20, prevención de CLS).
#
# Actúa sobre el HTML ya renderizado, así cubre por igual las figuras escritas a mano
# en los posts, el include `figure` y los carruseles, sin tocar el contenido. No toca
# una <img> que ya traiga srcset, ni el enlace de zoom (`a.image-popup`), que sigue
# apuntando al original. El contrato tests/test_ux_transversal_contract.py
# (imagenes-responsivas) reprueba si una figura declarada se publica sin su srcset.
module ResponsiveImages
  IMG = /<img\b[^>]*>/m.freeze
  @dim_cache = {}

  def self.attribute(tag, name)
    tag[/\s#{name}="([^"]*)"/, 1]
  end

  def self.image_dimensions(abs_path)
    return @dim_cache[abs_path] if @dim_cache.key?(abs_path)
    return (@dim_cache[abs_path] = nil) unless File.file?(abs_path)

    dims = nil
    ext = File.extname(abs_path).downcase
    if ext == ".svg"
      head = File.read(abs_path, 4096, encoding: "utf-8", invalid: :replace, undef: :replace) || ""
      svg_tag = head[/<svg\b[^>]*>/im]
      if svg_tag
        if (vb = svg_tag[/viewBox\s*=\s*["']([^"']+)["']/i, 1])
          parts = vb.strip.split(/[\s,]+/).map(&:to_f)
          dims = [parts[2].round, parts[3].round] if parts.length == 4 && parts[2] > 0 && parts[3] > 0
        end
        if dims.nil?
          w = svg_tag[/\bwidth\s*=\s*["']([0-9.]+)(?:px)?["']/i, 1]&.to_f
          h = svg_tag[/\bheight\s*=\s*["']([0-9.]+)(?:px)?["']/i, 1]&.to_f
          dims = [w.round, h.round] if w && h && w > 0 && h > 0
        end
      end
    else
      bytes = File.binread(abs_path, 65_536) || "".b
      dims = parse_raster_dimensions(bytes)
    end
    @dim_cache[abs_path] = dims
  rescue StandardError
    @dim_cache[abs_path] = nil
  end

  def self.parse_raster_dimensions(bytes)
    return nil if bytes.bytesize < 24

    # PNG
    if bytes.start_with?("\x89PNG\r\n\x1A\n".b)
      w, h = bytes.byteslice(16, 8).unpack("NN")
      return [w, h] if w > 0 && h > 0
    end

    # GIF
    if bytes.start_with?("GIF87a".b, "GIF89a".b)
      w, h = bytes.byteslice(6, 4).unpack("vv")
      return [w, h] if w > 0 && h > 0
    end

    # WebP (RIFF....WEBP)
    if bytes.byteslice(0, 4) == "RIFF".b && bytes.byteslice(8, 4) == "WEBP".b
      chunk = bytes.byteslice(12, 4)
      case chunk
      when "VP8 "
        if bytes.bytesize >= 30
          w = bytes.byteslice(26, 2).unpack1("v") & 0x3FFF
          h = bytes.byteslice(28, 2).unpack1("v") & 0x3FFF
          return [w, h] if w > 0 && h > 0
        end
      when "VP8L"
        if bytes.bytesize >= 25
          bits = bytes.byteslice(21, 4).unpack1("V")
          w = (bits & 0x3FFF) + 1
          h = ((bits >> 14) & 0x3FFF) + 1
          return [w, h] if w > 0 && h > 0
        end
      when "VP8X"
        if bytes.bytesize >= 30
          b = bytes.byteslice(24, 6).bytes
          w = 1 + (b[0] | (b[1] << 8) | (b[2] << 16))
          h = 1 + (b[3] | (b[4] << 8) | (b[5] << 16))
          return [w, h] if w > 0 && h > 0
        end
      end
    end

    # JPEG
    if bytes.getbyte(0) == 0xFF && bytes.getbyte(1) == 0xD8
      pos = 2
      while pos + 9 < bytes.bytesize
        break unless bytes.getbyte(pos) == 0xFF
        pos += 1 while pos < bytes.bytesize && bytes.getbyte(pos) == 0xFF
        break if pos >= bytes.bytesize

        marker = bytes.getbyte(pos)
        pos += 1
        break if marker == 0xD9 || marker == 0xDA

        seg_len = bytes.byteslice(pos, 2).unpack1("n")
        break if seg_len < 2

        if [0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF].include?(marker)
          h, w = bytes.byteslice(pos + 3, 4).unpack("nn")
          return [w, h] if w > 0 && h > 0
        end
        pos += seg_len
      end
    end
    nil
  end

  def self.rewrite(html, data, baseurl, site_source = nil)
    images = (data && data["images"]) || {}

    html.gsub(IMG) do |tag|
      out = tag
      raw_src = attribute(out, "src").to_s
      src = raw_src.sub(/\A#{Regexp.escape(baseurl)}/, "").sub(/[?#].*\z/, "")

      if !out.include?(" srcset=") && (entry = images[src])
        candidates = entry["variants"].map { |v| "#{baseurl}#{v['src']} #{v['w']}w" }
        candidates << "#{baseurl}#{src} #{entry['w']}w"
        out = out.sub(/<img\b/, %(<img srcset="#{candidates.join(', ')}" sizes="#{data['sizes']}"))
      end

      if site_source && src.start_with?("/") && !src.start_with?("//")
        has_w = out.match?(/\swidth\s*=/)
        has_h = out.match?(/\sheight\s*=/)
        unless has_w && has_h
          dims = image_dimensions(File.join(site_source, src.delete_prefix("/")))
          if dims
            inject = +""
            inject << %( width="#{dims[0]}") unless has_w
            inject << %( height="#{dims[1]}") unless has_h
            out = out.sub(/<img\b/, "<img#{inject}")
          end
        end
      end

      out
    end
  end
end

Jekyll::Hooks.register [:posts, :pages, :documents], :post_render do |doc|
  next unless doc.output_ext == ".html"

  data = doc.site.data["image_variants"]
  doc.output = ResponsiveImages.rewrite(doc.output, data, doc.site.config["baseurl"].to_s, doc.site.source)
end
