# The charts of the articles: assets/data/article-charts.json plus one file per article in
# assets/data/article-charts/<slug>.json. Articles written in parallel each add their own
# file, so their pull requests never touch the same lines. Pages keep pointing at
# /assets/data/article-charts.json: the build splits it per page (chart_data_per_page.rb)
# and writes the merged file to that path, so the full-file fallback has every chart too.
# The source line of a chart also says what the Finance Toolkit did (_scripts/chart_sources.py).
require "json"

module ArticleChartData
  SOURCE = "assets/data/article-charts.json"
  DIR = "assets/data/article-charts"

  def self.extra_files(site)
    Dir[File.join(site.source, DIR, "*.json")].sort
  end

  USE = {
    "calculated" => ". Calculated with the Finance Toolkit",
    "via" => ". Retrieved with the Finance Toolkit",
  }.freeze

  def self.name_toolkit(site, all)
    output = IO.popen(["python3", "_scripts/chart_sources.py"], chdir: site.source, &:read)
    raise "_scripts/chart_sources.py failed" unless $?.success?

    JSON.parse(output).each do |id, kind|
      chart = all[id]
      next unless chart

      [chart, *chart["tabs"]].each do |part|
        source = part["source"].to_s
        next if source.empty? || source.include?("Finance Toolkit")

        part["source"] = source.sub(/\.\s*\z/, "") + USE.fetch(kind)
      end
    end
  end

  def self.charts(site)
    @charts = nil if @charts_for != site.time
    @charts_for = site.time
    @charts ||= begin
      all = JSON.parse(File.read(File.join(site.source, SOURCE)))["charts"] || {}
      extra_files(site).each do |file|
        all.merge!(JSON.parse(File.read(file))["charts"] || {})
      end
      name_toolkit(site, all)
      all
    end
  end
end

Jekyll::Hooks.register :site, :post_write do |site|
  next if ArticleChartData.extra_files(site).empty?

  File.write(File.join(site.dest, ArticleChartData::SOURCE), JSON.generate("charts" => ArticleChartData.charts(site)))
end
