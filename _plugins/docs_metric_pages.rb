require "set"
require "cgi"
require "json"
require "kramdown"
require "uri"

# Structures the Finance Toolkit documentation as one introduction page per
# class plus one page per function.
#
# assets/python/docs.py writes a Markdown page per class (Toolkit, Discovery,
# Ratios, Models, ...) with every function of that class on it. At build time
# this plugin turns each of those into:
#
# - a class page (/projects/financetoolkit/docs/ratios): the intro, the install
#   instructions and a "Getting Started" section that shows how to reach the
#   class, taken from the matching section on the Toolkit page (or, for
#   Toolkit, Discovery and Portfolio, from how their first example creates the
#   class);
# - a page per function (/projects/financetoolkit/docs/ratios/current-ratio)
#   with its description, formula, Python example, parameters and related
#   functions.
#
# The sidebar is how readers move between them: every sidebar entry that
# pointed at a function on a class page now points at the function's page, and
# the "Ratios Module" style entries on the Toolkit page point at the class
# pages. Links in page content are rewritten the same way, and old anchor links
# (the FinanceToolkit README uses them) are forwarded by a small script.
#
# The collect_ functions (collect_profitability_ratios, collect_all_greeks,
# ...) only gather the get_ functions of a module, so the docs leave them out:
# no page, no section on the module page and no sidebar entry. Links to them
# point at the module page and the pages they used to have redirect there. Portfolio's collect_historical_data
# and collect_benchmark_historical_data load data and keep their pages.
#
# Nothing is duplicated in the repository: the pages are cut from docs.py's
# output on every build. Names and grouping come from the docs sidebars in
# _data/navigation.yml; a function without a sidebar entry gets no page and
# stays on its class page.
module DocsMetricPages
  DOCS_ROOT = "/projects/financetoolkit/docs".freeze

  # key => display name, page url and sidebar; function pages live under url
  CLASSES = {
    "toolkit"      => { :name => "Toolkit",      :url => DOCS_ROOT,                     :nav => "financetoolkit-docs" },
    "discovery"    => { :name => "Discovery",    :url => "#{DOCS_ROOT}/discovery",      :nav => "financetoolkit-docs-discovery" },
    "ratios"       => { :name => "Ratios",       :url => "#{DOCS_ROOT}/ratios",         :nav => "financetoolkit-docs-ratios" },
    "models"       => { :name => "Models",       :url => "#{DOCS_ROOT}/models",         :nav => "financetoolkit-docs-models" },
    "options"      => { :name => "Options",      :url => "#{DOCS_ROOT}/options",        :nav => "financetoolkit-docs-options" },
    "technicals"   => { :name => "Technicals",   :url => "#{DOCS_ROOT}/technicals",     :nav => "financetoolkit-docs-technicals" },
    "fixedincome"  => { :name => "Fixed Income", :url => "#{DOCS_ROOT}/fixedincome",    :nav => "financetoolkit-docs-fixedincome" },
    "risk"         => { :name => "Risk",         :url => "#{DOCS_ROOT}/risk",           :nav => "financetoolkit-docs-risk" },
    "performance"  => { :name => "Performance",  :url => "#{DOCS_ROOT}/performance",    :nav => "financetoolkit-docs-performance" },
    "econometrics" => { :name => "Econometrics", :url => "#{DOCS_ROOT}/econometrics",   :nav => "financetoolkit-docs-econometrics" },
    "economics"    => { :name => "Economics",    :url => "#{DOCS_ROOT}/economics",      :nav => "financetoolkit-docs-economics" },
    "etf"          => { :name => "ETF",          :url => "#{DOCS_ROOT}/etf",            :nav => "financetoolkit-docs-etf" },
    "portfolio-optimization" => { :name => "Portfolio Optimization", :url => "#{DOCS_ROOT}/portfolio-optimization", :nav => "financetoolkit-docs-portfolio-optimization" },
    "portfolio"    => { :name => "Portfolio",    :url => "#{DOCS_ROOT}/portfolio",      :nav => "financetoolkit-docs-portfolio" },
  }.freeze

  # classes whose functions fetch data rather than calculate metrics
  DATA_CLASSES = %w[toolkit discovery portfolio].freeze

  # classes created directly rather than reached through a Toolkit instance;
  # their Getting Started example is how their first example creates them
  CONSTRUCTORS = { "toolkit" => "Toolkit", "discovery" => "Discovery", "portfolio" => "Portfolio" }.freeze

  SECTION = /^## (\w+)\n(.*?)(?=^## |\z)/m

  # functions the Finance Toolkit removed or renamed: anchor => [the slug of
  # its old page, the function that replaces it (nil: the class page), or the
  # method page that took its place ("get_moving_average--hull")]. Old links and
  # anchors forward there; a method page under the old slug needs no redirect.
  REMOVED = {
    "discovery" => {
      "sector-performance-sector-performance" => ["sector-performance-sector-performance", "get_sectors_performance"],
    },
    "technicals"  => {
      "get_exponential_moving_average"         => ["exponential-moving-average-ema", "get_moving_average--exponential"],
      "get_double_exponential_moving_average"  => ["double-exponential-moving-average-dema", "get_moving_average--double-exponential"],
      "get_triangular_moving_average"          => ["triangular-moving-average-tma", "get_moving_average--triangular"],
      "get_weighted_moving_average"            => ["weighted-moving-average-wma", "get_moving_average--weighted"],
      "get_hull_moving_average"                => ["hull-moving-average-hma", "get_moving_average--hull"],
      "simple-moving-average-sma"              => ["simple-moving-average-sma", "get_moving_average"],
      "get_negative_volume_index"              => ["negative-volume-index-nvi", "get_volume_index"],
      "get_positive_volume_index"              => ["positive-volume-index-pvi", "get_volume_index--positive"],
      "get_percentage_price_oscillator"        => ["percentage-price-oscillator", "get_moving_average_convergence_divergence--percentage"],
      "get_stochastic_relative_strength_index" => ["stochastic-rsi", "get_stochastic_oscillator--rsi"],
      "get_kaufman_adaptive_moving_average"    => ["kaufman-adaptive-moving-average-kama", "get_moving_average--kaufman-adaptive"],
      "wilders-moving-average"                 => ["wilders-moving-average", "get_moving_average--wilder"],
    },
    "models" => {
      "get_gorden_growth_model"      => ["gordon-growth-model-ggm", "get_gordon_growth_model"],
      "get_extended_dupont_analysis" => ["extended-dupont-analysis", "get_dupont_analysis--extended"],
    },
    "economics"   => { "get_real_gross_domestic_product_usd" => ["real-gdp-usd", "get_gross_domestic_product"] },
    "fixedincome" => {
      "get_option_adjusted_spread" => ["option-adjusted-spread", nil],
      "get_derivative_price"       => ["black-model", nil],
      # the OECD short-term series is the 3-month interbank rate, not a bill yield
      "3-month-government-bond-yield" => ["3-month-government-bond-yield", "get_government_bond_yield--3-month"],
    },
    "options" => { "get_bjerksund_stensland" => ["bjerksund-stensland-model", "get_american_option"] },
    "econometrics" => {
      "get_rolling_correlation" => ["rolling-correlation", "get_correlation"],
      "get_rolling_median" => ["rolling-median", "get_percentile"],
      "get_rolling_percentile" => ["rolling-percentile", "get_percentile"],
      "get_rolling_z_score" => ["rolling-z-score", "get_z_score"],
      "get_rolling_mean_absolute_deviation" => ["rolling-mean-absolute-deviation", "get_mean_absolute_deviation"],
      "get_rolling_standard_error" => ["rolling-standard-error", "get_standard_error"],
      "get_rolling_entropy" => ["rolling-entropy", "get_entropy"],
      "get_rmse"                    => ["root-mean-squared-error-rmse", "get_forecast_error"],
      "get_mae"                     => ["mean-absolute-error-mae", "get_forecast_error"],
      "get_logistic_regression"     => ["logistic-regression", "get_binary_choice_regression"],
      "get_probit_regression"       => ["probit-regression", "get_binary_choice_regression"],
      "get_augmented_dickey_fuller" => ["augmented-dickey-fuller-adf", "get_unit_root_test"],
      "get_phillips_perron_test"    => ["phillips-perron-test", "get_unit_root_test"],
      "get_zivot_andrews_test"      => ["zivot-andrews-test", "get_unit_root_test"],
      "get_breusch_pagan_test"      => ["breusch-pagan-test", "get_heteroskedasticity_test"],
      "get_white_test"              => ["white-test", "get_heteroskedasticity_test"],
    },
    "performance" => {
      "get_treynor_mazuy_model" => ["treynor-mazuy-model", "get_market_timing_model"],
      "get_henriksson_merton_model" => ["henriksson-merton-model", "get_market_timing_model"],
      "get_jensens_alpha" => ["jensen-s-alpha", "get_alpha"],
    },
    "portfolio-optimization" => {
      "get_minimum_cvar_weights"       => ["minimum-cvar", "get_mean_risk_weights"],
      "get_minimum_drawdown_weights"   => ["minimum-drawdown", "get_mean_risk_weights"],
      "get_maximum_cvar_ratio_weights" => ["maximum-cvar-ratio", "get_mean_risk_weights"],
    },
    "ratios" => {
      "get_net_income_per_ebt" => ["net-income-per-ebt", "get_tax_burden_ratio"],
      "get_ebt_to_ebit" => ["ebt-to-ebit", "get_interest_burden_ratio"],
      "get_ebit_to_revenue" => ["ebit-to-revenue", "get_operating_margin"],
      "get_reinvestment_rate" => ["reinvestment-rate", "get_retention_ratio"],
    },
    "risk" => {
      "component-value-at-risk-cvar" => ["component-value-at-risk-cvar", "get_component_value_at_risk"],
      "get_move_significance" => ["move-significance", "/projects/financetoolkit/docs/econometrics/move-significance"],
      "get_corwin_schultz_spread" => ["corwin-schultz-spread", "get_bid_ask_spread--corwin-schultz"],
      "get_abdi_ranaldo_spread"   => ["abdi-ranaldo-spread", "get_bid_ask_spread--abdi-ranaldo"],
      "get_edge_spread"           => ["edge-spread", "get_bid_ask_spread"],
      "get_gjr_garch"             => ["gjr-garch-volatility-model", "get_garch--gjr"],
      "get_gjr_garch_forecast"    => ["gjr-garch-volatility-forecast", "get_garch_forecast"],
      "get_gjr_garch_parameters"  => ["gjr-garch-parameters", "get_garch_parameters"],
      "get_egarch"                => ["egarch-volatility-model", "get_garch--egarch"],
      "get_egarch_forecast"       => ["egarch-volatility-forecast", "get_garch_forecast"],
      "get_egarch_parameters"     => ["egarch-parameters", "get_garch_parameters"],
    },
  }.freeze

  # generated page paths, "page_url#anchor" => new url, and the sidebar urls of
  # the collect_ functions that link to their module instead
  GENERATED = []
  URL_MAP = {}
  RETIRED = []

  class Page < Jekyll::PageWithoutAFile; end

  module_function

  # collect_ functions of the calculating modules, which link to their module
  def collector?(key, anchor)
    anchor.start_with?("collect_") && !DATA_CLASSES.include?(key)
  end

  def slugify(text)
    Jekyll::Utils.slugify(text.to_s.gsub("&", " and "), :mode => "default")
  end

  # anchor => { title:, group: } for every function the class sidebar lists,
  # plus group => [anchors] in sidebar order and anchor => title for the
  # collect_ functions
  def sidebar(site, key)
    cls = CLASSES[key]
    entries = Array(site.data.dig("navigation", cls[:nav]))
    functions = {}
    collectors = {}
    groups = Hash.new { |h, k| h[k] = [] }
    walk = lambda do |items, group|
      items.each do |item|
        url = item["url"].to_s
        if url.start_with?("#{cls[:url]}#")
          anchor = url.split("#", 2).last.downcase
          # on the Toolkit page "#ratios" etc. are class sections, not functions
          if collector?(key, anchor)
            collectors[anchor] ||= item["title"].to_s.strip
          elsif !(anchor == "site-nav" || (key == "toolkit" && CLASSES.key?(anchor)) || functions.key?(anchor))
            functions[anchor] = { :title => item["title"].to_s.strip, :group => group }
            groups[group] << anchor
          end
        end
        walk.call(Array(item["children"]), item["title"].to_s.strip) if item["children"]
      end
    end
    walk.call(entries, cls[:name])
    [functions, groups, collectors]
  end

  # the first sentence of a function's description, for the module overview
  def summary_for(desc)
    para = desc.split(/\n\s*\n/).map { |p| plain(p) }.find { |p| !p.empty? && !p.start_with?("- ", "|") }.to_s
    first = para[/\A.+?[.!?](?=\s+[A-Z(]|\z)/m] || para
    # a sentence that lists every variant is cut at a word, before the list
    first.length > 200 ? first[0, 200].sub(/[\s,:;(]+\S*\z/, "") + "…" : first
  end

  # The module page lists every function with a page of its own, grouped as in
  # the sidebar (the package's topic folders), each with its first sentence.
  def overview(cls, groups, functions, urls, summaries)
    listed = groups.reject { |g, _| g == "Modules" }
                   .map { |g, anchors| [g, anchors.select { |a| urls[a] }] }
                   .reject { |_, anchors| anchors.empty? }
    return "" if listed.empty?
    count = listed.sum { |_, anchors| anchors.size }
    out = +"## All Methods\n\nThe #{cls[:name]} module has #{count} methods, each with a page of its own:\n\n"
    out << "<div class=\"docs-overview\">\n"
    listed.each do |group, anchors|
      out << "<section class=\"docs-overview__group\">\n<h3>#{CGI.escapeHTML(group)}</h3>\n<ul>\n"
      anchors.each do |a|
        summary = summaries[a].to_s
        out << "<li><a href=\"#{urls[a]}\">#{CGI.escapeHTML(functions[a][:title])}</a>"
        out << "<span>#{CGI.escapeHTML(summary)}</span>" unless summary.empty?
        out << "</li>\n"
      end
      out << "</ul>\n</section>\n"
    end
    out << "</div>\n\n"
  end

  # split a function section into its parts
  def parse(body)
    body = body.sub(/\n---\s*\z/, "").strip
    code_at   = body.index("```python")
    args_at   = body.index("**Args:**") || body.index("**Returns:**")
    desc_end  = [args_at, code_at, body.length].compact.min
    desc      = body[0...desc_end].strip
    args      = args_at ? body[args_at...(code_at || body.length)].sub(/\*\*As an example:\*\*\s*\z/, "").strip : ""
    example   = code_at ? body[code_at..].strip : ""
    refs      = desc[REFERENCES].to_s
    desc      = desc.sub(REFERENCES, "").strip
    { :description => desc, :arguments => args, :example => example, :references => refs }
  end

  # docs.py ends a description with "**References:**" and one line per source:
  # "- paper | <citation>" or "- library | Referenced against X's [Y](url)".
  REFERENCES = /\n*\*\*References:\*\*\n\n(?:- (?:paper|library|source) \| .*(?:\n|\z))+/

  # The papers and libraries as one labelled list, for the method pages (with
  # a heading) and for the functions left on the module pages (without).
  def references_list(refs)
    items = refs.scan(/^- (paper|library|source) \| (.*)$/).map do |kind, text|
      %(- <span class="docs-refs__kind">#{kind.capitalize}</span> #{title_link(text)})
    end
    items.join("\n") + "\n{: .docs-refs}\n\n"
  end

  # A function and its variant pages share one docstring; "refs" in
  # _data/docs_variants.yml keeps the sources that belong to one page (lines
  # containing any of the given texts). Without it, every source stays.
  def pick_references(refs, keep)
    return refs if keep.nil? || refs.to_s.empty?
    lines = refs.lines.select { |l| l.start_with?("- ") && keep.any? { |k| l.include?(k) } }
    lines.empty? ? "" : "**References:**\n\n" + lines.join
  end

  # A reference that is one link from end to end links only its title: the part in
  # quotes (Damodaran, A. "[Variables used in Datasets](...)"), or else what follows
  # the publisher (OECD, [Long-term interest rates](...)).
  def title_link(text)
    m = text.match(/\A\[([^\]]+)\]\(([^)\s]+)\)(\{:[^}]*\})?(.*)\z/) or return text
    label, url, attrs, rest = m[1], m[2], m[3].to_s, m[4]
    link = ->(t) { "[#{t}](#{url})#{attrs}" }
    if (q = label.match(/\A(.*?)(["“])(.+?)(["”])(.*)\z/))
      "#{q[1]}#{q[2]}#{link.call(q[3])}#{q[4]}#{q[5]}#{rest}"
    elsif (c = label.match(/\A([^,]+), (.+)\z/))
      "#{c[1]}, #{link.call(c[2])}#{rest}"
    else
      text
    end
  end

  def references_section(refs)
    return "" if refs.to_s.empty?
    "## References\n{: #references}\n\n" + references_list(refs)
  end

  # A display formula ($$ on its own lines) is left out of plain text; an inline
  # one inside a sentence (docs.py writes "found by minimizing $$\tfrac{1}{2} w' \Sigma w$$")
  # is part of it, so it is written back in plain Unicode.
  def plain(markdown)
    markdown.gsub(/^\s*\$\$\s*\n.*?\n\s*\$\$\s*$/m, " ")
            .gsub(/\$\$(.+?)\$\$/) { math_plain(Regexp.last_match(1)) }
            .gsub(/\[([^\]]+)\]\([^)]+\)(\{:[^}]*\})?/, '\1')
            .gsub(/[*`]/, "")
            .gsub(/(?<![[:alnum:]])_+|_+(?![[:alnum:](])/, "") # emphasis, not snake_case names or σ_p
            .gsub(/\s+/, " ").strip
  end

  MATH_SYMBOLS = {
    "sum" => "Σ", "cdot" => "·", "times" => "×", "approx" => "≈", "leq" => "≤", "geq" => "≥",
    "neq" => "≠", "sim" => "~", "vert" => "|", "ldots" => "...", "partial" => "∂", "div" => "÷",
    "to" => "→", "quad" => ",", "ln" => "ln", "log" => "log", "exp" => "exp", "max" => "max", "min" => "min",
    "alpha" => "α", "beta" => "β", "gamma" => "γ", "delta" => "δ", "epsilon" => "ε", "zeta" => "ζ",
    "eta" => "η", "theta" => "θ", "kappa" => "κ", "lambda" => "λ", "mu" => "μ", "nu" => "ν",
    "xi" => "ξ", "pi" => "π", "rho" => "ρ", "sigma" => "σ", "tau" => "τ", "phi" => "φ", "chi" => "χ",
    "psi" => "ψ", "omega" => "ω", "Gamma" => "Γ", "Delta" => "Δ", "Theta" => "Θ", "Lambda" => "Λ",
    "Pi" => "Π", "Sigma" => "Σ", "Phi" => "Φ", "Psi" => "Ψ", "Omega" => "Ω"
  }.freeze
  SUPERSCRIPTS = { "2" => "²", "3" => "³", "-1" => "⁻¹", "*" => "*", "*2" => "*²" }.freeze

  # The LaTeX of an inline formula as the plain text it was written in: \sigma_{p} is σ_p.
  def math_plain(tex)
    text = tex.dup
    loop do
      before = text.dup
      text.gsub!(/\\(?:text|operatorname)\{([^{}]*)\}/) { Regexp.last_match(1).gsub(/\\(.)/, '\1') }
      text.gsub!(/\\tfrac\{([^{}]*)\}\{([^{}]*)\}/, '\1/\2')
      text.gsub!(/\\(?:hat|widehat)\{([^{}]*)\}/) { "#{Regexp.last_match(1)}̂" }
      text.gsub!(/\\(?:bar|overline)\{([^{}]*)\}/) { "#{Regexp.last_match(1)}̄" }
      text.gsub!(/\\sqrt\{([^{}]*)\}/) { "√(#{Regexp.last_match(1)})" }
      text.gsub!(/_\{([^{}]*)\}/) { s = Regexp.last_match(1); s.match?(/\A[[:alnum:]\\,]+\z/) ? "_#{s}" : "_(#{s})" }
      text.gsub!(/\^\{([^{}]*)\}/) { s = Regexp.last_match(1); SUPERSCRIPTS[s] || "^(#{s})" }
      break if text == before
    end
    text = text.gsub(/\\([A-Za-z]+)/) { MATH_SYMBOLS[Regexp.last_match(1)] || Regexp.last_match(1) }
               .gsub(/\\(.)/, '\1')
               .gsub(/\s+([,)_'^])|([(])\s+/, '\1\2')
               .gsub(/([(\[,]) ?- /, '\1-') # a minus sign: e^(-λt)
               .gsub(/\s+/, " ").strip
    # single symbols side by side are a product written without spaces: λt, w'Σw
    loop do
      joined = text.gsub(/(?<![[:alpha:]])([[:alpha:]]'?) ([[:alpha:]])(?![[:alpha:]_])/, '\1\2')
      break if joined == text
      text = joined
    end
    text
  end

  # A docstring opens with what the function does ("Calculate the Bollinger
  # Bands for a given price series."), which reads like a code manual in a
  # search result. The description starts with what the metric is instead:
  # the next paragraph when the first one only says "Calculate the X", or
  # else the first one without the verb ("The Bollinger Bands, ...: bands
  # around a moving average ...").
  CODE_VERB = /\A(?:Calculates?|Computes?|Gets?|Retrieves?|Returns?|Obtains?|Fetch(?:es)?|Estimates?|Runs?|Performs?|Fits?|Tests?|Collects?|Give|Search|Measures?|Calibrate|Build|List|Backtest|Simulate|Decompose|Mark|Finds?|Turn|Read|Summarize|Compare|Convert|Show|Screen|Remove|Load)\s+/

  def definition_first(paragraphs)
    first = paragraphs.first.to_s
    return paragraphs unless first.match?(CODE_VERB)
    rest = first.sub(CODE_VERB, "")
    sentences = first.split(/(?<=[.!?])\s+(?=[A-Z(])/)
    if sentences.size == 1 && rest.length < 110 && paragraphs[1].to_s.length >= 60 && !paragraphs[1].match?(CODE_VERB)
      return paragraphs.drop(1)
    end
    [rest[0].upcase + rest[1..]] + paragraphs.drop(1)
  end

  # First paragraph of the docstring, topped up with the next paragraphs when
  # it is a one-liner ("Calculate the Ljung-Box test for autocorrelation."),
  # and with a line about the page itself when even that stays short.
  def description_for(desc, closings = nil)
    formula = desc.match?(/^\s*\$\$\s*$/) # a display formula, not one inside a sentence
    paragraphs = desc.split(/\n\s*\n/)
                     .reject { |p| p.lstrip.start_with?("- ", "|") || p.match?(/\A\s*\$\$\s*$/) }
                     .map { |p| plain(p) }
                     .reject { |p| p.empty? || (p.end_with?(":") && p.length < 40) }
    # a sentence that only introduces a list ("It contains the following
    # columns:") means nothing once the list is left out
    paragraphs = paragraphs.map do |p|
      next p unless p.end_with?(":")
      lead = p.sub(/(?<=[.!?])\s+[^.!?]*:\z/, "")
      lead == p ? p : lead
    end
    paragraphs = definition_first(paragraphs)
    text = paragraphs.shift.to_s
    text = "#{text} #{paragraphs.shift}" while text.length < 110 && !paragraphs.empty?
    text = text.sub(/:\z/, ".")
    # whole sentences while they fit, so a search result doesn't end in "..."
    sentences = text.split(/(?<=[.!?])\s+(?=[A-Z(])/)
    fitted = sentences.each_with_object([]) do |sentence, kept|
      break kept if (kept + [sentence]).join(" ").length > 158
      kept << sentence
    end.join(" ")
    if fitted.empty?
      # one long sentence: end it at the last clause break that leaves enough
      # to read ("... (2004): the operating assets minus ..." keeps the part
      # before the colon), and only cut mid-clause when there is none
      cut = text[0, 156]
      stop = [": ", "; ", " – "].lazy.map { |sep| cut.rindex(sep) }.find { |i| i && i >= 70 }
      return "#{cut[0, stop].sub(/[,;:]\z/, "")}." if stop
      return "#{cut[0, cut.rindex(" ") || cut.length].sub(/[,;:]\z/, "")}..."
    end
    closing = (closings || [" With an example in Python."])
                .find { |c| fitted.length + c.length <= 158 && fitted.length < 125 }
    closing ? "#{fitted}#{closing}" : fitted
  end

  # The definition of a page's search result, written for it (_data/docs_descriptions.yml,
  # keyed "module/slug") and closed with what the page holds ("With the formula, how to read
  # it and an example in Python."). A page without one falls back to description_for.
  def written_description(site, url, closings)
    text = site.data.dig("docs_descriptions", url.delete_prefix("#{DOCS_ROOT}/")).to_s.strip
    return nil if text.empty?
    closing = (closings || []).find { |c| text.length + c.length <= 158 }
    "#{text}#{closing}"
  end

  # A page changes with its module's docstrings or with its search description and headings,
  # so its date (sitemap, structured data) is the later of the two files.
  def changed_at(site, class_page)
    texts = LastModified.dates(site)["_data/docs_descriptions.yml"]
    [LastModified.as_time(class_page&.data&.dig("last_modified_at")), texts].compact.max
  end

  # What people add to a metric's name when they search for it, per kind of
  # method: "ljung box test p value", "bollinger bands indicator", "cpi
  # historical data", "sharpe ratio formula". Used for the title, the closing
  # line of the description and the structured data.
  # A technical whose name already says what it is (an Index, an Oscillator), or
  # that is a tool rather than an indicator people chart (labels, sample weights,
  # candlestick patterns), gets no "Indicator".
  INDICATOR_WORDS = /\b(?:Indicators?|Index|Oscillator|Averages?|Ratio|Lines?|Signals?|Filter|Transform|Weights|Sizes|Labels|Points|Levels|Patterns|Candles|Summary|Uniqueness|Analysis|Effects|Gaps|Sweep|Components|Mode|Phase|Period)\z/

  # reads: the page's text says how to read the metric (reads?), so the title and the
  # description may promise it.
  def search_profile(name, key, fn_name, formula, reads = true)
    short = name.sub(/\s*\([^()]*\)\s*\z/, "")
    if key == "options" && short.match?(/\A[A-Z][a-z]+\z/)
      short = "Option #{short}"
      name = "Option #{name}"
    end
    kind = if DATA_CLASSES.include?(key) then :data
           elsif fn_name.to_s.end_with?("_test") || short.match?(/\bTests?\b/) then :test
           elsif key == "technicals" then :indicator
           elsif !formula && %w[economics fixedincome].include?(key) then :series
           else :metric
           end
    # the acronym ranks above "Indicator": "Adaptive Price Zone (APZ)" before
    # "Adaptive Price Zone Indicator"
    names = if kind == :indicator && !short.match?(INDICATOR_WORDS) && !name.match?(/\b(?:Index|Indicator|Cone|Profile)\b|RSI\z/)
              ["#{name} Indicator", name, "#{short} Indicator", short].uniq
            else
              [name, short].uniq
            end
    hook = if kind == :series then "Definition and Historical Data"
           else "#{formula ? 'Formula' : 'Definition'} and #{reads ? 'Interpretation' : 'Example'}"
           end
    closing = case kind
              when :data then ["With every parameter and an example in Python.", "With an example in Python."]
              when :test then ["With the test statistic, how to read the p-value and an example in Python.", "With how to read the p-value and an example in Python."]
              when :indicator
                [("With the formula, how to read its signals and an example in Python." if formula && reads),
                 ("With the formula and an example in Python." if formula),
                 ("With how to read its signals and an example in Python." if reads && !formula), "With an example in Python."].compact
              when :series then ["With the historical data and an example in Python."]
              else
                if formula then [("With the formula, how to read it and an example in Python." if reads), "With the formula and an example in Python."].compact
                else [("With what it means and an example in Python." if reads), "With an example in Python."].compact
                end
              end
    words = case kind
            when :test then ["test", "p-value", "test statistic", "interpretation", "formula"]
            when :indicator then ["indicator", "formula", "calculation", "trading signals", "interpretation"]
            when :series then ["data", "historical data", "definition"] + (key == "economics" ? ["by country"] : [])
            else ["formula", "calculation", "interpretation", "definition"]
            end
    fallback = kind == :series ? "Historical Data" : formula ? "Formula" : "Definition"
    words = words.reject { |w| short.downcase.include?(w.downcase) }
    { :kind => kind, :short => short, :names => names, :hook => hook, :fallback => fallback, :closing => closing.map { |c| " #{c}" },
      :keywords => [short] + words.map { |w| "#{short} #{w}" } + ["#{short} in Python", "Finance Toolkit", "Finance Toolkit MCP"] }
  end

  # The theme runs <title> through markdownify, where a bare "|" turns the
  # title into a table, so the separator is written as an entity (as the
  # theme's own title_separator is); lengths are measured with a plain "|".
  #
  # A method page is read for the theory as much as for the code, so its title
  # names the metric and what the page explains, without "Python" or "MCP"
  # (those are in the description and the structured data), with the word
  # people add for its kind (search_profile):
  # "Bollinger Bands Indicator: Formula and Interpretation", "Consumer Price
  # Index: Definition and Historical Data". The data functions (Toolkit,
  # Discovery, Portfolio) get "Name in Python | Finance Toolkit". When a title runs past
  # 60 characters the added word goes first, then the bracketed acronym, then
  # the part after the colon.
  def seo_title_for(name, key = nil, formula = false, fn_name = nil, reads = true)
    short = name.sub(/\s*\([^()]*\)\s*\z/, "")
    candidates = []
    if key && !DATA_CLASSES.include?(key)
      profile = search_profile(name, key, fn_name, formula, reads)
      candidates += profile[:names].map { |n| "#{n}: #{profile[:hook]}" }
      # the acronym is what many people search for ("macd formula"), so a shorter
      # hook that keeps it beats a longer one without it
      # "Indicator" only with the full hook: "MACD: Formula" beats "MACD Indicator: Formula"
      candidates += profile[:names].reject { |n| n.end_with?(" Indicator") && !name.end_with?("Indicator") }.map { |n| "#{n}: #{profile[:fallback]}" }
      short = profile[:short]
    end
    # a data function is looked for as data to get in code ("income statements python"); a name
    # that is an instruction, or carries its module in brackets, stays as it is
    candidates << "#{name} in Python | Finance Toolkit" if DATA_CLASSES.include?(key) && !name.match?(NOT_A_THING) && !name.end_with?(")")
    candidates += ["#{name} | Finance Toolkit", "#{short} | Finance Toolkit", short]
    title = candidates.find { |t| t.length <= 60 } || short
    title.sub(" | ", " &#124; ")
  end

  # just the argument bullets from the Args block, without Returns/Raises/Notes
  def arguments_for(block)
    args = block[/\*\*Args:\*\*\s*(.*?)(?=\*\*(?:Returns|Raises|Notes|As an example):\*\*|\z)/m, 1].to_s.strip
    args.start_with?("- ") ? args : ""
  end

  # the bullets of the Notes block (what to keep in mind when reading or running
  # the function), without Raises and the example that may follow
  def notes_for(block)
    notes = block[/\*\*Notes:\*\*\s*(.*?)(?=\*\*(?:Raises|Returns|As an example|Args):\*\*|\z)/m, 1].to_s.strip
    notes.empty? ? "" : notes
  end

  # The note bullets that belong on one page of a function. A note naming one of
  # the function's methods ("The Lo Adjusted Sharpe Ratio sums ...") goes to that
  # method's page only; a note naming none goes everywhere. A method is named by the
  # first word that sets its title apart from the function's ("Lo", "Deflated",
  # "Gaussian") followed by the function's name, unless another method's word comes
  # right before it ("Lo Adjusted Sharpe Ratio" names Lo, not Adjusted).
  def notes_for_page(notes, anchor, family)
    return notes if notes.empty? || family.size < 2
    base_words = family.first[1].downcase.scan(/[a-z0-9]+/)
    marks = family.drop(1).map do |a, title|
      own = title.sub(/\s*\([^)]*\)\s*/, " ").split.reject { |w| base_words.include?(w.downcase.gsub(/[^a-z0-9]/, "")) }
      [a, own.first]
    end.reject { |_, w| w.nil? || w.length < 2 }
    return notes if marks.empty?
    firsts = marks.map(&:last).uniq
    # the method word counts when the function's name follows it, perhaps after a
    # list of other methods ("kernel VaR", "the Adjusted, Probabilistic and Deflated
    # Sharpe Ratios"), so "historical return data" does not name Historical VaR
    names = (base_words.select { |w| w.length >= 3 } - %w[the and of at]).map { |w| Regexp.escape(w) }.join("|")
    bullets = notes.split(/^(?=- )/)
    kept = bullets.select do |bullet|
      named = marks.select do |_, word|
        others = firsts - [word]
        behind = others.map { |o| "(?<!#{Regexp.escape(o)} )" }.join
        bullet.match?(/#{behind}\b(?i:#{Regexp.escape(word)})\b(?:(?:,\s*|\s+(?:and|or)\s+|\s+)[A-Z][\w'-]*){0,4}\s+(?i:#{names})\b/)
      end.map(&:first)
      named.empty? || named.include?(anchor)
    end
    kept.join.strip
  end

  def related_heading(key, group)
    name = CLASSES[key][:name]
    unless group == name || group == "Finance Toolkit"
      # a group named by an adjective ("Risk-Adjusted") gets its noun
      return "Related #{group}" if group.split.last.to_s.match?(/s\z/)
      return "Related #{group} #{DATA_CLASSES.include?(key) ? 'Functions' : 'Metrics'}"
    end
    return "Related Models" if key == "models"
    DATA_CLASSES.include?(key) ? "Related #{name} Functions" : "Related #{name} Metrics"
  end

  # "- <u>lag (int &#124; list[int], optional):</u> The lag ... Defaults to 1." bullets,
  # continuation lines included, as [name, type, description]
  ARGUMENT = %r{\A- <u>(\w+) \(([^)]*)\):</u>\s*(.*)\z}m

  def parameters_for(block)
    arguments_for(block).split(/\n(?=- <u>)/).filter_map do |item|
      match = ARGUMENT.match(item.strip)
      next unless match
      type = match[2].gsub("&#124;", "|").sub(/,\s*optional\z/, "").strip
      [match[1], type, match[3].gsub(/\s*\n\s*/, " ").strip]
    end
  end

  # A YAML value as the Python literal it stands for: true -> True, "weekly" -> "weekly"
  def python_literal(value)
    case value
    when true then "True"
    when false then "False"
    when nil then "None"
    when String then value.inspect
    when Array then "[#{value.map { |v| python_literal(v) }.join(', ')}]"
    when Hash then "{#{value.map { |k, v| "#{k.to_s.inspect}: #{python_literal(v)}" }.join(', ')}}"
    else value.to_s
    end
  end

  # an example value: the function's own, else the one for every parameter of
  # that name (_data/financetoolkit_parameters.yml), else the documented default
  def parameter_example(site, fn_name, name, description)
    examples = site.data["financetoolkit_parameters"] || {}
    own = examples.dig("functions", fn_name)
    return python_literal(own[name]) if own&.key?(name)
    return python_literal(examples["names"][name]) if examples["names"]&.key?(name)
    # only the value itself: "Defaults to None, the BIC ..." gives None
    default = description[/Defaults to ([^.]+(?:\.\d+)?)\.?\s*\z/, 1].to_s.strip.delete("`")
    default.include?("$$") || default.match?(/\A(?:None,|[\w."'-]+, [a-z])/) ? default[/\A[^,]+/].to_s.strip : default
  end

  def inline_markdown(text)
    Kramdown::Document.new(text).to_html.strip.sub(%r{\A<p>(.*)</p>\z}m, '\1')
  end

  # The parameters as their own section: name, the types it accepts, what it
  # does and a value to pass
  def parameters_table(site, fn_name, rows)
    body = rows.map do |name, type, description|
      example = parameter_example(site, fn_name, name, description)
      "<tr><td><code>#{name}</code></td><td><code>#{CGI.escapeHTML(type)}</code></td>" \
        "<td>#{inline_markdown(description)}</td><td>#{example.empty? ? '' : "<code>#{CGI.escapeHTML(example)}</code>"}</td></tr>"
    end
    <<~HTML
      <div class="docs-params"><div class="docs-params__table"><table>
      <thead><tr><th>Parameter</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
      <tbody>
      #{body.join("\n")}
      </tbody>
      </table></div></div>
    HTML
  end

  # The parameters as a list, for the panel over the chart: a table is too wide for it on a phone
  def parameters_list(site, fn_name, rows)
    items = rows.map do |name, type, description|
      example = parameter_example(site, fn_name, name, description)
      more = example.empty? ? "" : " For example <code>#{CGI.escapeHTML(example)}</code>."
      "<li><code>#{name}</code> <span>#{CGI.escapeHTML(type)}</span> <span class=\"docs-ill-params__text\">#{inline_markdown(description)}#{more}</span></li>"
    end
    %(<ul class="docs-ill-params">\n#{items.join("\n")}\n</ul>\n)
  end

  # The example's full result as a scrollable table with a fixed header.
  def full_output(site, key, fn_name)
    path = File.join(site.source, "_financetoolkit_docs_outputs", key, "#{fn_name}.json")
    return nil unless File.exist?(path)
    data = JSON.parse(File.read(path))
    # at most 250 rows on the page: a wide result of 2,000 rows made a 6 MB page
    rows = data["rows"].first(250)
    data["total"] ||= data["rows"].size
    # each column with one number of decimals (at most four), as a table of results reads
    decimals = (1...(data["columns"].size + 1)).map do |i|
      rows.map { |r| r[i].is_a?(Float) ? (r[i].to_s[/\.(\d+)\z/, 1] || "").sub(/\A0\z/, "").size : 0 }.max.to_i.clamp(0, 4)
    end
    cell = lambda do |v, d|
      return "" if v.nil?
      return CGI.escapeHTML(v.to_s) unless v.is_a?(Numeric)
      whole, frac = format("%.#{d}f", v).split(".")
      whole = whole.reverse.scan(/\d{1,3}/).join(",").reverse.then { |w| v.negative? ? "-#{w}" : w }
      frac ? "#{whole}.#{frac}" : whole
    end
    head = "<th>#{CGI.escapeHTML(data['index'].to_s)}</th>" + data["columns"].map { |c| "<th>#{CGI.escapeHTML(c)}</th>" }.join
    body = rows.map { |r| "<tr><th scope=\"row\">#{CGI.escapeHTML(r[0].to_s)}</th>" + r[1..].each_with_index.map { |v, i| "<td>#{cell.(v, decimals[i])}</td>" }.join + "</tr>" }
    total = data["total"] || rows.size
    count = total > rows.size ? "The first #{commas(rows.size)} of #{commas(total)} rows" : "#{commas(total)} rows"
    %(<div class="docs-output"><table><thead><tr>#{head}</tr></thead><tbody>\n#{body.join("\n")}\n</tbody></table></div>\n<p class="docs-output__count">#{count}</p>)
  end

  def commas(n)
    n.to_s.reverse.scan(/\d{1,3}/).join(",").reverse
  end

  # "Example · AAPL, MSFT · 2021 to 2025": the tickers or countries and the
  # years of the docstring example, read from its code
  def example_label(code)
    names = code[/(?:(?:tickers|countries)\s*=\s*|\b[A-Z]\w*\(\s*)\[([^\]]*)\]/m, 1].to_s.scan(/["']([^"']+)["']/).flatten
    names = names.first(4) + ["#{names.size - 4} more"] if names.size > 5
    years = %w[start_date end_date].map { |k| code[/#{k}\s*=\s*["'](\d{4})/, 1] }
    period = if years.all? then years.uniq.join(" to ")
             elsif years[0] then "since #{years[0]}"
             end
    ["Example", names.join(", "), period].reject { |x| x.nil? || x.empty? }.map { |x| CGI.escapeHTML(x) }.join(" · ")
  end

  # The headings of a method's text. The docstrings share one order: what the metric is, "The
  # formula for the X ...:" with the formulas, "Where ..." for the letters, then how to read
  # it. The formula and the reading each get a heading with the metric's name, which is what
  # people search for ("dimson beta formula", "current ratio interpretation"). The text itself
  # stays as it is; a "Where ..." paragraph that goes on to the reading ("... A lower DSO means
  # ...") is split there. No reading in the text, no heading.
  READS = /\b(?:means(?! run)|signals (?:a|an|that|the)|suggests?|indicates?|points? to|shows?|tells?|rejects?|rejected|(?:is|are) (?:often |usually |best |also )?read|read (?:it|as|against|next|together|with|like)|warns?|best (?:compared|used)|compares?|comparable|suits?|typical(?:ly)?|usually|useful|overbought|oversold|bullish|bearish|marks? a|follows the price|depends on|depends heavily|an? (?:very )?(?:higher|lower|high|low|large|small|positive|negative) (?:value|ratio|score|reading|figure|share|number|result|level|[A-Z]{2,})|(?:above|below) (?:zero|0|1|one))\b/i

  # A paragraph on who publishes the data, since when and on which base. It matters less to a
  # reader than what the metric is and how to read it, so it moves under the example.
  DATA = /\b(?:Eurostat|OECD|GMDB|Global Macro Database|ONS|IBGE|BLS|BEA|FRED|ILO|EMMI|IMF|FHFA|EIOPA|Cboe|FinancialModelingPrep|Bank for International Settlements|BIS|Bureau of|Office for National|Statistics|Census|Department of|publishe[sd]|republishes|publisher|compile[sd]|dataset|database|(?:yearly|monthly|quarterly|daily) from|base year|20(?:10|15) = 100|spliced?|splices|seasonally adjusted|survey|decimal fraction|national currency)\b/

  def data_paragraph?(block)
    found = block.scan(DATA).size
    found >= 2 && found * 40 >= block.split.size && found > block.scan(READS).size
  end

  # The text of a page in two parts: what the metric is, its formula and how to read it (with
  # headings), and the paragraphs on where the data comes from. Pages the rules get wrong are
  # corrected in _data/docs_sections.yml, by the opening words of a paragraph.
  def with_headings(text, name, page_key, sections)
    sections ||= {}
    reading = sections.dig("readings", page_key)
    moved, kept = %w[data keep].map { |k| Array(sections.dig(k, page_key)) }
    blocks = text.split(/\n\s*\n/).map(&:strip)
    (moved + kept + [reading]).select { |o| o.is_a?(String) }.each do |opening|
      warn "docs_sections.yml: no paragraph of #{page_key} opens with \"#{opening}\"" if blocks.none? { |b| b.include?(opening) }
    end
    short = name.sub(/\s*\([^()]*\)\s*\z/, "")
    prose = ->(b) { !b.match?(/\A\s*(?:\*\*|\{:|- |\||#|\$\$|<|\[|Related m|A related m|Close relatives|The \[[^\]]*\]\([^)]*\) page explains)/) }
    data, blocks = blocks.each_with_index.partition do |b, i|
      next true if moved.any? { |o| b.start_with?(o) }
      next false if kept.any? { |o| b.start_with?(o) } || (reading && b.start_with?(reading))
      i.positive? && prose.(b) && prose.(blocks[i - 1]) && !blocks[i - 1].rstrip.end_with?(":") &&
        !b.rstrip.end_with?(":") && !b.match?(/\AWhere\b/) && data_paragraph?(b)
    end.map { |part| part.map(&:first) }
    display = blocks.each_index.select { |i| blocks[i].lstrip.start_with?("$$") }
    first, last = display.first, display.last || 0
    tail = blocks[(last + 1)..].to_a.flat_map do |b|
      next [b] unless first && b.match?(/\AWhere\b/)
      sentences = b.split(/(?<=[.!?])\s+(?=[A-Z])/)
      cut = (1...sentences.size).find { |i| sentences[i].match?(READS) }
      cut ? [sentences[0...cut].join(" "), sentences[cut..].join(" ")] : [b]
    end
    head = blocks[0..last]
    interpretation = "## #{short} Interpretation\n{: #interpretation}"
    start = tail.index { |b| reading ? b.start_with?(reading) : prose.(b) && !b.match?(/\AWhere\b/) && b.match?(READS) } unless reading == false
    start = nil unless reading || first || prose.(blocks.first.to_s)
    tail.insert(start, interpretation) if start
    if first
      # the sentence that introduces the formula goes under the heading, with a page's opening kept above it
      lead = first.positive? && blocks[first - 1].rstrip.end_with?(":") ? first - 1 : first
      head.insert(lead, "## #{short} Formula\n{: #formula}") if lead.positive?
    end
    # some texts say how to read the metric before the formula
    if reading && !start && (early = head.index { |b| b.start_with?(reading) })
      head.insert(early, interpretation)
    end
    [(head + tail).join("\n\n"), data.join("\n\n")]
  end

  # Does the text say how to read the metric? Under its heading, or between the formulas of a
  # page with more than one, where a heading would split the formulas.
  def reads?(text, page_key, sections)
    return true if text.include?("{: #interpretation}")
    return false if sections&.dig("readings", page_key) == false
    blocks = text.split(/\n\s*\n/).map(&:strip)
    first = blocks.index { |b| b.start_with?("$$") }
    !!first && blocks[(first + 1)..].any? { |b| !b.match?(/\A(?:Where\b|\$\$|\*\*|\{:|<|#|\[)/) && !b.end_with?(":") && b.match?(READS) }
  end

  # Altman's Z'' and Z' are primes, which the theme would curl as quotation marks; the
  # parameters are HTML by now, with theirs already curled
  def primes(text)
    text.gsub(/\bZ(?:''|’‘|’’)/, "Z″").gsub(/\bZ['’](?=-)/, "Z′")
  end

  def data_section(name, data)
    return "" if data.empty?
    short = name.sub(/\s*\([^()]*\)\s*\z/, "")
    heading = short.match?(NOT_A_THING) || short.match?(/\bData\z/) ? "About the Data" : "#{short} Data"
    "## #{heading}\n{: #data}\n\n<!--terms-->\n\n#{data}\n\n<!--/terms-->\n\n"
  end

  # Names that are an instruction or a file, which "in Python" doesn't fit
  NOT_A_THING = /\A(?:Search|Read|Load|Clear|Cache|From|Normalization)\b/

  def example_heading(name)
    short = name.sub(/\s*\([^()]*\)\s*\z/, "")
    "## #{short.match?(NOT_A_THING) ? 'Example' : "#{short} in Python"}\n{: #example}\n\n"
  end

  # The install line over an example; an example that takes an API key says where it comes from
  def install_line(code, module_key = nil)
    package = module_key == "econometrics" ? '"financetoolkit[econometrics]"' : "financetoolkit"
    key = code.include?("api_key=") ? ", get a [Financial Modeling Prep API key](/fmp) (the free plan covers 87 tickers)" : ""
    "Install with `pip install #{package} -U`#{key}, then:\n{: .docs-example__install}\n\n"
  end

  # Functions the MCP server has no counterpart for
  NO_MCP = %w[clear_cache get_cache_contents get_normalization_files].freeze

  def on_mcp?(site, key, fn_name, mcp_key = fn_name)
    return true if site.data.dig("financetoolkit_mcp", key, mcp_key)
    key != "portfolio" && !NO_MCP.include?(fn_name)
  end

  # What to do after the example, one box under its result: most readers arrive from a search
  # on this very page, so it says what the Finance Toolkit is and how to use the metric on their
  # own companies. The links are tracked as "Docs Next Step" (assets/js/plausible-events.js).
  NEXT_TITLES = {
    "economics" => "Use It for Other Countries", "econometrics" => "Run It on Your Own Data",
    "portfolio" => "Use It on Your Own Portfolio", "portfolio-optimization" => "Use It on Your Own Portfolio",
    "fixedincome" => "Use It for Other Bonds and Rates", "options" => "Use It for Other Stocks and Options",
    "etf" => "Use It for Other ETFs", "technicals" => "Calculate It for Other Tickers",
    "risk" => "Calculate It for Other Tickers", "performance" => "Calculate It for Other Tickers",
    "discovery" => "Look It Up Yourself", "toolkit" => "Get It for Other Companies"
  }.freeze

  def next_step(name, key, mcp)
    short = name.sub(/\s*\([^()]*\)\s*\z/, "")
    url = CLASSES[key][:url]
    ways = mcp ? "Use it in ChatGPT or Claude with nothing to install, or run it in Python." : "Install it with pip and run the example above on your own data."
    out = +%(<div class="docs-next">\n<p class="docs-next__title">#{NEXT_TITLES[key] || 'Calculate It for Other Companies'}</p>\n)
    out << %(<p class="docs-next__text">The <a href="/projects/financetoolkit">Finance Toolkit</a>, my free and open-source Python library with 1400+ metrics, includes <b>#{CGI.escapeHTML(short)}</b>. #{ways}</p>\n)
    out << %(<div class="docs-next__links">)
    out << %(<a class="docs-next__button docs-next__button--main" href="/projects/financetoolkit/mcp"><i class="fas fa-comments" aria-hidden="true"></i> Use It in ChatGPT or Claude</a>) if mcp
    out << %(<a class="docs-next__button#{' docs-next__button--main' unless mcp}" href="#{url}#getting-started"><i class="fab fa-python" aria-hidden="true"></i> Get Started in Python</a>)
    out << %(<a class="docs-next__more" href="/projects/mcp-chat?server=ft">See example conversations</a>) if mcp
    out << "</div>\n</div>\n\n"
  end

  # The example card: a tab bar (Python, then the same question for ChatGPT or Claude)
  # with what the example runs on at its right, and one panel per tab, the first
  # one open (assets/js/docs-tabs.js). The label is for search and the Markdown copy;
  # the bar shows its text.
  def example_card(label, panels)
    meta = label.sub(/\AExample(?: · )?/, "")
    out = +%(<div class="docs-example docs-tabs" markdown="1">\n<p class="docs-example__label">#{label}</p>\n)
    out << %(<div class="docs-tabs__bar docs-example__bar" role="tablist">)
    panels.each_with_index do |(tab, icon, _), i|
      out << %(<button type="button" role="tab" class="docs-tabs__tab#{' is-active' if i.zero?}" aria-selected="#{i.zero?}"><i class="#{icon}" aria-hidden="true"></i>#{tab}</button>)
    end
    out << %(<span class="docs-example__meta">#{meta}</span>) unless meta.empty?
    out << "</div>\n"
    panels.each_with_index do |(_, _, body), i|
      out << %(<div class="docs-tabs__panel" role="tabpanel" markdown="1"#{' hidden' unless i.zero?}>\n\n#{body.strip}\n\n</div>\n)
    end
    out << "</div>\n\n"
  end

  # Tabs (Chart and Table, Python and the MCP question): the first panel shows,
  # the buttons switch (assets/js/docs-tabs.js). Panels hold Markdown.
  def tabs(id, panels)
    out = +%(<div class="docs-tabs" id="#{id}-tabs">\n<div class="docs-tabs__bar" role="tablist">)
    panels.each_with_index do |(label, _), i|
      out << %(<button type="button" role="tab" class="docs-tabs__tab#{' is-active' if i.zero?}" aria-selected="#{i.zero?}">#{CGI.escapeHTML(label)}</button>)
    end
    out << "</div>\n"
    panels.each_with_index do |(_, body), i|
      out << %(<div class="docs-tabs__panel" role="tabpanel" markdown="1"#{' hidden' unless i.zero?}>\n\n#{body.strip}\n\n</div>\n)
    end
    out << "</div>\n\n"
  end

  # The same through the Finance Toolkit MCP: a question an analyst might ask,
  # from _data/financetoolkit_mcp/<module>.yml (with the tool call that
  # answers it).
  # The server's own address: an assistant quoting a page can repeat it as the setup
  # step, and in a browser it opens a page with every way to install it
  MCP_URL = "https://financetoolkit.jeroenbouma.com/mcp"
  MCP_LINK = "[#{MCP_URL}](#{MCP_URL})"

  # A page without a question of its own still says how to use it through the server
  def mcp_pointer(name)
    "To use #{name.start_with?('The ') ? name.sub('The ', 'the ') : "the #{name}"} in ChatGPT or Claude, add the Finance Toolkit MCP server at #{MCP_LINK} and ask for it in plain English.\n{: .docs-boilerplate}\n\n"
  end

  def mcp_question(site, key, fn_name)
    spec = site.data.dig("financetoolkit_mcp", key, fn_name)
    return "" unless spec
    out = +"To ask this in ChatGPT or Claude, add the Finance Toolkit MCP server at #{MCP_LINK}, then ask:\n{: .docs-boilerplate}\n\n"
    out << %(<div class="ca-q docs-mcp-question" id="mcp-question"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>#{CGI.escapeHTML(spec['question'].to_s.strip)}</p></div>\n\n)
  end

  # The econometrics functions run on any data, not only prices: Econometrics(data=...)
  # takes a DataFrame, Series or dict of them, each column becoming an asset, with
  # `changes` setting how its changes are calculated.
  def own_data(fn_name, parameters)
    required = parameters.reject { |_, _, description| description.include?("Defaults to") }
    out = +"## Using Your Own Data\n\n"
    out << "`#{fn_name}` runs on any data, not only prices: ratios, economic indicators, yield curves or your own dataset. "
    out << "Pass a DataFrame, a Series or a dictionary of them to `Econometrics` as `data`, with the dates in the rows or the columns, "
    out << "and set `changes` to how its changes are calculated: `\"percentage\"`, `\"log\"`, `\"difference\"` for rates and ratios, or `None` when the data are changes already. "
    out << "For example, for the monthly unemployment rates of the United States and Germany"
    out << (required.empty? ? ":\n\n" : ", where each country is a column:\n\n")
    out << <<~PYTHON
      ```python
      from financetoolkit import Economics, Econometrics

      economics = Economics(start_date="2000-01-01")

      unemployment = economics.get_unemployment_rate(
          countries=["United States", "Germany"], period="monthly"
      )
    PYTHON
    out << "\neconometrics = Econometrics(data=unemployment, changes=\"difference\")\n"
    out << "\neconometrics.#{fn_name}()\n" if required.empty?
    out << "```\n\n"
    unless required.empty?
      names = required.map { |name, _, _| "`#{name}`" }
      # the panel estimators take either regressor tickers or a column of each ticker's own data
      either = required.map(&:first).sort == %w[independent_column independent_tickers]
      out << "Then call `econometrics.#{fn_name}` with #{names[0..-2].join(', ')}#{either ? ' or ' : ' and ' if names.size > 1}#{names.last}"
      out << (required.any? { |name, _, _| name.include?("ticker") } ? ", using the column names of the data as tickers.\n\n" : ".\n\n")
    end
    out
  end

  DEFINITION_SOURCES = {
    "oecd.org" => "OECD", "stlouisfed.org" => "FRED", "ec.europa.eu" => "European Commission",
    "bis.org" => "BIS", "newyorkfed.org" => "Federal Reserve Bank of New York",
    "federalreserve.gov" => "Federal Reserve", "eiopa.europa.eu" => "EIOPA",
    "bankofengland.co.uk" => "Bank of England", "esma.europa.eu" => "ESMA", "ecb.europa.eu" => "ECB",
  }.freeze

  # "**See definition:** [https://en.wikipedia.org/wiki/Sharpe_ratio](...)" reads
  # "Sharpe ratio (Wikipedia)"; other sources show the publisher's name
  def readable_definition_link(desc)
    desc.gsub(/(\*\*See definition:\*\* )\[(https?:\/\/[^\]\s]+)\]\(\2\)/) do
      lead, url = Regexp.last_match(1), Regexp.last_match(2)
      host = URI(url).host.to_s.sub(/\Awww\./, "") rescue ""
      label = if host.end_with?("wikipedia.org") && url.include?("/wiki/")
                "#{CGI.unescape(url.split('/wiki/').last).tr('_', ' ').sub(/#.*\z/, '')} (Wikipedia)"
              else
                DEFINITION_SOURCES.find { |domain, _| host.end_with?(domain) }&.last || host
              end
      "#{lead}[#{label}](#{url})"
    end
  rescue StandardError
    desc
  end

  # The page opens with what the metric is: a short "Calculate the X." line in
  # front of a definition paragraph is left out (it stays in the docstring,
  # where IDE tooltips and the MCP server's metric search read it).
  # Modules whose docstrings open the description with the concept in prose after the
  # summary line (the rule agreed with the Finance Toolkit); a module joins once its
  # docstrings follow it.
  PROSE_MODULES = %w[toolkit discovery etf ratios economics models risk performance technicals econometrics options portfolio-optimization portfolio fixedincome].freeze

  # The docstring's first line is the summary for help() and code editors ("Calculate the
  # Sharpe ratio: ..."). In a module whose text follows the rule, the page's title and
  # search description already say it and the next paragraph defines the concept, so the
  # page starts there. A summary with nothing readable after it (only a formula, a list or
  # a note) stays. Other modules keep the older rule: only a short one-line summary goes.
  def skip_code_opener(desc, key = nil, method_page = false)
    blocks = desc.split(/\n\s*\n/)
    first, second = blocks[0].to_s, blocks[1].to_s
    # the modules written in prose open their explanation in the second paragraph; line 1
    # is the docstring's summary for help() and the IDE, whatever verb it starts with
    # ("Date-stamp ...", "Recognise ...", or a one-line definition the next paragraph repeats).
    # A method's page opens with the method's own sentence, which stays.
    prose = PROSE_MODULES.include?(key) && !method_page
    return desc unless first.match?(CODE_VERB) || prose
    return desc if second.lstrip.start_with?("$$", "- ", "|", "**") || plain(second).length < 60
    unless prose
      single = plain(first).split(/(?<=[.!?])\s+(?=[A-Z(])/).size == 1
      # one sentence of any length: the definition that follows says it again, in full
      return desc unless single && !second.match?(CODE_VERB)
    end
    blocks.drop(1).join("\n\n")
  end

  def content_for(site, name, key, fn_name, parts, related, mcp_key = fn_name, chart_id = fn_name)
    cls = CLASSES[key]
    out = +""
    description = readable_definition_link(skip_code_opener(parts[:description], key, mcp_key.end_with?("--variant")))
    # "Also known as" is a list of names for search, set small and grey under the text
    # a name that only repeats the page's title ("KPSS test" on the KPSS Test page) goes
    norm = ->(t) { t.downcase.sub(/\s*\([^)]*\)\z/, "").gsub(/[-\s]+/, " ").sub(/ (indicator|ratio|oscillator|index|test)\z/, "").strip }
    titles = [norm.(name)]
    description = description.gsub(/^\*\*Also known as:\*\*[ \t]*(.+)$/) do
      names = Regexp.last_match(1).sub(/\.\z/, "").split(/,\s*(?![^()]*\))/)
      kept = names.reject { |n| titles.include?(norm.(n)) }.uniq { |n| norm.(n) }
      kept.empty? ? "" : "**Also known as:** #{kept.join(', ')}.\n{: .docs-aka}"
    end
    parameters = parameters_for(parts[:arguments])
    notes = parts.key?(:notes) ? parts[:notes].to_s : notes_for(parts[:arguments].to_s)
    mcp = mcp_question(site, key, mcp_key)
    has_example = !(parts[:example].empty? && parameters.empty? && mcp.empty?)
    # the text where terms link to their own pages (link_terms, once every page exists)
    page_key = "#{cls[:url].delete_prefix(DOCS_ROOT).delete_prefix('/')}/#{slugify(name)}".delete_prefix("/")
    text, data = with_headings(description, name, page_key, site.data["docs_sections"])
    if (ill = illustration(site, page_key))
      charted = chart_data?(File.join(site.source, "/assets/data/financetoolkit-docs-charts/#{key}/#{chart_id}.json"), chart_id)
      page = { :key => key, :fn => fn_name, :chart => chart_id, :mcp => mcp_key, :parameters => parameters, :notes => notes }
      return illustrated_content(site, name, page_key, ill, text, data, parts, related, page) if charted
      # without a chart the example keeps its card, under the explanation
      opening, noted, pages = illustrated_opening(name, page_key, ill, text, data)
      out << opening
      notes = [notes, noted].reject(&:empty?).join("\n\n")
      data = ""
    else
      out << "<!--terms-->\n\n" << text << "\n\n<!--/terms-->\n\n"
    end
    # Python, or the same question through the Finance Toolkit MCP: the
    # question asks for exactly what the example's first table shows, so it
    # sits between the code and "Which returns:"
    if has_example
      code, returns, rest = parts[:example].partition(/^Which returns:/)
      result = returns.empty? ? "" : rest.strip
      # the docstring shows the end of a long result; the page shows all of it
      # (_scripts/financetoolkit_docs_charts.py runs the example in full)
      # a method's own page has its chart and table under its anchor (get_value_at_risk--gaussian)
      charted = mcp_key == fn_name || chart_id != fn_name
      full = full_output(site, key, chart_id) if charted
      if full
        code = code.sub(/(?:\.(?:tail|head)\(\d*\)|\.iloc\[(?:\[[^\]]*\]|[^\],\[]*)\])(\s*```\s*)\z/, '\1')
        result = full
      end
      # the example sits in a card under the description: the code in one tab, the
      # same question for ChatGPT or Claude in the other, then what it returns
      python = +""
      unless code.strip.empty?
        python << install_line(code, key)
        python << code.rstrip << "\n\n"
        # the parameters matter to whoever runs the code, so they fold away under
        # it, behind a Parameters button in the code's header (assets/js/copyCode.js)
        unless parameters.empty?
          python << parameters_table(site, fn_name, parameters)
                      .sub('<div class="docs-params">', %(<div class="docs-params docs-params--panel" id="parameters" aria-label="Parameters of #{fn_name}" hidden>)) << "\n"
        end
        # the docstring's Notes fold away the same way, behind a Notes button
        unless notes.empty?
          python << %(<div class="docs-notes docs-notes--panel" id="notes" aria-label="Notes on #{fn_name}" hidden markdown="1">\n\n#{notes}\n\n</div>\n\n)
        end
      end
      panels = []
      panels << ["Python", "fab fa-python", python] unless python.empty?
      with_mcp = on_mcp?(site, key, fn_name, mcp_key)
      panels << ["Ask ChatGPT or Claude", "fas fa-comments", mcp.empty? ? mcp_pointer(name) : mcp] if with_mcp
      out << example_heading(name) << example_card(example_label(code), panels)
      unless result.empty?
        out << "Which returns:\n{: .docs-example__returns}\n\n"
        # the chart (_data/financetoolkit_docs_charts/<module>.yml) with a Table button in its
        # top right that lays the full table over it; ft-charts.js adds a Data (CSV) button
        own = "/assets/data/financetoolkit-docs-charts/#{key}/#{chart_id}.json"
        if charted && File.exist?(File.join(site.source, own))
          out << %(<div class="ft-chart-box docs-result">\n<div class="ft-chart-actions" role="group" aria-label="This result">)
          out << %(<button type="button" class="ft-chart-action" data-panel="table" aria-expanded="false" title="Every row of the result as a table"><i class="fas fa-table" aria-hidden="true"></i><span>Table</span></button></div>\n)
          out << %(<div class="ft-chart" data-chart="#{chart_id}" data-src="#{own}?v=#{site.time.to_i}" role="figure" aria-label="#{CGI.escapeHTML(name)}"><div class="ft-chart__loading" aria-hidden="true"></div></div>\n)
          out << %(<div class="ft-chart-panel docs-result__table" data-panel="table" hidden markdown="1">\n\n#{result}\n\n</div>\n</div>\n\n)
        else
          out << result << "\n\n"
        end
      end
      out << next_step(name, key, with_mcp)
      out << own_data(fn_name, parameters) if key == "econometrics"
    end
    if !parameters.empty? && !out.include?('id="parameters"')
      out << "## Parameters\n{: #parameters}\n\n"
      out << "`#{fn_name}` accepts the following parameters.\n{: .docs-boilerplate}\n\n"
      out << parameters_table(site, fn_name, parameters) << "\n"
    end
    if !notes.empty? && !out.include?('id="notes"')
      out << "## Notes\n{: #notes}\n\n" << notes << "\n\n"
    end
    out << data_section(name, data)
    out << references_section(parts[:references])
    out << related_section(key, related, pages.to_s)
    version = site.time.to_i
    out << %(<script src="/assets/js/docs-tabs.js?v=#{version}" defer></script>\n) if out.include?("docs-tabs")
    out << %(<script src="/assets/js/ft-charts.js?v=#{version}" defer></script>\n) if out.include?('class="ft-chart"')
    out
  end

  # A page with an illustration (_data/docs_illustrations/<module>.yml) reads as one explanation without
  # section headings: what the metric is, a small example drawn out, the formula with the same
  # numbers, how to read it, and a chart of real companies whose buttons hold the Python code and
  # the MCP question, as in the articles. The text is the docstring's; what it says beyond the
  # first paragraph of each part (definitions of the inputs, limits, literature) follows in full
  # under the chart.
  # Remarks on the units, the source or the settings of the function: for the Notes, not the explanation
  REMARK = /\A(?!Where|\$\$|[-*|] )(?!.*:\z)(?:.*(?:is a decimal|are decimal|decimal fraction|subscription|Yahoo Finance|Financial Modeling Prep|\bFMP\b|Finance Toolkit|\bthe Toolkit|FRED republishes)|(?:The data|The series|The figures|The history) (?:comes?|starts?|is published|are published|is updated|begins?))/m
  PROSE_WORDS = 260
  # what a letter of the formula is in the function ("Here n is the `window`")
  LETTERS = /\A(?!\$\$|[-*|] ).*`[a-z_]+`/m
  LISTS_PAGES = /\A(?:Related m|A related m|Close relatives|- \[|The \[[^\]]*\]\([^)]*\) page explains)/

  # A chart file whose series are all empty (the source lacks the item) is no chart
  def chart_data?(file, chart_id)
    return false unless File.exist?(file)
    spec = JSON.parse(File.read(file))["charts"][chart_id]
    return false unless spec
    series = [spec, *spec["tabs"]].flat_map { |s| s["series"] || [] }
    series.empty? || series.any? { |s| s["data"].to_a.any? }
  end

  # The entry of a page: _data/docs_illustrations/<module>.yml, by the last part of its address
  def illustration(site, page_key)
    mod, _, slug = page_key.rpartition("/")
    site.data.dig("docs_illustrations", mod.empty? ? "general" : mod, slug)
  end

  # [the explanation up to the chart, remarks for its Notes button, lines that list related pages].
  # The docstring's paragraphs each go to one place: the formulas the shown one doesn't repeat, with
  # the text on their letters, into the fold under it; remarks on the data into Notes; the rest
  # follows the interpretation. An entry can say otherwise with the start of a paragraph under
  # drop (it repeats the text above), fold or notes, give it other words under
  # reword, or leave out one sentence under cut.
  def illustrated_opening(name, page_key, ill, text, data, concept: false)
    blocks = text.split(/\n\s*\n/).map(&:strip).reject(&:empty?)
    aka, blocks = blocks.partition { |b| b.start_with?("**Also known as:**") }
    pages, blocks = blocks.partition { |b| b.match?(LISTS_PAGES) }
    # a sentence that introduced a formula from above, worded for its place under it
    ill["reword"].to_h.each do |start, words|
      hits = blocks.count { |b| b.start_with?(start) }
      raise "docs_illustrations: #{page_key} has #{hits} paragraphs that start with \"#{start}\"" unless hits == 1
      blocks = blocks.map { |b| b.start_with?(start) ? words.strip : b }
    end
    # a sentence that says again what stands above it
    Array(ill["cut"]).each do |sentence|
      hits = blocks.count { |b| b.include?(sentence) }
      raise "docs_illustrations: #{page_key} has #{hits} paragraphs with the sentence \"#{sentence}\"" unless hits == 1
      blocks = blocks.map { |b| b.include?(sentence) ? b.sub(sentence) { "" }.gsub(/ {2,}/, " ").strip : b }.reject(&:empty?)
    end
    moved = placed(page_key, ill, blocks + data.split(/\n\s*\n/).map(&:strip).reject(&:empty?))
    blocks = blocks.reject { |b| moved[b] == "drop" }
    cut = blocks.index { |b| b.end_with?("{: #interpretation}") } || blocks.size
    # "Here n is the `window`" belongs to the formula, not to the reading of the figure around it
    reading = blocks[(cut + 1)..].to_a.flat_map do |b|
      letters = b.start_with?("$$", "-", "|", "Here") ? [] : b.scan(/(?<=\.)\s+(Here [^.]*`[a-z_]+`[^.]*\.)/m).flatten
      letters.empty? ? [b] : [letters.reduce(b) { |text, l| text.sub(l) { "" } }.gsub(/ {2,}/, " ").strip, *letters]
    end
    top = blocks[0...cut].reject { |b| b.end_with?("{: #formula}") }
    opening = top.shift
    # a paragraph full of symbols explains the folded formulas, the reading starts after it
    symbols = []
    symbols << reading.shift while !concept && reading.size > 1 && !moved[reading.first] && blocks.count { |b| b.start_with?("$$") } > 1 && !reading.first.start_with?("$$") && reading.first.scan(/\$\$.+?\$\$/m).size > 5
    # what the Toolkit has on a concept comes last; the next part of the explanation is read first
    if reading.first.to_s.match?(/\A(?:The|In the) Finance Toolkit/) && (i = top.index { |b| !b.start_with?("$$", "Where") && !b.end_with?(":") })
      reading.unshift(top.delete_at(i))
    end
    # a definition that leads to a list keeps the list with it; one that leads to a formula ends there
    if opening.end_with?(":")
      opening = top.first.to_s.start_with?("$$") ? opening.sub(/:\z/, ".") : [opening, top.shift].compact.join("\n\n")
    end
    maths = top.each_index.select { |i| top[i].start_with?("$$") }
    chosen = (maths.empty? || ill["own"] ? [] : Array(ill["formula"] || -1)).map { |i| maths[i] or raise "docs_illustrations: #{page_key} has no formula #{i}" }
    # an entry can bring the formula of the idea itself when the docstring only has the steps around it
    formulas = ill["own"] ? ["$$\n#{ill['own'].strip}\n$$"] : chosen.map { |i| top[i] }
    steps = chosen.empty? ? [] : formula_steps(maths.select { |i| i < chosen.max }.map { |i| top[i] } - formulas, formulas)
    rest = top + symbols + reading
    others = (rest.select { |b| b.start_with?("$$") } - formulas).uniq
    remarks = (concept ? [] : rest).reject { |b| b.equal?(reading.first) || moved[b] || others.include?(b) }.select { |b| b.match?(REMARK) }
    rest -= remarks
    # text between two extra formulas leads from one to the next, so it folds with them
    between = [top, reading].flat_map do |part|
      at = part.each_index.select { |i| others.include?(part[i]) }
      at.empty? ? [] : part[at.first..at.last]
    end
    # a closing paragraph that sets the metric beside others goes with the links to them
    if page_key.start_with?("ratios/") && rest.size > 1 && !rest.last.start_with?("$$", "Where") && !moved[rest.last] && !rest.last.equal?(reading.first) && names_others?(rest.last)
      pages = [rest.last, *pages]
      rest = rest[0..-2]
    end
    folded = []
    where = []
    prose = []
    rest.each_with_index do |block, i|
      following = rest[i + 1].to_s
      if formulas.include?(block) || moved[block] == "notes"
        next
      elsif others.include?(block)
        folded << block unless folded.include?(block)
      elsif block.start_with?("Where") || block.match?(LETTERS) || symbols.include?(block) || moved[block] == "fold" || between.include?(block) ||
            (others.any? && top.include?(block) && !block.start_with?("- ") && !block.end_with?(":") && block.scan(/\$\$.+?\$\$/).size > 2)
        (others.empty? ? where : folded) << block
      elsif block.end_with?(":") && following.start_with?("$$")
        # "The formula for X is as follows:" has done its work; one that explains the formula stays
        next if formulas.include?(following) && block.match?(/ (?:is|are) as follows:\z/)
        (others.empty? ? where : folded) << (formulas.include?(following) ? block.sub(/:\z/, ".") : block)
      else
        prose << block
      end
    end
    # a long page keeps what fits before the chart, the interpretation always; the finer points move
    # to its Notes
    groups = prose.slice_when { |before, _| !before.end_with?(":") }.to_a
    first = groups.find { |g| g.any? { |b| reading.include?(b) } } || groups.first
    length = first.to_a.sum { |b| b.split.size }
    full = concept
    kept, finer = groups.partition do |g|
      next true if g.equal?(first) || concept
      length += g.sum { |b| b.split.size }
      full ||= length > PROSE_WORDS
      !full
    end
    prose = kept.flatten(1)
    remarks = finer.flatten(1) + remarks
    # how the balances of a trailing window or a quarter are taken is a setting as well
    where = where.map do |block|
      block.gsub(/\s+((?:With a trailing|On quarterly data)[^$]*?\.)(?=\s+[A-Z]|\z)/m) { remarks.unshift(Regexp.last_match(1)) && "" }
    end
    noted = remarks + blocks.select { |b| moved[b] == "notes" }

    out = +""
    out << aka.first.sub("**Also known as:** ", "Also known as ").sub(/\.\n\{: \.docs-aka\}/, "\n{: .docs-aka .docs-aka--top}") << "\n\n" if aka.any?
    out << "<!--terms-->\n\n#{opening}\n\n<!--/terms-->\n\n"
    out << "#{ill['lead']}\n\n" << DocsIllustrations.figure(ill, page_key) << "\n\n" if DocsIllustrations.kind(ill)
    out << illustrated_formula(formulas, ill) << "\n\n" if formulas.any?
    out << "<!--terms-->\n\n#{where.join("\n\n")}\n\n<!--/terms-->\n\n" if where.any?
    out << folded_steps(folded, steps, others)
    if prose.any?
      # the first paragraph of the reading that stands on the page, as one on the letters is folded
      read = prose.index { |b| reading.include?(b) }
      prose[read] = "#{prose[read]}\n{: #interpretation}" if read
      out << "<!--terms-->\n\n#{prose.join("\n\n")}\n\n<!--/terms-->\n\n"
    end
    data = data.split(/\n\s*\n/).map(&:strip).reject { |b| b.empty? || moved[b] == "drop" }
    [out, (noted + data).join("\n\n"), pages.join("\n\n")]
  end

  # Does a paragraph name three or more other metrics? Their names are the addresses of their pages
  def names_others?(block)
    @page_names ||= YAML_NAMES.call
    return false if block.split.size > 90
    words = " #{plain(block).downcase.gsub(/[^a-z0-9]+/, ' ')} "
    named = @page_names.select { |n| words.include?(" #{n} ") }
    named.size >= 3 || (named.size == 2 && named.any? { |n| words.start_with?(" the #{n} ") })
  end
  YAML_NAMES = lambda do
    Dir[File.join(__dir__, "..", "_data", "docs_illustrations", "*.yml")].flat_map { |f| File.readlines(f).filter_map { |l| l[/\A([a-z0-9][a-z0-9-]*):\s*$/, 1] } }
      .map { |n| n.tr("-", " ") }.select { |n| n.include?(" ") }.uniq
  end

  # { paragraph => "drop", "fold" or "notes" }; an entry that finds no paragraph stops the build,
  # as the docstring has then changed
  def placed(page_key, ill, blocks)
    %w[drop fold notes].each_with_object({}) do |place, found|
      Array(ill[place]).each do |start|
        hits = blocks.select { |b| b.start_with?(start) }
        raise "docs_illustrations: #{page_key} has #{hits.size} paragraphs that start with \"#{start}\"" unless hits.size == 1
        found[hits.first] = place
      end
    end
  end

  def illustrated_content(site, name, page_key, ill, text, data, parts, related, page)
    out, noted, pages = illustrated_opening(name, page_key, ill, text, data)
    raise "docs_illustrations: #{page_key} has a chart but no sentence that introduces it" if ill["chart"].to_s.empty?
    own = page[:key] == "econometrics" ? own_data(page[:fn], page[:parameters]).sub(/\A## .*\n(?:\{:.*\}\n)?/, "").strip : ""
    page = page.merge(:notes => [page[:notes], noted, own].reject(&:empty?).join("\n\n"))
    out << "#{ill['chart']}\n\n" << illustrated_chart(site, name, page_key, parts, page)
    out << references_section(parts[:references]).sub("{: #references}", "{: #references .docs-quiet}")
    out << related_section(page[:key], related, pages)
    out << %(<script src="/assets/js/ft-charts.js?v=#{site.time.to_i}" defer></script>\n)
  end

  # Links to related pages, then what the text says about them
  def related_section(key, related, pages = "")
    return "" if related.empty? && pages.empty?
    # link_terms finds this block by its shape, so the heading's style comes from the stylesheet
    out = +"## #{related_heading(key, related.empty? ? CLASSES[key][:name] : related.first[:group])}\n\n"
    after = pages.empty? ? "" : "<!--terms-->\n\n#{pages}\n\n<!--/terms-->\n\n"
    return out << after if related.empty?
    pills = related.map { |r| %(<a href="#{r[:url]}" class="ft-module-pill">#{CGI.escapeHTML(r[:title])}</a>) }
    out << %(<div class="ft-module-switcher docs-related">\n  #{pills.join("\n  ")}\n</div>\n\n) << after
  end

  # The formulas that the shown ones use, directly or through another step
  def formula_steps(others, shown)
    bare = ->(block) { block.gsub(/\A\$\$\s*|\s*\$\$\z/, "").strip }
    found = []
    queue = shown.dup
    while (now = queue.shift)
      others.each do |o|
        next if found.include?(o) || !DocsFormulaBlocks.uses?(bare.(now), bare.(o))
        found << o
        queue << o
      end
    end
    others & found
  end

  # The formulas behind or next to the shown one, closed until asked for (the markup of
  # docs_formula_blocks.rb): "Built up from N steps", or "N more formulas" when some are versions of it
  def folded_steps(blocks, steps, others)
    return "" if others.empty?
    n = others.size
    label = others.size == steps.size ? "Built up from #{n} #{n == 1 ? 'step' : 'steps'}" : "#{n} more #{n == 1 ? 'formula' : 'formulas'}"
    out = +%(<details class="docs-formula__build docs-ill-steps" markdown="1">\n<summary>#{label}</summary>\n\n)
    n = 0
    blocks.each do |block|
      if others.include?(block)
        n += 1
        tex = block.gsub(/\A\$\$\s*|\s*\$\$\z/, "").strip
        title = DocsFormulaBlocks.name_of(tex)
        title = title ? %(<p class="docs-formula__name">#{CGI.escapeHTML(title)}</p>) : ""
        out << %(<div class="docs-formula__step"><span class="docs-formula__num">#{n}</span><div>#{title}\\[#{CGI.escapeHTML(tex.gsub(/\s*\n\s*/, " "))}\\]</div></div>\n\n)
      elsif !block.match?(/ (?:is|are) as follows:\z/)
        out << block << "\n\n"
      end
    end
    out << "</details>\n\n"
  end

  # Gives the terms of a formula their colour. A term is the text of a \text{}, a letter,
  # or a piece of TeX ("\\text{EPS}_{2}", "\\beta", "R_{a}")
  def paint_terms(tex, colors)
    pieces = colors.keys.select { |k| k.match?(/[\\_(^]| - /) }.sort_by { |k| -k.size }
    tex.gsub(/#{Regexp.union(pieces)}|\\text\{[^}]*\}|\\[a-zA-Z]+|(?<![A-Za-z\\])[A-Za-z](?![A-Za-z])/) do |found|
      c = colors[found] || colors[found[/\A\\text\{(.*)\}\z/, 1]]
      c ? "\\class{il-#{c}}{#{found}}" : found
    end
  end

  # The formula in the colours of the illustration, with the example's numbers after it
  def illustrated_formula(formulas, ill)
    paint = ->(tex) { tex.gsub(/\[([aogvyem]):([^\]]+)\]/) { "\\class{il-#{Regexp.last_match(1)}}{#{Regexp.last_match(2)}}" } }
    formulas = formulas.map do |block|
      tex = block.gsub(/\A\$\$\s*|\s*\$\$\z/, "")
      # the result on the left keeps the colour of the text
      left, equals, right = tex.partition("=")
      if ill["color"]
        # a term that only stands on the left, as in an equation to solve, is painted there
        there = ill["color"].reject { |k, c| paint_terms(right, { k => c }) != right }
        left = paint_terms(left, there) if there.any?
        right = paint_terms(right, ill["color"])
      end
      left + equals + right
    end
    numbers = ill["numbers"] && paint.(ill["numbers"])
    if numbers && !ill["separate"]
      formulas[-1] = "#{formulas[-1]} = #{numbers}"
    elsif numbers
      formulas << numbers
    end
    # each in a box of its own, so docs_formula_blocks.rb doesn't take them for steps of one formula
    boxes = formulas.map { |f| %(<div markdown="1">\n\n$$\n#{f}\n$$\n\n</div>) }
    %(<div class="docs-ill-formula" id="formula" markdown="1">\n\n#{boxes.join("\n\n")}\n\n</div>)
  end

  # The example's result as a chart, with the code, the question and the table behind its buttons
  # (the pattern of _includes/ft-chart.html; ft-charts.js adds Data and Embed)
  def illustrated_chart(site, name, page_key, parts, page)
    own = "/assets/data/financetoolkit-docs-charts/#{page[:key]}/#{page[:chart]}.json"
    raise "docs_illustrations: #{page_key} has no chart" unless File.exist?(File.join(site.source, own))
    code = parts[:example].partition(/^Which returns:/).first
    if full_output(site, page[:key], page[:chart])
      code = code.sub(/(?:\.(?:tail|head)\(\d*\)|\.iloc\[(?:\[[^\]]*\]|[^\],\[]*)\])(\s*```\s*)\z/, '\1')
    end
    code = code.strip.sub(/\A```python\n/, "```python\n# pip install financetoolkit\n")
    question = (site.data.dig("financetoolkit_mcp", page[:key], page[:mcp]) || site.data.dig("financetoolkit_mcp", page[:key], page[:fn]) || {})["question"].to_s.strip
    action = lambda do |panel, icon, label, title|
      %(<button type="button" class="ft-chart-action" data-panel="#{panel}" aria-expanded="false" title="#{title}"><i class="fas #{icon}" aria-hidden="true"></i><span>#{label}</span></button>)
    end
    out = +%(<div class="ft-chart-box docs-result docs-ill-chart">\n<div class="ft-chart-actions" role="group" aria-label="Behind this chart">)
    out << action.("python", "fa-code", "Python", "The Python code that returns this chart's data")
    out << action.("mcp", "fa-comment-dots", "MCP", "The question to ask an AI assistant through the MCP server") unless question.empty?
    out << action.("parameters", "fa-sliders", "Parameters", "What the function in the Python code accepts") if page[:parameters].to_a.any?
    out << action.("notes", "fa-circle-info", "Notes", "What to know about the data and the calculation") unless page[:notes].to_s.empty?
    out << "</div>\n"
    out << %(<div class="ft-chart" data-chart="#{page[:chart]}" data-docs="#{page_key}" data-src="#{own}?v=#{site.time.to_i}" role="figure" aria-label="#{CGI.escapeHTML(name)}"><div class="ft-chart__loading" aria-hidden="true"></div></div>\n)
    out << %(<div class="ft-chart-panel" data-panel="python" hidden markdown="1">\n\n#{code}\n\n</div>\n)
    unless question.empty?
      out << <<~HTML
        <div class="ft-chart-panel" data-panel="mcp" hidden>
        <div class="ft-chart-panel__card">
        <p class="ft-chart-panel__label"><i class="fas fa-comment-dots" aria-hidden="true"></i> Ask your AI assistant</p>
        <p class="ft-chart-panel__question">#{CGI.escapeHTML(question)}</p>
        <div class="ft-chart-panel__foot">
        <p class="ft-chart-panel__note">Works in Claude, ChatGPT or any other client connected to the <a href="/projects/financetoolkit/mcp">Finance Toolkit MCP server</a>.</p>
        <button type="button" class="ft-chart-panel__copy"><i class="fas fa-copy" aria-hidden="true"></i><span>Copy</span></button>
        </div>
        </div>
        </div>
      HTML
    end
    if page[:parameters].to_a.any?
      out << %(<div class="ft-chart-panel" data-panel="parameters" id="parameters" hidden>\n<div class="ft-chart-panel__card">\n)
      out << %(<p class="ft-chart-panel__label"><i class="fas fa-sliders" aria-hidden="true"></i> Parameters</p>\n)
      out << parameters_list(site, page[:fn], page[:parameters]) << "</div>\n</div>\n"
    end
    unless page[:notes].to_s.empty?
      out << %(<div class="ft-chart-panel" data-panel="notes" id="notes" hidden markdown="1">\n<div class="ft-chart-panel__card docs-ill-notes" markdown="1">\n)
      out << %(<p class="ft-chart-panel__label"><i class="fas fa-circle-info" aria-hidden="true"></i> Notes</p>\n\n<!--terms-->\n\n#{page[:notes]}\n\n<!--/terms-->\n\n</div>\n</div>\n)
    end
    out << "</div>\n\n"
    out << "The figures come from the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, and the chart's buttons show how to get them yourself.\n{: .docs-boilerplate .docs-ill-source}\n\n"
  end

  # The docs sidebar is how readers move through the documentation, so it says
  # so: a line at its top on wide screens, and "Documentation menu" instead of
  # "Toggle menu" on the button that opens it on phones.
  def sidebar_data(nav, hint)
    { "nav" => nav, "hint" => hint, "menu_label" => "Documentation menu" }
  end

  # A quiet line pointing at the sidebar, used under the class intro and at the
  # end of Getting Started. On phones, where the sidebar is folded behind the
  # "Documentation menu" button, it links to that menu instead.
  OPEN_MENU = %(<label for="ac-toc" class="docs-browse-hint__open" onclick="setTimeout(function(){var s=document.querySelector('.sidebar');if(s)s.scrollIntoView({behavior:'smooth'});},50)">documentation menu</label>).freeze

  def browse_hint(sentence, wide_action, narrow_action)
    <<~HTML.gsub("\n", "")
      <p class="docs-browse-hint">
      <span class="docs-browse-hint__wide">#{sentence} #{wide_action}</span>
      <span class="docs-browse-hint__narrow">#{sentence} #{narrow_action.sub('%menu%', OPEN_MENU)}</span>
      </p>
    HTML
  end

  # the Portfolio class runs on its own transactions, so only its presets have an MCP question
  def examples_phrase(key)
    key == "portfolio" ? "with an example and its parameters" : "with what it measures, an example and the code"
  end

  def intro_hint(key)
    browse_hint("Every function of the #{CLASSES[key][:name]} module has its own page #{examples_phrase(key)}.",
                "Pick one from the sidebar on the left.", "Pick one from the %menu%.")
  end

  # closes Getting Started: the sidebar is the way to every metric (or, for the
  # data classes, every function) of the class
  def getting_started_hint(key)
    kind = DATA_CLASSES.include?(key) ? "function" : "metric"
    browse_hint("The sidebar gives access to every #{kind} in the #{CLASSES[key][:name]} module, each on its own page #{examples_phrase(key)}.",
                "Pick one there to open it.", "On a phone, open the %menu% to pick one.")
  end

  # up to twelve functions from the same sidebar group, nearest to this one in
  # the sidebar order first, so neighbouring functions link to each other
  def related_for(anchor, group_anchors, urls, limit = 12)
    list = group_anchors.select { |a| urls[a] }
    index = list.index(anchor) || 0
    (list - [anchor]).sort_by { |a| [(list.index(a) - index).abs, list.index(a)] }
                     .first(limit)
                     .sort_by { |a| list.index(a) }
  end

  # the docstring's "Also known as: PE ratio, P/E ratio, ..." names, used as
  # alternate names in the structured data
  def also_known_as(desc)
    list = desc[/^\*\*Also known as:\*\*\s*\n\s*\n((?:- .+\n?)+)/, 1]
    # the list form, one line per method: every method's names
    return list.lines.flat_map { |l| l.strip.sub(/\A- [^:]+: /, "").sub(/\.\z/, "").split(/,\s*/) }.map(&:strip).reject(&:empty?) if list
    line = desc[/\*\*Also known as:\*\*[ \t]*(.+)/, 1].to_s
    line.sub(/\.\s*\z/, "").split(/,\s*/).map(&:strip).reject(&:empty?)
  end

  def unique_description(name, text, seen)
    unless seen.include?(text)
      seen << text
      return text
    end
    text = "#{name}: #{text}"
    text = "#{text[0, 155][0, text[0, 155].rindex(' ') || 155]}..." if text.length > 158
    seen << text
    text
  end

  # Getting Started for classes reached through the Toolkit: the matching
  # section on the Toolkit page, minus its first paragraph (the class page
  # already opens with the same introduction) and its "see this link" line
  # (which points at the class page itself).
  def getting_started_from_toolkit(key, body)
    parts = parse(body)
    paragraphs = parts[:description].split(/\n\s*\n/).map(&:strip)
    paragraphs.shift
    paragraphs.reject! { |p| p.start_with?("See the following link") }
    name = CLASSES[key][:name]
    standalone = paragraphs.any? { |p| p.include?("from financetoolkit import") }
    lead = if parts[:example].include?("Toolkit(") && standalone
             "The example below uses it through a `Toolkit` instance instead."
           elsif parts[:example].include?("Toolkit(")
             "The #{name} module is reached through a `Toolkit` instance, as shown below."
           elsif standalone
             # the paragraphs already explain the standalone import
             "For example:"
           else
             "The #{name} module can also be used on its own, as shown below."
           end
    out = +"## Getting Started\n\n"
    out << paragraphs.join("\n\n") << "\n\n" unless paragraphs.empty?
    out << lead << "\n\n"
    out << parts[:example] << "\n" unless parts[:example].empty?
    out
  end

  # Getting Started on the main docs page: a short tour taken from the Finance
  # Toolkit README, since initialising alone says little about what it does.
  TOOLKIT_GETTING_STARTED = <<~MD.freeze
    ## Getting Started

    Create a `Toolkit` instance with the tickers you want to analyse and your Financial Modeling Prep API key. Everything else hangs off this one instance: the data functions on this page, and every module as an attribute, such as `companies.ratios`.

    ```python
    from financetoolkit import Toolkit

    companies = Toolkit(
        ["AAPL", "MSFT"],
        api_key="FINANCIAL_MODELING_PREP_KEY",
        start_date="2017-12-31",
    )
    ```

    The data functions return the underlying data for all tickers at once. For example, the historical market data, selected here for Apple:

    ```python
    historical_data = companies.get_historical_data()

    historical_data.xs("AAPL", axis=1, level=1)
    ```

    | date       |    Open |    High |     Low |   Close |   Adj Close |      Volume |   Dividends |   Return |   Cumulative Return |
    |:-----------|--------:|--------:|--------:|--------:|------------:|------------:|------------:|---------:|--------------------:|
    | 2018-01-02 | 42.54   | 43.075  | 42.315  | 43.065  |       40.78 | 1.02224e+08 |           0 |   0      |              1      |
    | 2018-01-03 | 43.1325 | 43.6375 | 42.99   | 43.0575 |       40.77 | 1.17982e+08 |           0 |  -0.0002 |              0.9998 |
    | 2018-01-04 | 43.135  | 43.3675 | 43.02   | 43.2575 |       40.96 | 8.97384e+07 |           0 |   0.0047 |              1.0044 |
    | 2018-01-05 | 43.36   | 43.8425 | 43.2625 | 43.75   |       41.43 | 9.46401e+07 |           0 |   0.0115 |              1.0159 |
    | 2018-01-08 | 43.5875 | 43.9025 | 43.4825 | 43.5875 |       41.27 | 8.22711e+07 |           0 |  -0.0039 |              1.012  |

    The modules calculate on top of that data. Every metric has its own `get_` function, and a whole category can be calculated at once. For example, all profitability ratios, selected here for Microsoft:

    ```python
    profitability_ratios = companies.ratios.collect_profitability_ratios()

    profitability_ratios.loc["MSFT"]
    ```

    |                                 |    2017 |    2018 |    2019 |    2020 |    2021 |    2022 |    2023 |
    |:--------------------------------|--------:|--------:|--------:|--------:|--------:|--------:|--------:|
    | Gross Margin                    |  0.6191 |  0.6525 |  0.659  |  0.6778 |  0.6893 |  0.684  |  0.6892 |
    | Operating Margin                |  0.2482 |  0.3177 |  0.3414 |  0.3703 |  0.4159 |  0.4206 |  0.4177 |
    | Net Profit Margin               |  0.2357 |  0.1502 |  0.3118 |  0.3096 |  0.3645 |  0.3669 |  0.3415 |
    | Interest Coverage Ratio         | 13.9982 | 16.5821 | 20.3429 | 25.3782 | 34.7835 | 47.4275 | 52.0244 |
    | Income Before Tax Profit Margin |  0.2574 |  0.3305 |  0.3472 |  0.3708 |  0.423  |  0.4222 |  0.4214 |

    The same instance gives access to every other module:

    ```python
    # Extended DuPont Analysis
    companies.models.get_extended_dupont_analysis()

    # Weekly Value at Risk
    companies.risk.get_value_at_risk(period="weekly")

    # Ichimoku Cloud
    companies.technicals.get_ichimoku_cloud()

    # Correlations with the Fama-French factors, per quarter
    companies.performance.get_factor_asset_correlations(period="quarterly")
    ```

    A few options work across nearly every function:

    - **`growth` and `lag`:** `growth=True` returns the period-over-period growth instead of the value, and `lag` sets how many periods back it is measured against (e.g. `lag=4` for year-over-year growth on quarterly data).
    - **`rolling` and `trailing`:** compute a metric over a sliding window, or as a trailing sum or average (e.g. `trailing=4` for trailing twelve months on quarterly data).
    - **`standardize`:** `standardize=True` turns values into Z-scores against their own history, which makes metrics on different scales comparable.
  MD

  # Getting Started for classes created directly: the import and constructor
  # lines of the first example on the page.
  def getting_started_from_constructor(key, sections)
    klass = CONSTRUCTORS[key]
    code = sections.values.map { |_, body| parse(body)[:example][/```python\n(.*?)```/m, 1] }.compact
                   .find { |c| c.include?("#{klass}(") }
    return "" unless code
    lines = []
    depth = 0
    started = false
    code.each_line do |line|
      lines << line
      started ||= line.include?("#{klass}(")
      depth += line.count("(") - line.count(")") if started
      break if started && depth <= 0
    end
    lead = case key
           when "toolkit" then "Create a `Toolkit` instance with the tickers you want to analyse and your Financial Modeling Prep API key. Every module is then available as an attribute of that instance, for example `toolkit.ratios`, and the Toolkit's own functions retrieve the underlying data."
           else "Import the `#{klass}` class and create an instance as shown below."
           end
    "## Getting Started\n\n#{lead}\n\n```python\n#{lines.join.rstrip}\n```\n"
  end

  # A sidebar entry "<function>--<variant>" is the same function with another
  # argument (_data/docs_variants.yml): the Adjusted Sharpe Ratio is
  # get_sharpe_ratio with method="adjusted". Its page takes the lines of the
  # function's own docstring about that variant, the function's example with the
  # argument added and the function's parameters.
  def variant_text(description, matches, intro = nil)
    lines = description.lines.map(&:rstrip)
    math = lines.each_index.select { |i| lines[i].strip == "$$" }
    pieces = Array(matches).filter_map do |m|
      # { text: ... } is the website's own sentence, e.g. what the letters in a formula stand for
      next ["text", m["text"].strip, false] if m.is_a?(Hash)
      i = lines.index { |l| l.include?(m) }
      next unless i
      open_at = math.select { |j| j < i }
      if open_at.size.odd? # inside a formula block: the whole block
        close = math.find { |j| j > i }
        next ["formula", lines[open_at.last..close].join("\n"), false]
      end
      text = lines[i]
      nxt = (i + 1...lines.size).find { |j| !lines[j].strip.empty? }
      if nxt && lines[nxt].strip == "$$"
        close = math.find { |j| j > nxt }
        text += "\n\n" + lines[nxt..close].join("\n")
      end
      bullet = text.start_with?("- ") && !text.match?(/\A- (paper|library|source) \| /)
      text = text.sub(/\A- (?:paper \| )?(.+\(\d{4}\)\..*)\z/m, 'Source: \\1')
                 .sub(/\A- (?:`"[^"]+"`|[A-Z][\w-]*(?: [A-Z][\w-]*)*) - /, "")
                 .sub(/\A- /, "")
                 .sub(/\A[A-Z][\w-]*(?: \(\w+=\w+\))?: /, "")
      # a bullet named in several words ("- Garman-Klass Yang-Zhang: ...") loses its name too
      text = text.sub(/\A[A-Z][\w-]*(?: [A-Z][\w-]*)+: /, "") if bullet
      ["text", text, bullet]
    end
    # two matches inside one paragraph take it once
    pieces = pieces.uniq { |kind, text, _| [kind, text] }
    # a docstring bullet reads "- Parkinson - uses the daily trading range…"; the
    # variant's name goes in front ("Parkinson Volatility uses…")
    if intro && (at = pieces.index { |_, _, bullet| bullet } || pieces.index { |kind, _, _| kind == "text" })
      pieces[at][1] = "#{intro} #{pieces[at][1]}"
    end
    out = []
    pieces.each do |kind, text, _|
      out << "The formula is as follows:" if kind == "formula" && !out.last.to_s.rstrip.end_with?(":", "$$")
      out << text.sub(/\A[a-z]/, &:upcase)
    end
    out.join("\n\n")
  end

  # The function's own page keeps to the default: the docstring's lines on the
  # variants go and a line links to their pages instead.
  def focus_text(description, focus, siblings)
    lines = description.lines.map(&:rstrip)
    Array(focus["cut"]).each do |from, upto|
      i = lines.index { |l| l.include?(from) }
      next unless i
      prev = (0...i).to_a.reverse.find { |j| !lines[j].strip.empty? }
      i = prev if prev && lines[prev].strip == "$$" # the formula block it opens
      j = upto ? (lines.index { |l| l.include?(upto) } || lines.size) : lines.size
      lines.slice!(i...j) if j > i
    end
    Array(focus["trim"]).each do |t|
      lines.map! { |l| (k = l.index(t)) ? l[0...k] : l }
    end
    text = lines.join("\n").gsub(/\n{3,}/, "\n\n").strip
    return text if siblings.empty?
    links = siblings.map { |t, u| "[#{t}](#{u})" }
    list = links.size > 1 ? "#{links[0..-2].join(', ')} and #{links[-1]}" : links[0]
    text + (links.size > 4 ? "\n\nRelated variants, each on its own page:\n{: .docs-siblings}\n\n" + links.map { |l| "- #{l}" }.join("\n") + "\n{: .docs-siblings-list}" : "\n\n#{links.size > 1 ? 'Related variants, each on its own page' : 'A related variant has its own page'}: #{list}.\n{: .docs-siblings}")
  end

  # A docstring with several named methods describes each in a block of its own
  # (the agreed layout): a paragraph opening "The <Name> is/are ...", then "The
  # formula for the <Name> is as follows:" with its formulas, then what its
  # symbols stand for and how to read it. Paragraphs before the first block are
  # the function's general introduction; "Also known as" and "See definition"
  # close the text. Returns nil for a function without a named block.
  # A method block opens with its name ("The Parkinson Volatility of ..."), or, for an
  # optimization, with the optimization of that measure ("The Mean-MAD Optimization
  # weighs the expected return of a portfolio against its Mean Absolute Deviation")
  def block_opener?(para, name)
    n = Regexp.escape(name)
    para.lstrip.match?(/\AThe #{n}(?![\w-])/) ||
      para.lstrip.match?(/\AThe [\w-]+(?: [\w-]+)* Optimization weighs [^.]*? against its #{n}(?![\w-])/)
  end

  def method_blocks(desc)
    paras = desc.split(/\n\s*\n/)
    # the formula's lead-in starts "The formula for the <Name>" and may go on to
    # explain its first step ("... starts from the same middle band:"); the name
    # is the longest run of its words that an earlier paragraph opens with
    intros = paras.each_index.filter_map do |i|
      rest = paras[i].strip[/\AThe formula for the (.+)\z/m, 1]
      next unless rest
      words = rest.split
      # a name ends in a capitalised word ("Kernel VaR", not "Kernel VaR is")
      name = words.size.downto(1).lazy.map { |k| words[0...k].join(" ").sub(/[,:;.]\z/, "") }
                  .select { |cand| cand.split.last.match?(/[A-Z0-9]/) }  # "t-Test" counts
                  .find { |cand| (0...i).any? { |j| block_opener?(paras[j], cand) } }
      [i, name] if name
    end
    # one named block is enough when the default method is written as the introduction
    # ("The formula for the multiple linear regression", then "The q5 Model ...")
    return nil if intros.empty?
    starts = []
    intros.each do |i, name|
      floor = starts.empty? ? 0 : intros[starts.size - 1][0] + 1
      s = (floor...i).find { |j| block_opener?(paras[j], name) }
      starts << [s || i, name]
    end
    tail = paras.index { |p| p.lstrip.start_with?("**Also known as:**", "**See definition:**") } || paras.size
    blocks = starts.each_with_index.map do |(s, name), k|
      e = k + 1 < starts.size ? starts[k + 1][0] : tail
      { :name => name, :text => paras[s...e].join("\n\n") }
    end
    { :intro => paras[0...starts[0][0]], :blocks => blocks, :closing => paras[tail..] || [] }
  end

  # References of a function with method blocks start with the methods they
  # belong to ("- paper | EVT VaR, GARCH VaR: McNeil, A.J. ..."). A page keeps
  # the papers of its own methods, without that prefix, and the papers without
  # one; the libraries stay on the function's own page, and on a method's page
  # only when they name it.
  def block_references(refs, names, all_names, main)
    return refs if refs.to_s.empty?
    prefix = /\A- paper \| ((?:#{all_names.map { |n| Regexp.escape(n) }.join('|')})(?:, (?:#{all_names.map { |n| Regexp.escape(n) }.join('|')}))*): /
    lines = refs.lines.filter_map do |line|
      if (m = line.match(prefix))
        owners = m[1].split(", ")
        next unless (owners & names).any?
        line.sub(prefix, "- paper | ")
      elsif line.start_with?("- library | ")
        # a library that names a method ("(Price Bands)") belongs to that method's page
        named = all_names.select { |n| line.include?(n) }
        next line if main && (named.empty? || (named & names).any?)
        line if (named & names).any?
      elsif line.start_with?("- ")
        line
      end
    end
    lines.empty? ? "" : "**References:**\n\n" + lines.join
  end

  # "Also known as" of a function with method blocks is a list per method
  # ("- Price Bands: PBands, smoothed Bollinger Bands"); a page keeps the names
  # of its own methods, on one line like a single method's.
  def own_aka(closing, names)
    i = closing.index { |p| p.strip == "**Also known as:**" }
    return closing unless i && closing[i + 1].to_s.lstrip.start_with?("- ")
    aka = closing[i + 1].lines.filter_map do |line|
      m = line.strip.match(/\A- (.+?): (.+)\z/)
      m[2].sub(/\.\z/, "") if m && names.include?(m[1])
    end
    rest = closing[0...i] + closing[(i + 2)..]
    aka.empty? ? rest : closing[0...i] + ["**Also known as:** #{aka.join(', ')}."] + closing[(i + 2)..]
  end

  # The function's own page: the general introduction, the blocks no other page
  # takes (the default method) and links to the methods' own pages.
  def block_main_parts(parts, blocks, taken, siblings)
    own = blocks[:blocks].reject { |b| taken.include?(b[:name]) }
    closing = own_aka(blocks[:closing], own.map { |b| b[:name] })
    text = (blocks[:intro] + own.map { |b| b[:text] } + closing).join("\n\n")
    unless siblings.empty?
      links = siblings.map { |t, u| "[#{t}](#{u})" }
      list = links.size > 1 ? "#{links[0..-2].join(', ')} and #{links[-1]}" : links[0]
      # the other methods of the same function, said as such: "The Polarized Fractal
      # Efficiency has a page" on the Efficiency Ratio's page left the link unexplained
      text += (links.size > 4 ? "\n\nRelated methods, each on its own page:\n{: .docs-siblings}\n\n" + links.map { |l| "- #{l}" }.join("\n") + "\n{: .docs-siblings-list}" : "\n\n#{links.size > 1 ? 'Related methods, each on its own page' : 'A related method has its own page'}: #{list}.\n{: .docs-siblings}")
    end
    all = blocks[:blocks].map { |b| b[:name] }
    parts.merge(:description => text, :summary => own.map { |b| b[:text] }.join("\n\n"),
                :references => block_references(parts[:references], own.map { |b| b[:name] }, all, true))
  end

  # A method's page: the function's general introduction without its "Calculate
  # the ..." opener, the method's block, the example with its argument.
  def block_variant_parts(parts, blocks, variant, fn_name, base)
    block = blocks[:blocks].find { |b| b[:name] == variant["block"] }
    intro = blocks[:intro].dup
    intro.shift if intro.first.to_s.match?(CODE_VERB)
    # The function's general introduction is written for the whole family and stays on the
    # function's own page. A method's page keeps only the paragraphs that define symbols its
    # formula uses (the shock e_t of every GARCH model), with the formulas right under them,
    # as the setup before the method; a closing line links to the family's page.
    setup = setup_paragraphs(intro, block[:text])
    closing = own_aka(blocks[:closing], [block[:name]])
    family = base && base[:url] ? ["The [#{base[:title]}](#{base[:url]}) page explains what the related methods share and lists all of them.\n{: .docs-siblings}"] : []
    # the setup follows the method's opening paragraph, which names it
    own = block[:text].split(/\n\s*\n/)
    own = own.take(1) + setup + own.drop(1)
    text = (own + family + closing).join("\n\n")
    example = variant["example"] ? variant["example"].strip : variant_example(parts[:example], fn_name, variant["argument"], variant["drop"])
    example += "\n\nWhich returns:\n\n#{variant['output'].strip}" if variant["output"]
    all = blocks[:blocks].map { |b| b[:name] }
    { :description => text, :arguments => parts[:arguments], :example => example, :summary => block[:text],
      :references => block_references(parts[:references], [block[:name]], all, false) }
  end

  # Paragraphs of a function's introduction that a method's formula depends on: a paragraph
  # with inline math whose symbols the method's text uses, and the display formulas after it.
  def setup_paragraphs(intro, block_text)
    keep = []
    intro.each_with_index do |para, i|
      next if para.strip.start_with?("$$", "- ", "|")
      # variables such as e_{t} or \sigma_{t}, not values or conditions such as H = 0.5
      symbols = para.scan(/\$\$(.+?)\$\$/m).flatten.map(&:strip)
                    .select { |x| x.length >= 2 && x.match?(/[_\\]/) && !x.match?(/[=<>]/) }
      next unless symbols.any? { |sym| block_text.include?(sym) }
      keep << para
      j = i + 1
      while j < intro.size && intro[j].strip.start_with?("$$")
        keep << intro[j]
        j += 1
      end
    end
    keep.uniq
  end

  def variant_example(example, fn_name, argument, drop = [])
    code = example.partition(/^Which returns:/).first.strip
    code = code.sub(/\.#{Regexp.escape(fn_name)}\(([^)]*)\)/) do
      # the argument replaces the example's own value of it (method="close")
      own = argument.split("=").first.strip
      inner = Regexp.last_match(1).split(",").map(&:strip)
                .reject { |a| a.empty? || a.split("=").first.strip == own || Array(drop).include?(a.split("=").first.strip) }.join(", ")
      ".#{fn_name}(#{argument}#{inner.empty? ? '' : ", #{inner}"})"
    end
    code[/\A```python\n.*?^```/m] || code
  end

  def variant_parts(parts, variant, fn_name, base)
    text = variant_text(parts[:description], variant["match"], variant["intro"])
    example = variant["example"] ? variant["example"].strip : variant_example(parts[:example], fn_name, variant["argument"], variant["drop"])
    example += "\n\nWhich returns:\n\n#{variant['output'].strip}" if variant["output"]
    { :description => text, :arguments => parts[:arguments], :example => example, :references => pick_references(parts[:references], variant["refs"]) }
  end

  def generate(site)
    seen_descriptions = []
    built = []
    function_urls = {}
    moved = []
    pages = site.pages.each_with_object({}) { |page, map| map[page.url] = page if page.url.start_with?(DOCS_ROOT) }
    toolkit_page = pages[DOCS_ROOT]
    toolkit_sections = toolkit_page ? toolkit_page.content.scan(SECTION).to_h { |fn, body| [fn.downcase, body] } : {}
    # toolkit.portfolio is the Portfolio Optimization module; the Portfolio class has a page of its own
    toolkit_sections["portfolio-optimization"] = toolkit_sections.delete("portfolio") if toolkit_sections.key?("portfolio")

    CLASSES.each do |key, cls|
      class_page = pages[cls[:url]]
      next unless class_page

      functions, groups, collectors = sidebar(site, key)
      # sidebar anchors are lowercase (kramdown's heading ids), a few function
      # names are not (get_EBT_to_EBIT), so sections are keyed by the lowercase
      # name and keep the real one for the code sample
      sections = class_page.content.scan(SECTION).to_h { |fn, body| [fn.downcase, [fn, body]] }

      urls = {}
      summaries = {}
      used = CLASSES.keys.to_h { |k| [k, true] } # toolkit pages share /docs/ with the classes
      functions.each do |anchor, info|
        next unless sections.key?(anchor.split("--").first)
        slug = slugify(info[:title])
        slug = "#{slug}-#{slugify(anchor.delete_prefix('get_'))}" if used[slug]
        used[slug] = true
        urls[anchor] = "#{cls[:url]}/#{slug}"
      end
      function_urls[key] = urls

      urls.each do |anchor, url|
        info    = functions[anchor]
        base_anchor = anchor.split("--").first
        fn_name, body = sections[base_anchor]
        parts   = parse(body)
        variant = site.data.dig("docs_variants", key, anchor)
        blocks = method_blocks(parts[:description])
        block_variants = (site.data.dig("docs_variants", key) || {}).select { |a, v| a.start_with?("#{base_anchor}--") && v["block"] }
        if blocks && variant && variant["block"]
          base = { :title => functions[base_anchor][:title], :url => urls[base_anchor] }
          parts = block_variant_parts(parts, blocks, variant, fn_name, base)
        elsif blocks && !block_variants.empty? && anchor == base_anchor
          siblings = block_variants.keys.select { |a| urls[a] }.map { |a| [functions[a][:title], urls[a]] }
          parts = block_main_parts(parts, blocks, block_variants.values.map { |v| v["block"] }, siblings)
        elsif variant && variant["argument"]
          base = anchor == base_anchor ? nil : { :title => functions[base_anchor][:title], :url => urls[base_anchor] }
          parts = variant_parts(parts, variant, fn_name, base)
        elsif variant
          siblings = functions.keys.select { |a| a.start_with?("#{anchor}--") }
                              .map { |a| [functions[a][:title], urls[a]] }
          parts = parts.merge(:description => focus_text(parts[:description], variant, siblings),
                              :references => pick_references(parts[:references], variant["refs"]))
        end
        # a function alone in its sidebar group falls back to its neighbours in
        # the whole class, so every page links onwards
        pool    = groups[info[:group]].count { |a| urls[a] } > 1 ? groups[info[:group]] : functions.keys
        group   = pool.equal?(groups[info[:group]]) ? info[:group] : cls[:name]
        related = related_for(anchor, pool, urls).map { |a| { :title => functions[a][:title], :url => urls[a], :group => group } }

        formula = parts[:description].match?(/^\s*\$\$\s*$/)
        # a function's notes split by method: general ones on every page, one that
        # names a method only on that method's page
        family = ([base_anchor] + functions.keys.select { |a| a.start_with?("#{base_anchor}--") && urls[a] })
                 .map { |a| [a, functions[a][:title]] }
        parts = parts.merge(:notes => notes_for_page(notes_for(parts[:arguments].to_s), anchor, family))
        # a variant's page has no MCP question of its own (the function's asks for the default)
        content = content_for(site, info[:title], key, fn_name, parts, related, variant ? anchor + "--variant" : fn_name, variant ? anchor : fn_name)
        reads = reads?(content.include?("docs-ill") ? content : content[/<!--terms-->(.*?)<!--\/terms-->/m, 1].to_s, url.delete_prefix("#{DOCS_ROOT}/"), site.data["docs_sections"])
        profile = search_profile(info[:title], key, fn_name, formula, reads)
        # a method's own block makes the search description, not the function's opener
        description = unique_description(info[:title], written_description(site, url, profile[:closing]) || description_for(parts[:summary] || parts[:description], profile[:closing]), seen_descriptions)
        summaries[anchor] = summary_for(parts[:description])
        page = Page.new(site, site.source, url.delete_prefix("/").sub(%r{/[^/]+\z}, ""), "#{url.split('/').last}.md")
        page.content = primes(content)
        page.data.merge!(
          "layout"               => "single",
          "title"                => primes(info[:title]),
          "seo_title"            => primes(seo_title_for(info[:title], key, formula, fn_name, reads)),
          "seo_title_suffix"     => false,
          "description"          => primes(description),
          "excerpt"              => primes(description),
          "permalink"            => url,
          "classes"              => "wide-sidebar",
          "author_profile"       => false,
          "sidebar"              => sidebar_data(cls[:nav], "Every function has its own page #{examples_phrase(key)}. Pick one below."),
          "redirect_from"        => ["#{url}/"],
          "docs_module"          => cls[:name],
          "docs_module_url"      => cls[:url],
          "docs_function"        => fn_name,
          "docs_chart"           => content[/data-docs="[^"]*" data-src="([^"?]+)/, 1],
          "docs_aka"             => also_known_as(parts[:description]),
          "docs_formula"         => formula,
          "docs_reads"           => reads,
          "docs_code"            => parts[:example].to_s.partition(/^Which returns:/)[0][/```(?:python)?\n(.*?)```/m, 1].to_s.strip,
          "docs_keywords"        => (profile[:keywords] + also_known_as(parts[:description])).uniq.join(", "),
          "image"                => "/assets/images/projects/FinanceToolkit.jpg",
          "share"                => true,
          "last_modified_at"     => changed_at(site, class_page),
          "last_modified_at_from_git" => class_page.data["last_modified_at_from_git"]
        )
        site.pages << page
        GENERATED << page.relative_path
        built << [page, key, info[:title]]
      end

      # The class page keeps what comes before its first function (intro,
      # install, search) and gains a Getting Started section. Functions with a
      # page of their own, and on the Toolkit page the per-class sections that
      # move to the class pages, are removed.
      intro, first_heading, rest = class_page.content.partition(/^## \w+\n/)
      remaining = (first_heading + rest).gsub(SECTION) do
        name = Regexp.last_match(1).downcase
        urls[name] || collector?(key, name) || (key == "toolkit" && CLASSES.key?(name)) ? "" : Regexp.last_match(0)
      end
      remaining = remaining.gsub(REFERENCES) { |block| "\n\n**References:**\n\n" + references_list(block) }
      # pages that include their own walkthrough (_includes/financetoolkit-getting-started)
      # already have a Getting Started section, so they don't get a generated one
      started = if intro.include?("financetoolkit-getting-started/") then ""
                elsif toolkit_sections.key?(key) then getting_started_from_toolkit(key, toolkit_sections[key])
                elsif key == "toolkit" then TOOLKIT_GETTING_STARTED.dup
                elsif CONSTRUCTORS.key?(key) then getting_started_from_constructor(key, sections)
                else ""
                end

      forward = urls.dup
      if key == "toolkit"
        CLASSES.each { |k, c| forward[k] = c[:url] if toolkit_sections.key?(k) }
        forward["portfolio"] = CLASSES["portfolio-optimization"][:url]
        # the External Datasets guide used to be a section of this page
        forward["using-external-datasets"] = "#{DOCS_ROOT}/external-datasets"
      end
      Array(REMOVED[key]).each do |anchor, (old_slug, replacement)|
        # a replacement in another module is its page's URL, built later
        moved_away = replacement.to_s.start_with?("/")
        # a method page that isn't built (no release has its block yet) forwards to its function
        target = moved_away ? replacement : (urls[replacement] || urls[replacement.to_s.split("--").first] || cls[:url])
        forward[anchor] = target unless anchor.include?("-")
        URL_MAP["#{cls[:url]}##{anchor}"] = target
        old = "#{cls[:url]}/#{old_slug}"
        next if old == target
        # a method page now lives under the old slug: it is the page, not a redirect
        if (same = built.find { |pg, _, _| pg.url == old }&.first)
          forward[anchor] = same.url unless anchor.include?("-")
          URL_MAP["#{cls[:url]}##{anchor}"] = same.url
          next
        end
        next moved << [old, target] if moved_away
        page = built.find { |pg, _, _| pg.url == target }&.first || class_page
        page.data["redirect_from"] = Array(page.data["redirect_from"]) | [old, "#{old}/"]
      end
      started = started.rstrip + "\n\n" + getting_started_hint(key) + "\n" unless started.empty?
      # the hint goes under the intro text, just before the install instructions
      hint = intro_hint(key) + "\n\n"
      install = intro.index(/^(Use it in Claude|To install the FinanceToolkit|Unlike the other modules)/)
      intro = if install then intro.dup.insert(install, hint)
              else
                paragraphs = intro.strip.split(/\n\s*\n/, 2)
                ([paragraphs.first, hint.strip] + paragraphs.drop(1)).join("\n\n")
              end
      class_page.data["sidebar"] = sidebar_data(cls[:nav], "Every function has its own page #{examples_phrase(key)}. Pick one below.")
      class_page.content = intro.rstrip + "\n\n" + started + "\n" + overview(cls, groups, functions, urls, summaries) + remaining + <<~HTML

        <script>
          (function () {
            var pages = #{JSON.generate(forward)};
            var target = pages[decodeURIComponent(location.hash.slice(1)).toLowerCase()];
            if (target) location.replace(target);
          })();
        </script>
      HTML
      forward.each { |anchor, url| URL_MAP["#{cls[:url]}##{anchor}"] = url }

      # collect_ functions: links go to the module page, their old pages
      # (/docs/ratios/all-profitability-ratios) redirect there
      collectors.each do |anchor, title|
        URL_MAP["#{cls[:url]}##{anchor}"] = cls[:url]
        RETIRED << "#{cls[:url]}##{anchor}"
        old = "#{cls[:url]}/#{slugify(title)}"
        class_page.data["redirect_from"] = Array(class_page.data["redirect_from"]) | [old, "#{old}/"]
      end
    end

    moved.each do |old, target|
      page = built.find { |pg, _, _| pg.url == target }&.first or raise "No page at #{target} for #{old}"
      page.data["redirect_from"] = Array(page.data["redirect_from"]) | [old, "#{old}/"]
    end
    generate_concepts(site, function_urls, built, seen_descriptions)
    distinct_titles(built)
    drawn = built.map { |b| b.first.url.to_s.sub(/\.html\z/, "") }
    lost = (site.data["docs_illustrations"] || {}).flat_map { |m, e| e.keys.map { |s| m == "general" ? s : "#{m}/#{s}" } }.reject { |k| drawn.any? { |u| u.end_with?("/docs/#{k}") } }
    raise "docs_illustrations: no such page: #{lost.join(', ')}" if lost.any?
    link_terms(site, built)
    rewrite_navigation(site)
  end

  # Concept pages: terms the docs use that have no metric of their own (backwardation,
  # the risk-free rate), from the Finance Toolkit's concepts.yaml via docs.py
  # (_data/financetoolkit_concepts.yml). Each explains the term, shows an example built
  # from the Toolkit's metrics, cites its sources and links the related metrics and
  # concepts. They sit in a Concepts group at the end of their module's sidebar.
  def generate_concepts(site, function_urls, built, seen_descriptions)
    concepts = site.data["financetoolkit_concepts"] || {}
    return if concepts.empty?
    titles = built.to_h { |pg, _, title| [pg.url.sub(/\.html\z/, ""), title] }
    taken = function_urls.values.flat_map(&:values).to_set
    urls = {}
    concepts.each do |id, c|
      cls = CLASSES[c["module"]] or raise "Concept #{id}: no module #{c['module']}"
      url = "#{cls[:url]}/#{slugify(c['title'])}"
      url = "#{url}-concept" if taken.include?(url)
      urls[id] = url
    end
    pill = ->(title, url, extra = "") { %(<a href="#{url}" class="ft-module-pill#{extra}">#{CGI.escapeHTML(title)}</a>) }
    concepts.each do |id, c|
      key = c["module"]
      cls = CLASSES[key]
      url = urls[id]
      out = +""
      text, data = with_headings(c["description"].to_s.strip, c["title"], url.delete_prefix("#{DOCS_ROOT}/"), site.data["docs_sections"])
      page_key = url.delete_prefix("#{DOCS_ROOT}/")
      ill = illustration(site, page_key)
      charted = ill && chart_data?(File.join(site.source, "/assets/data/financetoolkit-docs-charts/concepts/#{id}.json"), id)
      raise "docs_illustrations: #{page_key} has a chart but no sentence that introduces it" if charted && ill["chart"].to_s.empty?
      noted, pages = "", ""
      if ill
        opening, noted, pages = illustrated_opening(c["title"], page_key, ill, text, data, :concept => true)
        out << opening
        data = ""
      else
        out << "<!--terms-->\n\n" << text << "\n\n<!--/terms-->\n\n"
      end
      code, _, result = c["example"].to_s.partition(/^Which returns:[ \t]*$/)
      if charted
        page = { :key => "concepts", :fn => id, :chart => id, :mcp => id, :notes => noted }
        out << "#{ill['chart']}\n\n" << illustrated_chart(site, c["title"], page_key, { :example => c["example"].to_s }, page)
        noted = ""
      elsif !code.strip.empty?
        python = "#{install_line(code, key)}#{code.strip}\n"
        # the same question for ChatGPT or Claude (_data/financetoolkit_mcp/concepts.yml)
        mcp = mcp_question(site, "concepts", id)
        out << example_heading(c["title"]) << example_card(example_label(code), [["Python", "fab fa-python", python],
                                                  ["Ask ChatGPT or Claude", "fas fa-comments", mcp.empty? ? mcp_pointer(c["title"]) : mcp]])
        unless result.strip.empty?
          out << "Which returns:\n{: .docs-example__returns}\n\n"
          # the chart (_data/financetoolkit_docs_charts/concepts.yml), with the table behind
          # its Table button, as on the metric pages
          own = "/assets/data/financetoolkit-docs-charts/concepts/#{id}.json"
          if File.exist?(File.join(site.source, own))
            out << %(<div class="ft-chart-box docs-result">\n<div class="ft-chart-actions" role="group" aria-label="This result">)
            out << %(<button type="button" class="ft-chart-action" data-panel="table" aria-expanded="false" title="Every row of the result as a table"><i class="fas fa-table" aria-hidden="true"></i><span>Table</span></button></div>\n)
            out << %(<div class="ft-chart" data-chart="#{id}" data-src="#{own}?v=#{site.time.to_i}" role="figure" aria-label="#{CGI.escapeHTML(c['title'].to_s)}"><div class="ft-chart__loading" aria-hidden="true"></div></div>\n)
            out << %(<div class="ft-chart-panel docs-result__table" data-panel="table" hidden markdown="1">\n\n#{result.strip}\n\n</div>\n</div>\n\n)
          else
            out << result.strip << "\n\n"
          end
        end
        out << next_step(c["title"], key, true)
      end
      out << "<!--terms-->\n\n#{noted}\n\n<!--/terms-->\n\n" unless noted.empty?
      out << data_section(c["title"], data)
      references = references_section(c["references"].to_s)
      out << (ill ? references.sub("{: #references}", "{: #references .docs-quiet}") : references)
      metrics, related = [], []
      Array(c["related"]).each do |name|
        if name.start_with?("concept:")
          other = name.delete_prefix("concept:")
          related << pill.call(concepts.dig(other, "title"), urls[other], " ft-module-pill--concept") if urls[other]
        else
          target = function_urls.dig(key, name.downcase) || function_urls.values.filter_map { |m| m[name.downcase] }.first
          metrics << pill.call(titles[target] || name, target) if target
        end
      end
      # one list, the concepts set apart by their colour
      pills = metrics + related
      unless pills.empty?
        heading = metrics.empty? ? "Related Concepts" : related.empty? ? "Related Metrics" : "Related Concepts and Metrics"
        out << "## #{heading}\n\n"
        out << %(<div class="ft-module-switcher docs-related">\n  #{pills.join("\n  ")}\n</div>\n\n)
        out << "<!--terms-->\n\n#{pages}\n\n<!--/terms-->\n\n" unless pages.empty?
      end
      version = site.time.to_i
      out << %(<script src="/assets/js/docs-tabs.js?v=#{version}" defer></script>\n) if out.include?("docs-tabs")
      out << %(<script src="/assets/js/ft-charts.js?v=#{version}" defer></script>\n) if out.include?('class="ft-chart"')
      page = Page.new(site, site.source, url.delete_prefix("/").sub(%r{/[^/]+\z}, ""), "#{url.split('/').last}.md")
      page.content = out
      reads = reads?(text, url.delete_prefix("#{DOCS_ROOT}/"), site.data["docs_sections"])
      seo = ["#{c['title']}: Definition and #{reads ? 'Interpretation' : 'Example'}", "#{c['title']}: Definition", c["title"]].find { |s| s.length <= 60 }
      description = unique_description(c["title"], written_description(site, url, [(" With how to read it and an example in Python." if reads), " With an example in Python."].compact) || description_for(c["description"].to_s), seen_descriptions)
      class_page = site.pages.find { |pg| pg.url == cls[:url] || pg.url == "#{cls[:url]}.html" }
      page.data.merge!(
        "layout"           => "single",
        "title"            => c["title"],
        "seo_title"        => seo,
        "seo_title_suffix" => false,
        "description"      => description,
        "excerpt"          => description,
        "permalink"        => url,
        "classes"          => "wide-sidebar",
        "author_profile"   => false,
        "sidebar"          => sidebar_data(cls[:nav], "Every function has its own page #{examples_phrase(key)}. Pick one below."),
        "redirect_from"    => ["#{url}/"],
        "docs_module"      => cls[:name],
        "docs_module_url"  => cls[:url],
        "docs_concept"     => true,
        "docs_aka"         => Array(c["also_known_as"]),
        "docs_keywords"    => ([c["title"]] + Array(c["also_known_as"])).join(", "),
        "image"            => "/assets/images/projects/FinanceToolkit.jpg",
        "share"            => true,
        "last_modified_at" => changed_at(site, class_page)
      )
      site.pages << page
      GENERATED << page.relative_path
      built << [page, key, c["title"]]
    end
    # a Concepts group at the end of each module's sidebar, A to Z
    concepts.group_by { |_, c| c["module"] }.each do |key, list|
      nav = site.data.dig("navigation", CLASSES[key][:nav]) or next
      children = list.sort_by { |_, c| c["title"] }.map { |id, c| { "title" => c["title"], "url" => urls[id] } }
      nav << { "title" => "Concepts", "children" => children }
    end
  end

  # Terms in a page's text link to their own page, the first time they appear: a
  # metric's name ("Sharpe Ratio"), its abbreviation ("VaR"), a name from its "Also
  # known as" list of two words or more ("expected shortfall"), a function in code
  # (`get_quick_ratio`) and the pinned names and concepts of _data/docs_terms.yml. Formulas, code
  # other than function names, existing links, the "Also known as" line and the
  # page's own names stay as they are. A name shared by several pages links only
  # where one of them is in the same module, or the name is one page's title.
  ACRONYM = /\A[A-Z0-9][A-Za-z0-9\/&'-]*[A-Z][A-Za-z0-9\/&'-]*\z/
  PROTECTED = /\$\$.*?\$\$|`[^`\n]*`|\[[^\]\n]*\]\([^)\n]*\)(?:\{:[^}\n]*\})?|<[^>\n]+>|https?:\/\/\S+|^\*\*Also known as:\*\*[^\n]*$|^\{:[^}\n]*\}$|^#+ [^\n]*$/m

  def link_terms(site, built)
    config = site.data["docs_terms"] || {}
    excluded = Array(config["exclude"]).map(&:downcase).to_set
    local = Array(config["local"]).map(&:downcase).to_set
    index = Hash.new { |h, k| h[k] = [] }      # term (downcased, acronyms as written) => [[url, key, weight]]
    functions = Hash.new { |h, k| h[k] = [] }  # get_quick_ratio => [[url, key]]
    add = lambda do |term, url, key, weight|
      term = term.to_s.strip.sub(/\.\z/, "")
      return if term.length < 3 || excluded.include?(term.downcase)
      acronym = term.match?(ACRONYM) && term.length <= 12
      return unless acronym || term.split.size >= 2 || weight >= 2
      index[acronym ? term : term.downcase] << [url, key, weight]
    end
    built.each do |page, key, title|
      url = page.url.sub(/\.html\z/, "")
      if page.data["docs_concept"]
        # a concept's title wins; its other names beat a metric's other names, not a
        # metric's title ("excess return" stays the Excess Return page)
        ([title] + Array(page.data["docs_aka"])).each_with_index do |name, i|
          next if name.to_s.length < 3 || excluded.include?(name.downcase)
          index[name.match?(ACRONYM) ? name : name.downcase] << [url, key, i.zero? ? 9 : 2.5]
        end
        next
      end
      plain = title.sub(/\s*\([^)]*\)\s*/, " ").strip
      add.call(title, url, key, 3)
      add.call(plain, url, key, 3)
      title.scan(/\(([^)]+)\)/).flatten.each { |abbr| add.call(abbr, url, key, 2) if abbr.match?(ACRONYM) }
      Array(page.data["docs_aka"]).each { |name| add.call(name, url, key, 1) }
      functions[page.data["docs_function"]] << [url, key] if page.data["docs_function"] && !url.include?("--")
    end
    (config["pin"] || {}).merge(config["concepts"] || {}).each do |term, url|
      index[term.match?(ACRONYM) ? term : term.downcase] = [[url, nil, 9]]
    end
    return if index.empty?
    terms = index.keys.sort_by { |t| -t.length }
    words = Regexp.union(terms.reject { |t| t.match?(ACRONYM) && t != t.downcase }.map { |t| /#{Regexp.escape(t).gsub('\\ ', '\s+')}/i })
    acronyms = Regexp.union(terms.select { |t| t.match?(ACRONYM) && t != t.downcase })
    pattern = /(?<![\w-])(?:(#{acronyms.source})|(#{words.source}))(?![\w-])/
    titles = built.to_h { |pg, _, title| [pg.url.sub(/\.html\z/, ""), [title, pg.data["docs_concept"]]] }
    built.each do |page, key, _|
      own_url = page.url.sub(/\.html\z/, "")
      own = ([page.data["title"]] + Array(page.data["docs_aka"])).map(&:downcase).to_set
      done = Set[own_url]
      page.content = page.content.gsub(/<!--terms-->(.*?)<!--\/terms-->/m) do
        text = Regexp.last_match(1)
        pieces = text.split(/(#{PROTECTED.source})/m)
        pieces.each_with_index.map do |piece, i|
          if i.odd?
            name = piece[/\A`(get_\w+|collect_\w+)`\z/, 1]
            target = name && pick_target(functions[name].map { |u, k| [u, k, 1] }, key)
            next piece unless target && !done.include?(target)
            done << target
            next "[#{piece}](#{target})"
          end
          piece.gsub(pattern) do
            match = Regexp.last_match(0)
            next match if own.include?(match.downcase)
            term = Regexp.last_match(1) ? match : match.downcase.gsub(/\s+/, " ")
            candidates = index[term]
            candidates = candidates.select { |_, k, _| k == key } if local.include?(term.downcase)
            target = pick_target(candidates, key)
            next match if target.nil? || done.include?(target)
            done << target
            "[#{match}](#{target})"
          end
        end.join
      end
      add_text_links_to_related(page, (done - [own_url]).to_a, titles)
    end
  end

  # Everything the text links to is also in the page's Related list, in the order the
  # text mentions it and before the neighbours from the sidebar; concepts carry their
  # own colour, and with any concept in it the heading is "Related Concepts and Metrics".
  RELATED = /^## ([^\n]+)\n\n<div class="ft-module-switcher docs-related">\n(.*?)\n<\/div>\n/m

  def add_text_links_to_related(page, targets, titles)
    pills = targets.filter_map do |url|
      title, concept = titles[url]
      next unless title
      %(<a href="#{url}" class="ft-module-pill#{concept ? ' ft-module-pill--concept' : ''}">#{CGI.escapeHTML(title)}</a>)
    end
    return if pills.empty?
    if (m = page.content.match(RELATED))
      heading, list = m[1], m[2]
      existing = list.scan(/href="([^"]+)"/).flatten
      fresh = pills.reject { |pl| existing.include?(pl[/href="([^"]+)"/, 1]) }
      all = fresh + list.split("\n").map(&:strip).reject(&:empty?)
      heading = "Related Concepts and Metrics" if all.any? { |pl| pl.include?("--concept") }
      page.content = page.content.sub(RELATED) { "## #{heading}\n\n<div class=\"ft-module-switcher docs-related\">\n  #{all.join("\n  ")}\n</div>\n" }
    else
      heading = pills.any? { |pl| pl.include?("--concept") } ? "Related Concepts and Metrics" : "Related Metrics"
      block = "## #{heading}\n\n<div class=\"ft-module-switcher docs-related\">\n  #{pills.join("\n  ")}\n</div>\n\n"
      at = page.content.index(/^<script /)
      page.content = at ? page.content.insert(at, block) : page.content + "\n\n" + block
    end
  end

  # the page a term names: the only one, one in the same module, or the one whose title it is
  def pick_target(candidates, key)
    urls = candidates.map(&:first).uniq
    return nil if urls.empty?
    return urls.first if urls.size == 1
    concept = candidates.select { |_, _, w| w >= 9 }.map(&:first).uniq
    return concept.first if concept.size == 1
    same = candidates.select { |_, k, _| k == key }.map(&:first).uniq
    return same.first if same.size == 1
    best = candidates.max_by { |_, _, w| w }
    top = candidates.select { |_, _, w| w == best[2] }.map(&:first).uniq
    top.size == 1 ? top.first : nil
  end

  # A few names exist in two classes (Historical Data in Toolkit and
  # Portfolio, Press Releases in Toolkit and Discovery). The Toolkit version
  # keeps the plain title, the others get their class in brackets so every
  # page has its own title in search results.
  def distinct_titles(built)
    built.group_by { |page, _, _| page.data["seo_title"] }.each_value do |same|
      next if same.size < 2
      keep = same.find { |_, key, _| key == "toolkit" } || same.first
      (same - [keep]).each do |page, key, title|
        page.data["seo_title"] = seo_title_for("#{title} (#{CLASSES[key][:name]})", key, page.data["docs_formula"], page.data["docs_function"], page.data["docs_reads"])
      end
    end
  end

  # every sidebar entry that pointed at a function (or, on the Toolkit page, a
  # class section) now points at its own page; collect_ entries are dropped,
  # or become a plain heading when they have children (First-Order Greeks)
  def rewrite_navigation(site)
    walk = lambda do |items|
      return unless items.is_a?(Array)
      items.reject! do |item|
        next false unless item.is_a?(Hash)
        url = item["url"].to_s.sub(/#(.*)\z/) { "##{Regexp.last_match(1).downcase}" }
        if RETIRED.include?(url)
          next true unless item["children"]
          item.delete("url")
        elsif (mapped = URL_MAP[url])
          item["url"] = mapped
        end
        walk.call(item["children"]) if item["children"]
        walk.call(item["variants"]) if item["variants"]
        false
      end
    end
    Array(site.data["navigation"]&.values).each { |nav| nest_variants(nav); walk.call(nav) }
  end

  # a method page ("get_sharpe_ratio--smart") moves under its function's entry as
  # "variants", which the sidebar folds away behind the function's own link
  def nest_variants(items)
    return unless items.is_a?(Array)
    items.each { |item| nest_variants(item["children"]) if item.is_a?(Hash) }
    bases = {}
    items.each { |item| bases[$1] = item if item.is_a?(Hash) && item["url"].to_s =~ /#(\w+)\z/ }
    items.reject! do |item|
      next false unless item.is_a?(Hash) && item["url"].to_s =~ /#(\w+)--[\w-]+\z/
      base = bases[$1] or next false
      (base["variants"] ||= []) << item
      true
    end
  end

  # links in page content that still point at an anchor on a class page
  # (/projects/financetoolkit/docs/performance#get_sharpe_ratio) go straight
  # to the new page
  LINK = %r{href="((?:https?://(?:www\.)?jeroenbouma\.com)?(/projects/financetoolkit/docs(?:/[a-z]+)?)#(\w+))"}i

  def rewrite_links(doc)
    return if URL_MAP.empty? || doc.output_ext != ".html" || doc.output.nil?
    doc.output = doc.output.gsub(LINK) do
      target = URL_MAP["#{Regexp.last_match(2)}##{Regexp.last_match(3).downcase}"]
      target ? %(href="#{target}") : Regexp.last_match(0)
    end
  end

  class Generator < Jekyll::Generator
    safe true
    # before jekyll-redirect-from (normal) and jekyll-sitemap (lowest), so the
    # trailing-slash redirects and the sitemap entries include these pages
    priority :high

    def generate(site)
      GENERATED.clear
      URL_MAP.clear
      RETIRED.clear
      DocsMetricPages.generate(site)
    end
  end
end

Jekyll::Hooks.register [:pages, :documents], :post_render do |doc|
  DocsMetricPages.rewrite_links(doc)
end
