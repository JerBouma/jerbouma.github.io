# The charts of the articles: assets/data/article-charts.json plus one file per article in
# assets/data/article-charts/<slug>.json. Articles written in parallel each add their own
# file, so their pull requests never touch the same lines. Pages keep pointing at
# /assets/data/article-charts.json: the build splits it per page (chart_data_per_page.rb)
# and writes the merged file to that path, so the full-file fallback has every chart too.
require "json"

module ArticleChartData
  SOURCE = "assets/data/article-charts.json"
  DIR = "assets/data/article-charts"

  def self.extra_files(site)
    Dir[File.join(site.source, DIR, "*.json")].sort
  end

  def self.charts(site)
    @charts = nil if @charts_for != site.time
    @charts_for = site.time
    @charts ||= begin
      all = JSON.parse(File.read(File.join(site.source, SOURCE)))["charts"] || {}
      extra_files(site).each do |file|
        all.merge!(JSON.parse(File.read(file))["charts"] || {})
      end
      all
    end
  end
end

Jekyll::Hooks.register :site, :post_write do |site|
  next if ArticleChartData.extra_files(site).empty?

  File.write(File.join(site.dest, ArticleChartData::SOURCE), JSON.generate("charts" => ArticleChartData.charts(site)))
end
