# Sources of an article as numbered notes: the text carries small markers (kramdown footnotes,
# `claim.[^label]` with a `[^label]: [Title](url)` line before "### Data and method") and the list
# sits at the end of the page, folded like the Data and method note above it.
module ArticleSources
  LIST = %r{\s*<div class="footnotes"[^>]*>\s*(<ol\b.*?</ol>)\s*</div>}m

  # opens the folded list (or note) when a marker jumps into it
  SCRIPT = <<~HTML.freeze
    <script>
    (function () {
      function open() {
        var el = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
        var box = el && el.closest("details");
        if (box && !box.open) { box.open = true; el.scrollIntoView(); }
      }
      window.addEventListener("hashchange", open);
      document.addEventListener("click", function (e) { if (e.target.closest('a[href^="#fn"]')) setTimeout(open, 0); });
      open();
    })();
    </script>
  HTML

  Jekyll::Hooks.register :pages, :post_render do |page|
    next unless page.data["collection"] == "article" && page.output

    found = page.output.match(LIST)
    next unless found

    block = <<~HTML
      <details class="article-method article-sources">
      <summary class="article-method__summary"><span>Sources</span><span class="article-method__hint">Where the facts in the text come from</span></summary>
      #{found[1].gsub("&#8617;", "&#8593;")}
      </details>
      #{SCRIPT}
    HTML
    html = page.output.sub(LIST, "")
    note = html.index(%(<details class="article-method"))
    close = note && html.index("</details>", note)
    page.output = if close
                    at = close + "</details>".length
                    html[0...at] + "\n" + block + html[at..]
                  else
                    page.output.sub(LIST) { "\n" + block }
                  end
  end
end
