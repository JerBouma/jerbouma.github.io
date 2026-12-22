---
title: "Equity Research for Family Offices with the FMP MCP Server"
seo_title: "Equity Research for Family Offices with AI"
date: 2026-07-23
last_modified_at: 2026-12-22
permalink: /articles/equity-research-family-offices-fmp-mcp
excerpt: "On July 17, 2026, Axon closed at $510.28, the average analyst price target was $658.56 and a DCF said $94.30. A full diligence pass for a concentrated portfolio, from returns to insider sales and 13F flows, run question by question through the FMP MCP server."
description: "How family offices can run equity research diligence, from financial health to insider activity and ownership, with the FMP MCP server in Claude Desktop."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [MCP Server, Fundamental Analysis]
share: true
standfirst: "A concentrated portfolio needs a full diligence file on every name, often without a research desk. I ran Axon through one, question by question, to see how much of it an MCP server can build."
key_points:
  - "Six questions to the FMP MCP server cover returns, analyst estimates, a DCF, the latest earnings call, insider transactions and 13F flows, with nothing to install and a free tier of 250 requests a day."
  - "Adding the Finance Toolkit MCP server on the same API key turns those raw pulls into computed ratios, with one question running eight tools across seven areas of Axon's health."
  - "The answers are snapshots, and the template DCF put Axon at $94.30 against a share price of $510.28 on July 17, 2026, so it can't price the growth on its own."
cover:
  image: /assets/images/articles/equity-research-family-offices-fmp-mcp/cover.jpg
  alt: "A sixteenth-century moneychanger and his wife at a table with coins and an open account book, checking the figures."
  credit: "The Tax Collector and His Wife, 1538, Marinus van Reymerswaele, public domain"
  link: "https://commons.wikimedia.org/wiki/File:Marinus_van_Reymerswaele_-_A_Moneychanger_and_His_Wife.jpg"
  creator: "Marinus van Reymerswaele"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
updates:
  - date: 2026-11-19
    note: "Recalculated Axon's ROIC with the Finance Toolkit's current definition (after-tax operating income over equity and debt): −1.4% in 2025 instead of 2.8%."
---

On July 17, 2026, Axon Enterprise closed at $510.28. The analysts covering it put their average price target at $658.56, and a standard levered discounted cash flow (DCF) model, which values a company on the cash it is expected to produce after debt payments, put the shares at $94.30. The highest of those prices is seven times the lowest. The company's return on invested capital (ROIC) for 2025 was also negative, and each of these numbers comes from a different part of the diligence file.

A family office (a firm that manages one family's wealth) running $150 million usually doesn't have a five-person research desk to build that file, and neither does a small fund with eight names in the book. However, the diligence still has to be done, if anything more carefully, because in a concentrated portfolio (one with few holdings) every position carries real weight and there's no long tail of other holdings to average out a mistake. The FMP MCP server takes over the mechanical part, which is pulling statements, estimates, insider filings and institutional flow. An MCP server lets an AI assistant fetch data from a service, so you do this by asking questions in Claude Desktop. The judgment stays with the analyst. The usual alternative is a data terminal subscription, which still needs someone to operate it.

Below I walk through an equity research pass on Axon Enterprise (AXON), the maker of Tasers and body cameras for law enforcement, question by question. Every answer shown is what the server returned on July 17, 2026. The Finance Toolkit dashboard at the end uses prices up to the same day.

**For more information on the FMP MCP server, see [FMP's documentation](https://site.financialmodelingprep.com/developer/docs/mcp-server){:target="_blank"}. To see what can be added on top of FMP, have a look at the [Finance Toolkit MCP server](/projects/financetoolkit/mcp).**

## Setting Things Up

The FMP MCP server connects to Claude Desktop as a remote connector, so there is nothing to install locally. Under Settings, then Connectors, then Add custom connector, the URL follows this pattern:

```
https://financialmodelingprep.com/mcp?apikey=FINANCIAL_MODELING_PREP_KEY
```

Paste that in with your key, give it a name, and Claude has direct access to FMP's statements, analyst data, insider filings and institutional ownership records for the rest of the session.

Get an API key at [jeroenbouma.com/fmp](/fmp){:target="_blank"}. The free tier covers 250 requests a day, which is plenty to run everything below.

## Financial Health: Returns Fell While the Multiple Doubled

Axon's returns on capital fell while its valuation multiple doubled. FMP's key metrics bundle return on equity, return on invested capital and EV/EBITDA into a single answer, where you would normally pull three statements and build the ratios by hand. ROE is profit relative to shareholders' equity, ROIC is profit relative to equity and debt together, and EV/EBITDA is the value of the whole company relative to its operating earnings before depreciation and amortisation.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Pull Axon Enterprise's (AXON) key financial metrics for the last five fiscal years and show me how ROE, ROIC, and EV/EBITDA have moved.<span class="ca-q__tool">FMP MCP · key metrics</span></p></div>
<div class="mcp-show__meta"><span><b>5</b> fiscal years</span><span><b>3</b> ratios and the statements behind them</span></div>
<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="axon-fmp-metrics" src="/assets/data/article-charts.json" label="Axon's ROE, ROIC, EV/EBITDA, revenue and EBITDA, fiscal 2021 to 2025" %}</div>
</div>
<div class="ca-nums"><span><b>6.0% → −1.1%</b>ROIC, 2023 to 2025</span><span><b>105.1x → 236.1x</b>EV/EBITDA, 2023 to 2025</span><span><b>$2.78B</b>revenue 2025, from $0.86B in 2021</span></div>
</div>

ROIC peaked in 2023 at 6.0% and has since gone negative, while the EV/EBITDA multiple more than doubled over the same stretch, to 236.1 by 2025 (the 2021 multiple is negative because EBITDA was a loss that year). Revenue more than tripled in four years, but EBITDA fell from $437 million in 2024 to $196 million in 2025. **The multiple is rising while the returns behind it fall**, which is something to look at before deciding how large a position to take.

## Analyst Estimates: Agreement on Revenue, Not on Margins

A small fund without its own research team can still use the consensus, the average of analysts' forecasts, as long as it doesn't treat it as a target to chase. The spread between analysts is usually more useful than the average.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show me the current analyst price target range and consensus for AXON, plus 2026 through 2028 revenue and EPS estimates.<span class="ca-q__tool">FMP MCP · price targets, analyst estimates</span></p></div>
<div class="mcp-show__meta"><span><b>21</b> ratings: 17 buy, 4 hold, 0 sell</span><span><b>3</b> years of estimates</span></div>
<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="axon-fmp-targets" src="/assets/data/article-charts.json" label="Axon's analyst price targets against its share price on July 17, 2026" %}</div>
</div>
<div class="mcp-show__result" markdown="1">

| Fiscal year | Revenue | Growth | Adjusted EPS | Growth | Analysts |
|-------------|--------:|-------:|-------------:|-------:|---------:|
| 2026E | $3.66B | +32% | $7.69 | +22% | ~13 |
| 2027E | $4.73B | +29% | $10.64 | +38% | ~14 |
| 2028E | $6.08B | +29% | $13.89 | +31% | ~10 |

</div>
<div class="ca-nums"><span><b>$658.56</b>average target, +29%</span><span><b>$440 to $820</b>target range</span><span><b>$510.28</b>share price</span></div>
</div>

Against the share price of $510.28 that day, the average target of $658.56 implies roughly 29% upside. The estimates further out tell me more than that average does. By 2028, the analysts covering AXON put net income anywhere from $573 million to $1.81 billion, a range wider than the company's entire 2025 net income of $124.9 million. **They agree on the revenue trajectory and disagree sharply on what margins will be left three years out**.

## A DCF That Can't Price the Growth

A DCF is useful as a pressure test, because it shows whether the current price only makes sense under aggressive assumptions or also holds up under conservative ones. That matters more when a fund holds six positions than when it holds three hundred, since the rest of the portfolio won't make up for being wrong on one name.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Run a levered discounted cash flow valuation on AXON and compare it to the current share price.<span class="ca-q__tool">FMP MCP · levered DCF</span></p></div>
<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="axon-fmp-dcf" src="/assets/data/article-charts.json" label="Axon's levered DCF value against its share price on July 17, 2026" %}</div>
</div>
<div class="ca-nums"><span><b>$94.30</b>levered DCF value</span><span><b>$510.28</b>share price</span><span><b>5.4x</b>price over model value</span></div>
</div>

The model values the shares at $94.30 against a price of $510.28, so they trade at 5.4 times the model's value. A DCF can value revenue that compounds at 30% or more if it is given a separate high-growth stage. FMP's template runs on its own default assumptions, however, so the whole bull case (the argument for buying) for AXON rests on assumptions you have to make yourself. Running the model leaves the valuation question open, but you do know how much of the investment case comes down to judgment before you write the position up.

## What Management Said: "We Passed the Inflection Point"

Ratios describe what already happened. For what management believes is coming, the earnings call is often the only source, and tracking how the language shifts from quarter to quarter is useful for a team that can't sit in on every call live.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Pull the transcript from AXON's most recent earnings call and tell me what the CEO said about growth.<span class="ca-q__tool">FMP MCP · earnings call transcript</span></p></div>
<div class="mcp-show__meta"><span><b>Q1 2026</b> earnings call</span><span><b>May 6</b> 2026</span></div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-quote-left" aria-hidden="true"></i> CEO Patrick Smith</p><p>"I'm more convinced than ever that we're building something the world genuinely needs. [...] Today, I think we passed the inflection point."</p></div>
<div class="mcp-show__result" markdown="1">

| Q1 2026 | Result | Year on year |
|---------|-------:|-------------:|
| Revenue | $807M | +34%, the ninth quarter in a row above 30% |
| Full-year revenue guidance | raised | to 30% to 32% growth |
| AI bookings | | +140% |
| AI product revenue | | +700%, from a small base |
| Dedrone (counter-drone) revenue | | +300%, bookings +500% |
| International revenue | 20% of total | +100% |
| Annual recurring revenue | $1.5B | +35% |
| Net revenue retention | 125% | |
| Future contracted bookings | $14.3B | +44% |

</div>
</div>

Claude pulls the full transcript of the call on May 6, 2026, and picks out the main line along with the numbers management used to back it. "Passed the inflection point" is a phrase I would compare with what the same person said the quarter before and the quarter after. Doing that by hand across a dozen transcripts takes far more than two minutes, so it is a good step to automate.

## Insider Sales: Routine, Not a Signal

Selling by insiders, such as executives and directors, is often read as a bad sign by reflex, although much of it is small and scheduled in advance. What you want to know is whether the sales are routine or change the picture.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show me the most recent insider transactions for AXON, including who traded, how much, and at what price.<span class="ca-q__tool">FMP MCP · insider trading</span></p></div>
<div class="mcp-show__meta"><span><b>10</b> transactions, May 22 to July 8, 2026</span><span><b>8</b> sales, <b>2</b> grants</span></div>
<div class="mcp-show__result" markdown="1">

| Date | Insider | Role | Type | Shares | Price | Value |
|------|---------|------|------|-------:|------:|------:|
| Jul 8, 2026 | Leon Kant | Director (new) | Grant | 600 | $0 | |
| Jul 8, 2026 | Vivek Mohindra | Director (new) | Grant | 600 | $0 | |
| Jul 7, 2026 | Patrick W. Smith | CEO | Sale | ~20,000 | ~$640 ($627 to $663) | ~$12.8M |
| Jun 5, 2026 | Joshua Isner | President | Sale | 4,590 | ~$493 average | ~$2.3M |
| Jun 4, 2026 | Patrick W. Smith | CEO | Sale | 20,000 | $500 | $10.0M |
| Jun 4, 2026 | Cameron Brooks | Chief Revenue Officer | Sale | 1,242 | $500 | $0.6M |
| Jun 4, 2026 | Elizabeth Coughlin | Chief Human Officer | Sale | 1,554 | $485 | $0.8M |
| Jun 1, 2026 | Jeri Williams | Director | Sale | 629 | ~$470 average | ~$0.3M |
| Jun 1, 2026 | Caitlin Kalinowski | Director | Sale | 564 | ~$479 average | ~$0.3M |
| May 22, 2026 | Isaiah Fields | Chief Legal Officer | Sale | 2,000 | $400 | $0.8M |

</div>
</div>

The transactions that come back show Patrick Smith selling in two blocks of about 20,000 shares a month apart, other executives and directors selling smaller amounts between late May and early June, and two newly appointed directors receiving stock awards of 600 shares each. My reading is that none of it signals a view on the shares, since the pattern fits scheduled 10b5-1 trading plans, which executives set up in advance so their sales run on a timetable.

## Institutional Flow: Fewer Holders, Same Ownership

Before taking a meaningful position, it helps to know whether a fund is early or late compared with large institutions. Their holdings show up in 13F filings, the quarterly reports of large US investment managers. A stock where their ownership just climbed from 80% to 83% of the float (the shares free to trade) in one quarter is in a different position from one where the same institutions are selling out.

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show me institutional ownership trends for AXON from the latest 13F filings, including how many holders opened new positions versus closed them.<span class="ca-q__tool">FMP MCP · institutional ownership</span></p></div>
<div class="mcp-show__meta"><span><b>4</b> quarters of 13F filings</span><span>latest for the quarter ending <b>March 31</b> 2026</span></div>
<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="axon-fmp-13f" src="/assets/data/article-charts.json" label="Axon's institutional holders, positions opened and closed, and share of the float held" %}</div>
</div>
<div class="ca-nums"><span><b>1,250 → 1,101</b>institutional holders</span><span><b>+142 → −95</b>positions opened minus closed</span><span><b>82.7% → 83.3%</b>share of the float held</span></div>
</div>

The result is quite mixed. Total institutional holders slipped from 1,250 in Q2 2025 to 1,101 by Q1 2026, and the balance between new positions opened and positions closed has flipped. It went from a net of +142 in Q2 2025 to -95 in the latest filing. Ownership of the float has held up, at 83.3% against 82.7% in Q2 2025, which means existing holders are largely staying put even as fewer new funds step in and more sell out. I read that as interest cooling off, with no sign of a rush for the exit. Keep in mind that 13F counts for the latest quarter still move as late filings come in.

## Where FMP Stops and the Finance Toolkit MCP Picks Up

Everything above comes straight out of FMP's raw endpoints, and for pulling a specific number, filing or quarter, that's the right tool. FMP does less of the next step, which is to combine those raw numbers into the calculated measures an analyst would also like to see. Examples are a Piotroski score (a checklist of financial strength), a Sharpe ratio (return per unit of risk) against a benchmark, a five-factor Fama-French regression (which links returns to five common drivers) and a DuPont breakdown of what drives ROE.

The [Finance Toolkit MCP](/projects/financetoolkit/mcp) extends FMP's endpoints in that direction. It's built directly on top of FMP's data, using the same API key, so there's no second account or separate integration to manage, and [connecting Claude to the Finance Toolkit MCP server](/articles/connect-claude-to-financial-data) takes about a minute. Asked for a health check across seven areas, it works through each of them in turn:

<div class="mcp-show">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Explore the areas of efficiency, liquidity, profitability, solvency, valuation, performance and risk for AXON. How healthy is the company?</p></div>
<div class="mcp-show__meta"><span><b>8</b> tools</span><span><b>5</b> fiscal years</span><span>prices up to <b>July 17</b> 2026</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> The steps behind the answer</summary><ol><li><code>liquidity</code><span>Current ratio and quick ratio, fiscal 2021 to 2025</span></li><li><code>solvency</code><span>Debt to equity</span></li><li><code>efficiency</code><span>Asset turnover and cash conversion cycle</span></li><li><code>profitability</code><span>Gross margin, operating margin, return on equity and return on invested capital</span></li><li><code>valuation</code><span>EV/sales, price-to-book and free cash flow yield</span></li><li><code>performance</code><span>Total return and beta per year against the S&amp;P 500 (SPY)</span></li><li><code>volatility_models</code><span>Volatility per year since January 2021</span></li><li><code>risk</code><span>Maximum drawdown since January 2021</span></li><li><code>market_data</code><span>Cash flow statement: stock-based compensation</span></li></ol></details>
<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="axon-ft-profit" src="/assets/data/article-charts.json" label="Axon's margins, return on equity and ROIC, fiscal 2021 to 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="axon-ft-balance" src="/assets/data/article-charts.json" label="Axon's current ratio, quick ratio and debt to equity, fiscal 2021 to 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="axon-ft-valuation" src="/assets/data/article-charts.json" label="Axon's EV/sales and price-to-book, fiscal 2021 to 2025" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="axon-ft-returns" src="/assets/data/article-charts.json" label="Axon's total return per year against the S&P 500" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-lightbulb" aria-hidden="true"></i> What the data shows</p><p>Axon is a healthy business and a risky stock. The balance sheet is strong, as a current ratio of 2.53, a quick ratio of 1.81 and debt to equity of 0.59 leave no sign of distress, and the cash conversion cycle shortened from 194 days in 2021 to 163 in 2025. The income statement is thin, with a gross margin near 60% but an operating margin of −2.2%, a return on equity of 4.5% and an ROIC of −1.4% in 2025, weighed down by $634 million of stock-based compensation, 23% of revenue. The shares are priced for growth, at 20.7 times sales and 17.5 times book with a free cash flow yield of 0.13%, and their returns vary a lot from year to year, with a 130.1% gain in 2024, then −4.5% in 2025 and −10.2% in 2026 up to July 17, while the S&amp;P 500 rose 17.8% and 9.6%.</p></div>
<div class="ca-nums"><span><b>52.9%</b>volatility 2025, S&amp;P 500 19.5%</span><span><b>−60.3%</b>maximum drawdown since 2021</span><span><b>1.08</b>beta 2025</span></div>
</div>

The two work together easily. If you ask for a ratio the Finance Toolkit computes, the Toolkit pulls the underlying statements from FMP, runs the calculation and returns the answer in the same conversation, with the same connector setup. Each number maps to a documented method in the [Finance Toolkit documentation](/projects/financetoolkit/docs), so an analyst can check how it was calculated.

## What This Means for a Small Team

The file on Axon now shows a company that grows revenue above 30% a year and has a strong balance sheet, while its income statement under GAAP, the US accounting rules, showed no operating profit in 2025. The valuation needs that growth to continue for years. Insiders are selling on schedule, and institutions are holding their positions without adding to them. This is the groundwork for a decision, put together in an afternoon where it would otherwise take a week, and it isn't investment advice.

The FMP answers are snapshots: estimates, price targets and 13F counts change from week to week, and what's shown here is what the server returned on July 17, 2026. A template DCF can't value a company like this, and consensus can't tell you which analyst is right about margins, so those two questions stay with the analyst. For a family office or small fund already running the prompts above, adding the Finance Toolkit MCP as a second connector puts computed analysis on top of the raw data pulls, and a two-person team doesn't have to do the data engineering for it.

> **Try this with the Finance Toolkit MCP:** *"For AXON, compare the gross margin, operating margin and ROIC since 2021 with its EV/sales, and show its yearly return and maximum drawdown against the S&P 500. Is the valuation supported by the profitability?"*

{% include ft-charts-script.html %}
