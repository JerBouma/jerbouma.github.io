# The articles as answers in the Playground (/playground): the question an article answers, its
# charts, and behind them the Python code and the questions for the MCP server. Built from the
# articles themselves, so an answer changes with its article. The scheduled ones are in it too;
# their answer gets a link to the article once that is published. An article whose charts have no
# question for the MCP server (the guides on setting it up) is answered with its text, and only
# once the article can be read.
#
# An article is a short conversation, not one long answer: its question is answered with the
# summary and the first chart, and every other chart is a question of its own after that, with
# what the article says about it, its tools and only its own code.
#
# Written into the build:
# - /assets/data/playground-articles.json, the list the questions are matched against:
#   {id, q: question, t: title, a: excerpt, s: series, u: page once it is published};
# - /assets/data/playground/<id>.json per article, loaded when its question is opened:
#   {parts: [{c: chart id, l: label, t: title, q: question for the MCP server, a: what the article
#   says about it, tools: [[tool, metric]], code: Python}], points: key points, thumb: a small
#   drawing of its first chart};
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

  # the charts of an article, in order, each with the paragraph below it
  def charts(content, catalog)
    code = content.scan(ArticleScript::CAPTURE).to_h { |name, body| [name, body[ArticleScript::FENCE, 1].to_s] }
    content.scan(/#{CHART}\s*([^\n]*)/m).map do |args, after|
      source = code[args[/\bcode=(code_\w+)/, 1]].to_s
      tools, marked = steps(source, catalog)
      { id: attribute(args, "id"), label: attribute(args, "label"), question: attribute(args, "mcp"),
        text: text(after), tools: tools, code: (marked unless source.strip.empty? || source.include?(OLD_ARGUMENT)) }
    end
  end

  # the first sentences of a paragraph, without its links and notes
  def text(paragraph)
    return nil if paragraph.match?(/\A(#|\{%|<|\||-)/) || paragraph.strip.empty?

    plain = paragraph.gsub(/\[\^[^\]]*\]/, "").gsub(/\[([^\]]*)\]\([^)]*\)(\{:[^}]*\})?/, '\1').gsub(/\*\*|(?<!\w)\*|\*(?!\w)/, "").strip
    sentences = plain.split(/(?<=[.?!])\s+(?=[A-Z])/)
    sentences.pop while sentences.size > 1 && sentences.join(" ").size > 380
    sentences.join(" ")
  end

  # the MCP tools that go with the Toolkit methods in the code, and the code with "# [2] ..." above
  # the lines of the second one (assets/js/mcp-chat.js, python())
  def steps(source, catalog)
    lines = source.strip.lines.map(&:chomp)
    calls = source.scan(/(?:\.(\w+))?\.(get_\w+)\(/).uniq(&:last).select { |_, fn| catalog.key?(fn) }
    marks = {}
    tools = calls.each_with_index.map do |(mod, fn), i|
      at = lines.index { |line| line.include?(".#{fn}(") }
      at -= 1 while at.positive? && !lines[at].match?(/\A[A-Za-z_]/)
      entry = catalog[fn]
      marks[at] ||= [i + 1, entry[:title]]
      [entry[:tools][mod] || entry[:tools].values.first, entry[:title]]
    end
    marks.sort.reverse_each do |at, (number, title)|
      if at.positive? && lines[at - 1].start_with?("# ") && at > 1
        lines[at - 1] = lines[at - 1].sub("# ", "# [#{number}] ")
      else
        lines.insert(at, "# [#{number}] #{title}")
      end
    end
    [tools, "#{lines.join("\n")}\n"]
  end

  # every documented method: its MCP tool per module and the name of its page
  def catalog(site)
    names = site.pages.select { |page| page.data["docs_function"] }.group_by { |page| page.data["docs_function"] }
      .transform_values { |pages| pages.map { |page| page.data["title"].to_s }.min_by(&:size) }
    (site.data["financetoolkit_mcp"] || {}).each_with_object({}) do |(mod, methods), all|
      methods.each do |fn, spec|
        next unless spec.is_a?(Hash) && spec["tool"]

        entry = all[fn] ||= { tools: {}, title: names[fn] || fn.delete_prefix("get_").tr("_", " ").capitalize }
        entry[:tools][mod] = spec["tool"]
      end
    end
  end

  def build(site)
    specs = ArticleChartData.charts(site)
    questions = site.data["playground_questions"] || {}
    live = site.pages.select { |page| page.data["collection"] == "article" }.map { |page| page.url.sub(/\.html\z/, "") }
    methods = catalog(site)
    files = {}
    drawn = {}
    index = Dir[File.join(site.source, "_pages/articles/*.md")].sort.filter_map do |path|
      _, front, content = File.read(path).split(/^---\s*$\n?/, 3)
      data = YAML.safe_load(front, permitted_classes: [Date, Time])
      next if data["published"] == false

      list = charts(content, methods).select { |chart| specs.key?(chart[:id]) }
      id = File.basename(path, ".md")
      url = data["permalink"] || "/articles/#{id}"
      asked = list.any? { |chart| chart[:question] }
      next unless asked || live.include?(url)

      list = [] unless asked
      drawn[id] = list.to_h { |chart| [chart[:id], specs[chart[:id]]] } if asked
      files[id] = {
        "parts" => list.map do |chart|
          { "c" => chart[:id], "l" => chart[:label], "t" => specs[chart[:id]]["title"], "q" => chart[:question],
            "a" => chart[:text], "tools" => chart[:tools], "code" => chart[:code] }.compact
        end,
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
