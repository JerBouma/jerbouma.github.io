# The articles as answers in the Playground (/playground): the question an article answers, its
# charts, and behind them the Python code and the questions for the MCP server. Built from the
# articles themselves, so an answer changes with its article. The scheduled ones are in it too;
# their answer gets a link to the article once that is published. An article whose charts have no
# question for the MCP server (the guides on setting it up) is answered with its text, and only
# once the article can be read.
#
# Written into the build:
# - /assets/data/playground-articles.json, the list the questions are matched against:
#   {id, q: question, t: title, a: excerpt, s: series, u: page once it is published};
# - /assets/data/playground/<id>.json per article, loaded when its question is opened:
#   {order: [[chart id, label]], steps: [{t: label, q: question for the MCP server}], code: one
#   Python script, points: key points, thumb: a small drawing of its first chart};
# - /assets/data/article-charts/<id>.json, the charts of that answer, with their source lines as
#   on the article's own page (the file of that name in the repository has them unfinished).
#
# The questions are in _data/playground_questions.yml; an article without one uses its title.
require "json"
require "yaml"
require_relative "article_chart_data"
require_relative "article_script"
require_relative "playground_thumbs"

module PlaygroundArticles
  CHART = /\{%-?\s*include\s+ft-chart\.html\s+(.*?)-?%\}/m
  # an argument that is being removed from the Finance Toolkit: a chart that still passes it is
  # shown without its code
  OLD_ARGUMENT = "accept_licence"

  module_function

  def attribute(args, name) = args[/\b#{name}="([^"]*)"/, 1]

  # the charts of an article, in order: {id, label, question, code}
  def charts(content)
    code = content.scan(ArticleScript::CAPTURE).to_h { |name, body| [name, body[ArticleScript::FENCE, 1].to_s] }
    content.scan(CHART).map do |(args)|
      source = code[args[/\bcode=(code_\w+)/, 1]].to_s
      source = "" if source.include?(OLD_ARGUMENT)
      { id: attribute(args, "id"), label: attribute(args, "label"), question: attribute(args, "mcp"), code: source }
    end
  end

  # one script with "# [2] ..." above the code of the second chart (assets/js/mcp-chat.js, python())
  def script(list)
    numbered = list.each_with_index.reject { |chart, _| chart[:code].strip.empty? }
    return nil if numbered.empty?

    imports, bodies = ArticleScript.merge(numbered.map { |chart, _| chart[:code] })
    parts = numbered.zip(bodies).map { |(chart, i), body| "# [#{i + 1}] #{chart[:label]}\n#{body}" }
    "# pip install financetoolkit\n#{imports.join("\n")}\n\n#{parts.join("\n\n")}\n"
  end

  def build(site)
    specs = ArticleChartData.charts(site)
    questions = site.data["playground_questions"] || {}
    live = site.pages.select { |page| page.data["collection"] == "article" }.map { |page| page.url.sub(/\.html\z/, "") }
    files = {}
    drawn = {}
    index = Dir[File.join(site.source, "_pages/articles/*.md")].sort.filter_map do |path|
      _, front, content = File.read(path).split(/^---\s*$\n?/, 3)
      data = YAML.safe_load(front, permitted_classes: [Date, Time])
      next if data["published"] == false

      list = charts(content).select { |chart| specs.key?(chart[:id]) }
      id = File.basename(path, ".md")
      url = data["permalink"] || "/articles/#{id}"
      asked = list.any? { |chart| chart[:question] }
      next unless asked || live.include?(url)

      list = [] unless asked
      source = script(list)
      drawn[id] = list.to_h { |chart| [chart[:id], specs[chart[:id]]] } if asked
      files[id] = {
        "order" => list.map { |chart| [chart[:id], chart[:label]] },
        "steps" => list.map { |chart| { "t" => chart[:label], "q" => chart[:question] }.compact },
        "code" => source,
        "points" => data["key_points"],
        "thumb" => (PlaygroundThumbs.svg(specs[list.first[:id]]) if asked),
      }.compact
      { "id" => id, "q" => questions[id] || data["title"], "t" => data["title"], "a" => data["excerpt"],
        "s" => data["series"] || "ideas", "u" => (url if live.include?(url)) }.compact
    end
    [index, files, drawn]
  end
end

Jekyll::Hooks.register :site, :post_write do |site|
  index, files, drawn = PlaygroundArticles.build(site)
  dir = File.join(site.dest, "assets/data/playground")
  FileUtils.mkdir_p(dir)
  charts = File.join(site.dest, ArticleChartData::DIR)
  FileUtils.mkdir_p(charts)
  drawn.each { |id, specs| File.write(File.join(charts, "#{id}.json"), JSON.generate("charts" => specs)) }
  files.each { |id, answer| File.write(File.join(dir, "#{id}.json"), JSON.generate(answer)) }
  File.write(File.join(site.dest, "assets/data/playground-articles.json"), JSON.generate(index))
  Jekyll.logger.info "Playground:", "#{index.size} articles"
end
