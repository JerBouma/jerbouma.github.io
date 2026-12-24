require "json"
require_relative "article_chart_data"
require "kramdown"

# The Medium version of every live article, shown on the unlisted page
# _pages/m7r4.html, ready to paste into a new Medium story. Converted on every
# build from the article's own text, so it never drifts from the original.
# Articles scheduled for later are listed as upcoming, with their date, so
# they can be prepared on Medium ahead of time.
#
# Medium has no interactive charts, tables, formulas, diagrams, collapsible
# sections or more than two heading levels, so:
#
# - each chart becomes a static image, /assets/images/medium/<chart id>.png,
#   rendered in the deploy by _scripts/build-medium-images.js from the list
#   this plugin writes to /assets/images/medium/manifest.json. A chart with tabs
#   becomes one image without tab buttons (<chart id>.png) with its tabs as panels:
#   two side by side, three as two side by side and one full width below, four as
#   a grid of 2x2 (the layout is made in _scripts/build-medium-images.js); a dashboard of
#   charts (.mcp-show__grid) one image named after its first chart (-grid.png);
# - tables become aligned plain-text code blocks;
# - ## headings become Medium's large heading (h3), ### its small one (h4);
# - the code and MCP question behind each chart, the chart notes, scripts and
#   Liquid tags stay on the site; relative links and images become absolute;
# - source notes (footnotes) lose their markers; the sources and Data and method are left out and the
#   closing line sends the reader to the original article for them;
# - the cover and its credit open the story, the key points follow it, and a
#   closing line links the original, which is also the canonical URL.
module MediumVersions
  module_function

  IMAGES = "/assets/images/medium".freeze
  # added to every chart image's address, so a new layout isn't served from a cache
  VERSION = "?v=2".freeze

  # Medium's preview subtitle takes at most 140 characters: the longest of a
  # medium_subtitle, the standfirst and the excerpt that fits, else the longest
  # first sentence of one of them that fits, else the shortest cut at a word.
  SUBTITLE_MAX = 140

  def subtitle(data)
    texts = [data["medium_subtitle"], data["standfirst"], data["excerpt"]].compact.map { |t| t.to_s.strip }.reject(&:empty?)
    return "" if texts.empty?
    fits = texts.select { |t| t.length <= SUBTITLE_MAX }
    return fits.max_by(&:length) if fits.any?
    firsts = texts.map { |t| t[/\A.+?[.!?](?=\s+[A-Z"(]|\z)/m] || t }.select { |t| t.length <= SUBTITLE_MAX }
    return firsts.max_by(&:length) if firsts.any?
    cut = texts.min_by(&:length)[0, SUBTITLE_MAX - 1]
    cut.sub(/\s+\S*\z/, "").sub(/[,;:]\z/, "") + "…"
  end

  def absolute(text, url)
    text.gsub(/\]\(\//, "](#{url}/").gsub(/(src|href)="\//, "\\1=\"#{url}/")
  end

  def plain_cell(cell)
    cell.strip.gsub(/<[^>]+>/, "").gsub(/\*\*(.*?)\*\*/, '\1').gsub(/(?<!\w)\*(.*?)\*/, '\1')
        .gsub(/\[([^\]]*)\]\([^)]*\)/, '\1').gsub("`", "").gsub("\\|", "|")
  end

  # Medium has no tables: consecutive table lines become one code block with
  # the columns padded, so the table still reads as a table.
  def tables_to_code(text)
    out = []
    table = []
    flush = lambda do
      unless table.empty?
        rows = table.reject { |l| l =~ /\A\|?[\s:|-]+\|?\z/ }
                    .map { |l| l.sub(/\A\|/, "").sub(/\|\z/, "").split(/(?<!\\)\|/).map { |c| plain_cell(c) } }
        widths = rows.map(&:length).max.times.map { |i| rows.map { |r| r[i].to_s.length }.max }
        lines = rows.map { |r| widths.each_with_index.map { |w, i| r[i].to_s.ljust(w) }.join("   ").rstrip }
        out << "" << "```" << lines << "```" << ""
        table.clear
      end
    end
    in_fence = false
    text.each_line(chomp: true) do |line|
      in_fence = !in_fence if line.lstrip.start_with?("```")
      if !in_fence && line.lstrip.start_with?("|") then table << line.strip
      else
        flush.call
        out << line
      end
    end
    flush.call
    out.flatten.join("\n")
  end

  # inline HTML to Markdown, for the text inside a component
  def inline_md(html)
    html.to_s
        .gsub(%r{<i\b[^>]*>\s*</i>}, "")
        .gsub(%r{<(strong|b)>(.*?)</\1>}m) { "**#{Regexp.last_match(2).strip}**" }
        .gsub(%r{<em>(.*?)</em>}m) { "*#{Regexp.last_match(1).strip}*" }
        .gsub(%r{<code>(.*?)</code>}m) { "`#{Regexp.last_match(1)}`" }
        .gsub(%r{<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>}m) { "[#{Regexp.last_match(2).gsub(/<[^>]+>/, '').strip}](#{Regexp.last_match(1)})" }
        .gsub(/<[^>]+>/, "")
        .gsub(/[ \t]+/, " ")
        .strip
  end

  # The article components (_sass/_article-components.scss) as plain Markdown:
  # lists, bold lines, quotes and links.
  def components_to_md(text)
    text = text.gsub(%r{<div class="ca-nav[^"]*">.*?</div>}m, "")
    text = text.gsub(%r{<div class="ca-strip">(.*?)\n</div>}m) do
      Regexp.last_match(1).scan(%r{<strong>(.*?)</strong>\s*<span>(.*?)</span>}m)
                          .map { |a, b| "- **#{inline_md(a)}** · #{inline_md(b)}" }.join("\n") + "\n"
    end
    text = text.gsub(%r{<div class="article-cta">(.*?)\n</div>}m) do
      inner = Regexp.last_match(1)
      title = inner[%r{<p class="article-cta__title">(.*?)</p>}m, 1]
      body = inner.scan(%r{<p>(.*?)</p>}m).flatten.map { |b| inline_md(b) }
      links = inner[%r{<p class="article-cta__actions">(.*?)</p>}m, 1].to_s
                   .scan(%r{<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>}m)
                   .map { |u, t| "[#{inline_md(t)}](#{u})" }
      ["**#{inline_md(title)}**", *body, links.join(" · ")].reject(&:empty?).join("\n\n") + "\n"
    end
    text = text.gsub(%r{<div class="ca-cards[^"]*">(.*?)\n</div>}m) do
      Regexp.last_match(1).scan(%r{<p class="ca-card-title">(.*?)</p>\s*<p>(.*?)</p>}m)
                          .map { |t, b| "- **#{inline_md(t)}**: #{inline_md(b)}" }.join("\n") + "\n"
    end
    text = text.gsub(%r{<div class="ca-clients">(.*?)\n</div>}m) do
      Regexp.last_match(1).scan(%r{<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>}m)
                          .map { |u, t| "- [#{inline_md(t)}](#{u})" }.join("\n") + "\n"
    end
    text = text.gsub(%r{<div class="ca-q">[^\n]*?<p>([^\n]*?)<span class="ca-q__tool">([^\n]*?)</span></p></div>}) do
      "> **Question:** #{inline_md(Regexp.last_match(1))}\n>\n> *#{inline_md(Regexp.last_match(2))}*\n"
    end
    text = text.gsub(%r{<div class="ca-q">[^\n]*?<p>([^\n]*?)</p></div>}) { "> **Question:** #{inline_md(Regexp.last_match(1))}\n" }
    text = text.gsub(%r{<div class="mcp-show__meta">(.*?)</div>}m) do
      "*" + Regexp.last_match(1).scan(%r{<span><b>(.*?)</b>(.*?)</span>}m).map { |a, b| "#{inline_md(a)} #{inline_md(b)}" }.join(" · ") + "*\n"
    end
    text = text.gsub(%r{<details class="mcp-show__trace"><summary>(.*?)</summary><ol>(.*?)</ol></details>}m) do
      title = inline_md(Regexp.last_match(1))
      steps = Regexp.last_match(2).scan(%r{<li><code>(.*?)</code><span>(.*?)</span></li>}m)
                                  .each_with_index.map { |(c, d), i| "#{i + 1}. `#{c}`: #{inline_md(d)}" }
      "**#{title}:**\n\n#{steps.join("\n")}\n"
    end
    text = text.gsub(%r{<div class="mcp-show__verdict"><p class="mcp-show__label">(.*?)</p><p>(.*?)</p></div>}m) do
      "**#{inline_md(Regexp.last_match(1))}:** #{inline_md(Regexp.last_match(2))}\n"
    end
    text = text.gsub(%r{<div class="ca-nums">(.*?)</div>}m) do
      Regexp.last_match(1).scan(%r{<span><b>(.*?)</b>(.*?)</span>}m)
                          .map { |a, b| "- **#{inline_md(a)}** #{inline_md(b)}" }.join("\n") + "\n"
    end
    text.gsub(%r{<div class="ca-take"><p>(.*?)</p></div>}m) { "**Takeaway:** #{inline_md(Regexp.last_match(1))}\n" }
  end

  # Medium has no code blocks inside list items: a numbered list that holds one
  # becomes numbered paragraphs, with the code as its own block in between.
  def steps_with_code(text)
    lines = text.split("\n", -1)
    out = []
    i = 0
    while i < lines.length
      if lines[i] =~ /\A\d+\.\s/
        j = i
        j += 1 while j < lines.length && (lines[j] =~ /\A\d+\.\s/ || lines[j] =~ /\A\s+\S/ || (lines[j].strip.empty? && lines[j + 1].to_s =~ /\A(\d+\.\s|\s+\S)/))
        block = lines[i...j]
        if block.any? { |l| l =~ /\A\s+```/ }
          block.each do |l|
            if l =~ /\A(\d+)\.\s+(.*)\z/
              out << "" << "**#{Regexp.last_match(1)}.** #{Regexp.last_match(2)}"
            elsif l =~ /\A\s+```/
              out << "" if out.last.to_s.strip != "" && !out.last.to_s.start_with?("```") && l.strip.length > 3
              out << l.strip
            else
              out << l.sub(/\A\s{1,4}/, "")
            end
          end
          out << ""
        else
          out.concat(block)
        end
        i = j
      else
        out << lines[i]
        i += 1
      end
    end
    out.join("\n")
  end

  # On the site a chart has tabs; in these copies its tabs are the panels of one image.
  # Tabs of an app ("the Connectors tab"), a battery's metal tab and code keep their name.
  def tabs_to_panels(text)
    in_fence = false
    text.each_line.map do |line|
      in_fence = !in_fence if line.lstrip.start_with?("```")
      next line if in_fence

      # odd pieces are inline code
      line.split(/(`[^`]*`)/).each_with_index.map do |part, i|
        next part if i.odd?

        part.gsub(/\bSwitch between the tabs\b/, "Compare the panels")
            .gsub(/(?<!Connectors )(?<!Connectors\*\* )(?<!metal )\btab(s?)\b/, 'panel\1')
      end.join
    end.join
  end

  def escape(text)
    text.to_s.gsub("&", "&amp;").gsub("<", "&lt;").gsub(">", "&gt;").gsub('"', "&quot;")
  end

  def figure(src, alt, caption_html = nil)
    cap = caption_html ? "<figcaption>#{caption_html}</figcaption>" : ""
    "\n\n<figure><img src=\"#{src}\" alt=\"#{escape(alt)}\">#{cap}</figure>\n\n"
  end

  # The HTML that is pasted into Medium: Medium's two heading sizes, plain code
  # blocks (Medium drops highlighting markup), no ids or classes.
  def medium_html(markdown)
    html = Kramdown::Document.new(markdown, input: "GFM", hard_wrap: false, syntax_highlighter: nil,
                                            auto_ids: false, parse_block_html: false).to_html
    html.gsub(%r{<h[56]\b[^>]*>(.*?)</h[56]>}m) { "<p><strong>#{Regexp.last_match(1)}</strong></p>" }
        .gsub(%r{<h4\b[^>]*>(.*?)</h4>}m) { "<p><strong>#{Regexp.last_match(1)}</strong></p>" }
        .gsub(%r{<h3\b[^>]*>(.*?)</h3>}m) { "<h4>#{Regexp.last_match(1)}</h4>" }
        .gsub(%r{<h2\b[^>]*>(.*?)</h2>}m) { "<h3>#{Regexp.last_match(1)}</h3>" }
        .gsub(/ (class|id)="[^"]*"/, "")
  end

  def chart_specs(site)
    @chart_specs ||= begin
      ArticleChartData.charts(site)
    rescue StandardError
      {}
    end
  end

  def medium(page, site, url)
    text = page.content.dup
    original = "#{url}#{page.url.sub(/\.html\z/, '')}"
    notes = []
    charts = []
    grids = []
    cells = {}
    # the code behind a chart (captured for its Python button) stays on the site
    text.gsub!(/\{%-?\s*capture\s+\w+\s*-?%\}.*?\{%-?\s*endcapture\s*-?%\}\n*/m, "")
    # "Reproduce it" points to the chart buttons, which only exist on the site
    text.gsub!(/^\*\*Reproduce it[:.]?\*\*[:.]?[^\n]*\n?/, "")
    # the sources and "Data and method" stay on the site: the closing line sends the reader there
    text = text[0...text.index(/^\#{2,3} Data and method/)] if text.match?(/^\#{2,3} Data and method/)
    # source notes: the markers and their list stay on the site
    text.gsub!(/^\[\^[^\]]+\]:.*\n?/, "")
    text.gsub!(/\[\^[^\]]+\]/, "")
    notes << "Formulas don't render on Medium: replace each with an image or plain text." if text.include?("$$") || text.include?("\\(")
    if text.include?("mermaid")
      notes << "The diagram doesn't come along: take a screenshot of it from the original and add it by hand."
      text.gsub!(%r{<div class="mermaid"[^>]*>.*?</div>}m, "\n*[Diagram: see the original article]*\n")
    end
    # a dashboard of charts is one image, named after its first chart
    text.gsub!(%r{<div class="mcp-show__grid">\n(.*?)\n</div>\n}m) do
      found = Regexp.last_match(1).scan(/include ft-chart\.html\s+id="([^"]+)"[^%]*?label="([^"]*)"/)
      next "" if found.empty?

      grids << found[0][0]
      cells[found[0][0]] = found.map(&:first)
      figure("#{url}#{IMAGES}/#{found[0][0]}-grid.png#{VERSION}", found.map(&:last).join("; "))
    end
    text.gsub!(/\{%\s*include ft-chart\.html\s+id="([^"]+)"[^%]*?label="([^"]*)"(?:(?!%\}).)*%\}/m) do
      id, label = Regexp.last_match(1), Regexp.last_match(2)
      spec = chart_specs(site)[id] || {}
      if spec["type"] == "tabs" && spec["tabs"].is_a?(Array) && spec["tabs"].length > 1
        # Medium has no tabs to click: all tabs sit in one image, as panels next to each other
        tabs = spec["tabs"]
        charts << { "id" => id, "tabs" => tabs.length }
        figure("#{url}#{IMAGES}/#{id}.png#{VERSION}", "#{label}: #{tabs.map { |tab| tab['label'] }.join(', ')}")
      else
        charts << { "id" => id, "tabs" => 0 }
        figure("#{url}#{IMAGES}/#{id}.png#{VERSION}", label)
      end
    end
    tables = text.scan(/^\s*\|.*\|\s*$/).length.positive?
    notes << "The tables are plain-text code blocks, since Medium has no tables." if tables
    text = components_to_md(text)
    text = steps_with_code(text)
    text.gsub!(%r{<script\b.*?</script>}m, "")
    text.gsub!(/\{%-?\s*(raw|endraw|include [^%]*)\s*-?%\}/, "")
    notes << "Liquid output ({{ }}) is left in the text: check those spots." if text.include?("{{")
    text.gsub!(/\{:[^}]*\}/, "")
    text.gsub!(%r{^\s*</?div\b[^>]*>\s*$}, "")
    text = tables_to_code(absolute(tabs_to_panels(text), url))

    head = []
    if (cover = page.data["cover"]).is_a?(Hash) && cover["image"]
      credit = cover["credit"].to_s
      credit = "<a href=\"#{cover['link']}\">#{escape(credit)}</a>" if cover["link"] && !credit.empty?
      head << figure("#{url}#{cover['image']}", cover["alt"].to_s, credit.empty? ? nil : credit)
    end
    if page.data["key_points"].is_a?(Array) && page.data["key_points"].any?
      head << "**Key points**\n\n" + page.data["key_points"].map { |k| "- #{k}" }.join("\n")
    end
    closing = "*The sources and the data and method of this article are in [the original on jeroenbouma.com](#{original}), where the charts are interactive.*"
    body = [*head, text.gsub(/\n{3,}/, "\n\n").strip, "---", closing].join("\n\n")
    [body, notes, charts, grids, cells]
  end

  # An unlisted page with only the charts of a scheduled article, so the deploy can draw
  # their images before the article is live. Under /m7r4, so robots.txt keeps it out too.
  def chart_page(site, slug, article)
    page = Jekyll::PageWithoutAFile.new(site, site.source, "m7r4/charts", "#{slug}.html")
    # a dashboard keeps its grid, so its image can be drawn as it is on the article
    blocks = article.content.scan(%r{<div class="mcp-show__grid">\n.*?\n</div>\n|\{%-?\s*include ft-chart\.html(?:(?!%\}).)*%\}}m).map do |block|
      next block if block.start_with?("<div")

      id = block[/id="([^"]+)"/, 1]
      label = block[/label="([^"]*)"/, 1]
      %({% include ft-chart.html id="#{id}" src="/assets/data/article-charts.json" label="#{label}" %})
    end
    page.content = (blocks + ["{% include ft-charts-script.html %}"]).join("\n\n")
    page.data.merge!("permalink" => "/m7r4/charts/#{slug}", "title" => "Charts", "layout" => "single", "classes" => "wide-sidebar article-document",
                     "author_profile" => false, "sitemap" => false, "noindex" => true, "search" => false, "share" => false)
    page
  end

  class Generator < Jekyll::Generator
    safe true
    priority :lowest

    def generate(site)
      url = site.config["url"].to_s.sub(%r{/\z}, "")
      live = site.pages.select { |p| p.data["collection"] == "article" }
                 .sort_by { |p| p.data["date"].to_s }.reverse
      # articles scheduled for later (_plugins/scheduled_articles.rb), soonest first
      upcoming = (defined?(ScheduledArticles) ? ScheduledArticles.pages : []).sort_by { |p| p.data["date"].to_s }
      manifest = []
      site.data["medium_articles"] = (live + upcoming).map do |page|
        is_upcoming = upcoming.include?(page)
        body, notes, charts, grids, cells = MediumVersions.medium(page, site, url)
        slug = File.basename(page.url.sub(/\.html\z/, ""))
        if is_upcoming
          # the article itself isn't built yet: its charts are drawn from a page with only them
          path = "/m7r4/charts/#{slug}.html"
          site.pages << MediumVersions.chart_page(site, slug, page)
        else
          path = page.url.sub(%r{/\z}, "/index.html")
          path += ".html" unless File.extname(path) == ".html"
        end
        manifest << { "page" => path, "charts" => charts, "grids" => grids, "cells" => cells } if charts.any? || grids.any?
        tags = (page.data["tags"] || []).map { |t| t.split(/\s*&\s*/) }.flatten
        {
          "id" => slug,
          "upcoming" => is_upcoming,
          "title" => page.data["title"],
          "date" => page.data["date"],
          "url" => "#{url}#{page.url.sub(/\.html\z/, '')}",
          "subtitle" => MediumVersions.subtitle(page.data),
          "tags" => (tags + ["Economics", "Finance", "Data Analysis"]).uniq.first(5),
          "html" => MediumVersions.medium_html(body),
          "notes" => notes,
        }
      end
      file = Jekyll::PageWithoutAFile.new(site, site.source, IMAGES, "manifest.json")
      file.content = JSON.pretty_generate(manifest)
      file.data["layout"] = nil
      file.data["sitemap"] = false
      file.data["render_with_liquid"] = false
      site.pages << file
    end
  end
end
