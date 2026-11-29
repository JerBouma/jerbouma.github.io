require "cgi"
require "json"

# The questions the MCP chat demo (/projects/financetoolkit/mcp/try) can answer
# beyond its prepared conversations: every Finance Toolkit function page with an
# MCP question (_data/financetoolkit_mcp/<module>.yml). The chat matches a typed
# question against this index and answers with the function's page: its
# explanation, formula and example result (assets/js/mcp-chat.js).
#
# Written to /assets/data/mcp-chat-index.json as a list of
# {q: question, u: page, t: title, m: module, tool, a: arguments, k: also known as}.
module McpChatIndex
  class Index < Jekyll::PageWithoutAFile; end

  QUESTION = %r{id="mcp-question"><span[^>]*>.*?</span><p>(.*?)</p>}m

  class Generator < Jekyll::Generator
    safe true
    # after the docs pages are generated (DocsMetricPages runs at :high)
    priority :low

    def generate(site)
      keys = DocsMetricPages::CLASSES.to_h { |key, cls| [cls[:name], key] }
      entries = site.pages.filter_map do |page|
        fn = page.data["docs_function"]
        next unless fn
        question = page.content[QUESTION, 1]
        next unless question
        key = keys[page.data["docs_module"]]
        spec = site.data.dig("financetoolkit_mcp", key, fn) || {}
        args = (spec["arguments"] || {}).map { |name, value| "#{name}=#{value}" }.join(", ")
        entry = {
          "q" => CGI.unescapeHTML(question.strip),
          "u" => page.url.sub(/\.html\z/, ""),
          "t" => page.data["title"],
          "m" => page.data["docs_module"],
          "tool" => spec["tool"],
          "i" => fn,
          "a" => args,
        }
        aka = Array(page.data["docs_aka"]).join(", ")
        entry["k"] = aka unless aka.empty?
        entry
      end
      entries.sort_by! { |e| e["u"] }
      index = Index.new(site, site.source, "assets/data", "mcp-chat-index.json")
      index.content = JSON.generate(entries)
      index.data["layout"] = nil
      index.data["sitemap"] = false
      site.pages << index
    end
  end
end
