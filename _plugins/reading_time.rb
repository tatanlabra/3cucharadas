# frozen_string_literal: true

# Computes an honest reading-time word count for Jekyll pages and posts.
# Excludes non-prose / collapsed / hidden markup that inflated strip_html:
#   - <style> and <script> blocks
#   - Hidden glossary popovers (<span class="fc-bubble">...) and .fc-gloss-hint
#   - Collapsed technical appendices (<details>...</details>)
#   - Endnote / bibliography containers (.footnotes, .post-references)
#   - Interactive figure toolbars (.cinema-bar)
module ReadingTimeFilter
  def reading_word_count(input)
    text = input.to_s.dup
    return 0 if text.empty?

    text.gsub!(%r{<style\b[^>]*>.*?</style>}mi, " ")
    text.gsub!(%r{<script\b[^>]*>.*?</script>}mi, " ")
    text.gsub!(%r{<p\b[^>]*class="[^"]*\bfc-gloss-hint\b[^"]*"[^>]*>.*?</p>}mi, " ")

    text = strip_balanced_tag(text, "span", /\bclass="[^"]*\bfc-bubble\b[^"]*"/i, "")
    text = strip_balanced_tag(text, "details", nil, " ")
    text = strip_balanced_tag(text, "div", /\bclass="[^"]*\b(?:footnotes|post-references|cinema-bar)\b[^"]*"/i, " ")

    # Strip inline tags without introducing phantom spaces before punctuation, then block tags as spaces
    plain = text.gsub(%r{</?(?:span|button|strong|em|a|code|sup|sub|abbr|b|i|small|mark|cite)\b[^>]*>}i, "")
    plain = plain.gsub(/<[^>]+>/, " ")
    plain.split.length
  end

  private

  def strip_balanced_tag(html, tag, attr_pattern, replacement = " ")
    open_re = /<#{tag}\b([^>]*)>/i
    token_re = %r{<(/)?#{tag}\b[^>]*>}i
    out = +""
    pos = 0
    len = html.length

    while pos < len
      m = open_re.match(html, pos)
      unless m
        out << html[pos..]
        break
      end

      attrs = m[1].to_s
      if attr_pattern && !attr_pattern.match?(attrs)
        out << html[pos...m.end(0)]
        pos = m.end(0)
        next
      end

      out << html[pos...m.begin(0)] << replacement
      depth = 1
      scan_pos = m.end(0)

      while depth > 0 && (tm = token_re.match(html, scan_pos))
        if tm[1] == "/"
          depth -= 1
        else
          depth += 1
        end
        scan_pos = tm.end(0)
      end

      pos = scan_pos
    end

    out
  end
end

Liquid::Template.register_filter(ReadingTimeFilter)
