# Every Finance Toolkit method that has a docs page, for the metric wall on the MCP page
# (_includes/mcp-metric-wall.html). Read from the docs sidebars in _data/navigation.yml, so
# the wall follows the docs. Collected before docs_metric_pages.rb rewrites the sidebars, and
# pointed at the method pages once it has made them.
module FtMetricWall
  AREAS = [
    ["ratios", "Ratios"], ["models", "Models"], ["technicals", "Technicals"], ["risk", "Risk"],
    ["performance", "Performance"], ["options", "Options"], ["fixedincome", "Fixed Income"],
    ["economics", "Economics"], ["econometrics", "Econometrics"],
    ["portfolio-optimization", "Portfolio"], ["portfolio", "Portfolio"], ["etf", "ETFs"],
    ["discovery", "Discovery"], [nil, "Company Data"],
  ].freeze

  # the line under the wall: areas combined into a few groups, each rounded down to 50 ("350+")
  GROUPS = [
    ["Ratios, models and company data", ["Ratios", "Models", "Company Data", "ETFs", "Discovery"]],
    ["Economics and econometrics", ["Economics", "Econometrics"]],
    ["Performance and portfolios", ["Performance", "Portfolio"]],
    ["Technical indicators", ["Technicals"]],
    ["Options and bonds", ["Options", "Fixed Income"]],
    ["Risk measures", ["Risk"]],
  ].freeze

  class Generator < Jekyll::Generator
    priority :highest

    def generate(site)
      nav = site.data["navigation"] || {}
      seen = {}
      lanes = Hash.new { |h, k| h[k] = [] }
      AREAS.each do |key, label|
        items = nav[key ? "financetoolkit-docs-#{key}" : "financetoolkit-docs"] || []
        prefix = "/projects/financetoolkit/docs#{key ? "/#{key}" : ''}#get_"
        walk = lambda do |list|
          list.each do |item|
            url = item["url"].to_s
            if url.start_with?(prefix) && !seen[url]
              seen[url] = true
              lanes[label] << { "title" => item["title"], "url" => url, "area" => label }
            end
            walk.call(item["children"] || [])
          end
        end
        walk.call(items)
      end
      # round robin over the areas, so the first rows of the wall show every area
      mixed = []
      queues = lanes.values.map(&:dup)
      mixed.concat(queues.map(&:shift).compact) until queues.all?(&:empty?)
      areas = GROUPS.map do |name, parts|
        n = parts.sum { |a| lanes.key?(a) ? lanes[a].size : 0 }
        { "name" => name, "count" => "#{(n / 50) * 50}+", "exact" => n }
      end
      missing = lanes.keys - GROUPS.flat_map(&:last)
      Jekyll.logger.warn("FtMetricWall:", "areas without a group: #{missing.join(', ')}") unless missing.empty?
      site.data["ft_metric_wall"] = { "areas" => areas, "metrics" => mixed }
    end
  end

  # after DocsMetricPages (priority :high) has filled URL_MAP: module#anchor => method page
  class Links < Jekyll::Generator
    priority :normal

    def generate(site)
      wall = site.data["ft_metric_wall"] or return
      map = defined?(DocsMetricPages::URL_MAP) ? DocsMetricPages::URL_MAP : {}
      wall["metrics"].each do |m|
        base, anchor = m["url"].split("#", 2)
        m["url"] = map["#{base}##{anchor.downcase}"] || m["url"]
      end
    end
  end
end
