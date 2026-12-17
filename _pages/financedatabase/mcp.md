---
permalink: /projects/financedatabase/mcp
title: Finance Database MCP Server
seo_title: "Finance Database MCP Server: Find Stocks and ETFs with AI"
seo_title_suffix: false
excerpt: "Connect Claude, ChatGPT, Cursor, VS Code or any other MCP client to the Finance Database, hosted or on your own machine, and find equities, ETFs, indices, currencies and cryptocurrencies in plain English."
description: "Open-source MCP server for the Finance Database: find 300,000+ stocks, ETFs and indices by sector, country or issuer in Claude, ChatGPT or Cursor."
classes: wide-sidebar
author_profile: false
layout: single
last_modified_at: 2026-10-12
redirect_from:
  - /projects/financedatabase/mcp/architecture
  - /projects/financedatabase/mcp-architecture
sidebar:
  nav: "financedatabase-mcp"
  connect:
    title: Add it to your assistant
    items:
      - { name: ChatGPT, logo: openai, url: "#remote-chatgpt" }
      - { name: Claude, logo: claude, url: "#remote-claude-ai" }
      - { name: Gemini, logo: gemini, url: "#remote-gemini" }
  cta:
    - label: See It in Action
      note: Example chats
      url: /projects/mcp-chat?server=fd
      icon: fas fa-comments
      color: "#0284c7"
    - label: Database Explorer
      note: Search all 300,000+ symbols
      url: /projects/financedatabase/explorer
      icon: fas fa-magnifying-glass
      color: "#d67f05"
image: /assets/images/projects/FinanceDatabaseMCP.jpg
---

<div class="page-header-action"><a href="/projects/mcp-chat?server=fd"><i class="fas fa-comments"></i> See It in Action</a><a href="/projects/financedatabase/explorer"><i class="fas fa-magnifying-glass"></i> Database Explorer</a><a href="https://github.com/JerBouma/FinanceDatabase#mcp-server" target="_blank" rel="noopener"><i class="fab fa-github"></i> View on GitHub</a></div>

<div class="ft-hero ft-hero--compact">
  <div class="mcp-video-wrapper ft-hero__video">
    <video class="mcp-demo-video" autoplay muted playsinline controls preload="auto" width="1920" height="1080"
           poster="/assets/images/projects/financedatabase-mcp-launch.jpg"
           aria-label="The Finance Database MCP server answering plain-language questions: which Japanese semiconductor companies are listed, where ASML trades and which Bitcoin pairs exist. Works with Claude, Copilot, Cursor and any other MCP client.">
      <source src="/assets/video/financedatabase-mcp-launch.mp4" type="video/mp4">
    </video>
  </div>
  <div class="mcp-facts ft-hero__facts">
    <div class="mcp-fact"><strong>300,000+</strong><span>symbols across five asset classes</span></div>
    <div class="mcp-fact"><strong>No API key</strong><span>no account, no sign-in</span></div>
    <div class="mcp-fact"><strong>Free</strong><span>hosted, or run locally; MIT-licensed</span></div>
    <div class="mcp-fact"><strong>Any client</strong><span>Claude, ChatGPT, Copilot, Cursor and more</span></div>
  </div>
</div>

Ask an AI assistant for every large European semiconductor company and you will usually get a list. Whether it is complete depends on what the model remembers, and the tickers it gives may be the US over-the-counter lines rather than the shares on Euronext or Xetra. Ask for the bond ETFs of an issuer and you get the famous ones, not all of them.

The Finance Database MCP server gives the assistant the database instead of its memory. It is an open-source [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) server that connects Claude, ChatGPT, GitHub Copilot, Cursor, Gemini and other assistants to the [Finance Database](/projects/financedatabase): 300,000+ equities, ETFs, indices, currencies and cryptocurrencies, each categorized by sector, industry, country, exchange, market cap, issuer or category. Ask in plain English and the assistant filters the database on your behalf.

## Why the Finance Database MCP

Language models are good at reasoning about companies and poor at listing them. A list from memory misses smaller names, mixes up share classes and listings, and stops at whatever the training data happened to contain. A web search finds articles about companies, not a complete universe you can filter.

### The Model Remembers, the Database Lists

<div class="mcp-compare">
<table>
<thead><tr><th><span class="visually-hidden">Aspect</span></th><th>The model's memory</th><th>Finance Database MCP</th></tr></thead>
<tbody>
<tr><th scope="row">Where the list comes from</th><td data-label="The model's memory">Whatever the model remembers</td><td data-label="Finance Database MCP">300,000+ categorized symbols</td></tr>
<tr><th scope="row">Completeness</th><td data-label="The model's memory">The well-known names</td><td data-label="Finance Database MCP">Every match, with the total count</td></tr>
<tr><th scope="row">Tickers</th><td data-label="The model's memory">Often one listing, not always the right one</td><td data-label="Finance Database MCP">Every listing, with exchange and currency</td></tr>
<tr><th scope="row">Identifiers</th><td data-label="The model's memory">Guessed</td><td data-label="Finance Database MCP">Search by ISIN, CUSIP or FIGI</td></tr>
<tr><th scope="row">Same question, two chats</th><td data-label="The model's memory">Two different lists</td><td data-label="Finance Database MCP">The same list</td></tr>
</tbody>
</table>
</div>

The Finance Database holds classifications, not prices or financial statements. That makes it the natural first step of an analysis: find the universe here, then pass the tickers to the [Finance Toolkit MCP server](/projects/financetoolkit/mcp) for their financial statements, ratios, valuation and risk.

### 300,000+ Symbols, From Equities to Crypto

You never have to name a tool or a filter value: ask in plain English and the assistant looks up the valid options and picks the right tool. A few examples of what that covers:

<div class="mcp-uses">
  <div class="mcp-use"><i class="fas fa-building" aria-hidden="true"></i><h3>Screen companies</h3><p>"Which Dutch technology companies are Large or Mega Cap?"</p><span>equities by country, sector, industry, exchange and market cap</span></div>
  <div class="mcp-use"><i class="fas fa-fingerprint" aria-hidden="true"></i><h3>Find a symbol</h3><p>"Which ticker belongs to ISIN US0378331005, and where is it listed?"</p><span>search by ticker, name, ISIN, CUSIP or FIGI</span></div>
  <div class="mcp-use"><i class="fas fa-layer-group" aria-hidden="true"></i><h3>ETFs</h3><p>"What bond ETFs does Vanguard list in the US?"</p><span>by category, issuer, currency and exchange</span></div>
  <div class="mcp-use"><i class="fas fa-earth-europe" aria-hidden="true"></i><h3>Listings and exchanges</h3><p>"On which European exchanges do the large chipmakers trade?"</p><span>exchanges, market identifier codes, primary listings</span></div>
  <div class="mcp-use"><i class="fas fa-chart-area" aria-hidden="true"></i><h3>Indices, currencies and crypto</h3><p>"Which currency pairs quote against the Swiss franc?"</p><span>indices, currency pairs and cryptocurrencies</span></div>
  <div class="mcp-use"><i class="fas fa-list-ul" aria-hidden="true"></i><h3>Explore the categories</h3><p>"Which industries are there in the Health Care sector?"</p><span>every valid value of a filter, narrowed by other filters</span></div>
</div>

The [example conversations](#four-questions-answered) below show what that looks like for four questions, with the real results. The [Playground](/projects/mcp-chat?server=fd) has more of them, with the answers the server gave, so you can see what comes back before you set anything up.

### Four Questions, Answered

Four questions of the kind an analyst or portfolio manager would ask, each answered through the server's tools. Every result below is the server's real output on 2026-10-12, cut down where noted. The database is updated every week, so the counts move over time.

<div class="ca-nav ca-nav--4">
  <a href="#ex-semiconductors"><i class="fas fa-microchip" aria-hidden="true"></i>Europe's large chipmakers</a>
  <a href="#ex-isin"><i class="fas fa-fingerprint" aria-hidden="true"></i>One ISIN, many listings</a>
  <a href="#ex-vanguard"><i class="fas fa-layer-group" aria-hidden="true"></i>Vanguard's bond ETFs</a>
  <a href="#ex-dutch-tech"><i class="fas fa-microchip" aria-hidden="true"></i>Large Dutch tech</a>
</div>

<div class="mcp-show" id="ex-semiconductors" markdown="1">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which large European semiconductor companies are there, and on which European exchanges do they trade?</p></div>
<div class="mcp-show__meta"><span><b>2</b> tool calls</span><span><b>14</b> countries</span><span><b>18</b> listings found</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What the assistant looked up</summary><ol><li><code>show_options</code><span>The exchanges where large European chipmakers are listed: 23, from Amsterdam and Xetra to US over-the-counter markets</span></li><li><code>equities</code><span>Semiconductors &amp; Chip Equipment, Large and Mega Cap, headquartered in 14 European countries, listed on 13 European exchanges</span></li></ol></details>

<div class="mcp-show__result" markdown="1">

| Company | Headquarters | Market cap | European listings |
|:---|:---|:---|:---|
| ASML Holding | Netherlands | Mega Cap | ASML.AS, ASME.DE, ASMF.DE, ASML.MI, ASML.VI |
| ASM International | Netherlands | Large Cap | ASM.AS |
| BE Semiconductor Industries | Netherlands | Large Cap | BESI.AS |
| Infineon Technologies | Germany | Large Cap | IFX.DE, IFX.SW, IFX.VI |
| NXP Semiconductors | Netherlands | Large Cap | VNX.DE, NXPI.VI, 0EDE.L |
| STMicroelectronics | Switzerland | Large Cap | STMPA.PA, STMMI.MI, SGM.DE, STMI.VI |
| Technoprobe | Italy | Large Cap | TPRO.MI |

</div>

<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> The answer</p><p>Seven companies, and four of them are Dutch: ASML, ASM International, BE Semiconductor Industries and NXP. ASML is the only Mega Cap and trades on five European venues, from Amsterdam (ASML.AS, its home listing) to Xetra, Milan and Vienna. Without the exchange filter the same search also returns US listings such as ASML and NXPI on Nasdaq and over-the-counter lines such as IFNNY, which is why the assistant first checked where these companies trade.</p></div>
<div class="ca-nums"><span><b>7</b>large European chipmakers</span><span><b>18</b>listings on European exchanges</span><span><b>5</b>European venues for ASML</span></div>
</div>

<div class="mcp-show" id="ex-isin" markdown="1">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which ticker belongs to ISIN US0378331005, and where else does it trade?</p></div>
<div class="mcp-show__meta"><span><b>1</b> tool call</span><span><b>19</b> listings</span><span><b>6</b> currencies</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What the assistant looked up</summary><ol><li><code>search_instruments</code><span>The ISIN across all asset classes at once: 19 matches, all equities</span></li></ol></details>

<div class="mcp-show__result" markdown="1">

| Market | Listings | Currency |
|:---|:---|:---|
| United States (Nasdaq) | AAPL | USD |
| Germany (8 exchanges, including Xetra and Frankfurt) | APC.DE, APC.F, APC.BE, APC.DU, APC.HM, APC.HA, APC.MU, APC.SG | EUR |
| Argentina (Buenos Aires) | AAPL.BA, AAPLB.BA, AAPLC.BA, AAPLD.BA | ARS, USD |
| Chile (Santiago) | AAPL.SN, AAPLCL.SN | USD, CLP |
| Brazil (B3) | AAPL34.SA | BRL |
| Mexico, Italy, Austria | AAPL.MX, AAPL.MI, AAPL.VI | MXN, EUR |

</div>

<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> The answer</p><p>US0378331005 is Apple Inc., ticker AAPL on Nasdaq. The same share trades on 15 exchanges in 6 currencies: eight German exchanges in euros, four lines in Buenos Aires, two in Santiago, a depositary receipt in São Paulo, and Mexico, Milan and Vienna. The ISIN identifies the security; the ticker you use depends on where and in which currency you want to trade it.</p></div>
<div class="ca-nums"><span><b>19</b>listings of one ISIN</span><span><b>15</b>exchanges</span><span><b>8</b>of them in Germany</span></div>
</div>

<div class="mcp-show" id="ex-vanguard" markdown="1">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which bond ETFs does Vanguard list in the US, by category?</p></div>
<div class="mcp-show__meta"><span><b>2</b> tool calls</span><span><b>10</b> categories checked</span><span><b>35</b> ETFs</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What the assistant looked up</summary><ol><li><code>show_options</code><span>The categories of Vanguard's Fixed Income ETFs: 10, from Corporate Bonds to Treasury Bonds</span></li><li><code>etfs</code><span>Vanguard, Fixed Income, listed on NYSE Arca, Nasdaq and the NYSE</span></li></ol></details>

<div class="mcp-show__result" markdown="1">

| Category | ETFs | Examples |
|:---|---:|:---|
| Corporate Bonds | 15 | VCSH, VCIT, VCLT, VTC, and ten target maturity ETFs for 2027 to 2036 |
| Investment Grade Bonds | 7 | BND, BNDX, BNDW, BIV, BLV, VCRB, VMBS |
| Treasury Bonds | 5 | VGSH, VGIT, VGLT, EDV, VTG |
| Blend | 2 | BNDP, VPLS |
| Municipal Bonds | 2 | VTEB, VTES |
| Inflation-Protected Securities | 2 | VTIP, VTP |
| Government Bonds | 1 | VGVT |
| Emerging Markets | 1 | VWOB |

</div>

<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> The answer</p><p>Vanguard lists 35 bond ETFs on US exchanges. Corporate bonds make up the largest group, 15, and ten of those are the target maturity ETFs that each hold bonds maturing in one year from 2027 to 2036. The broad core is BND for US bonds, BNDX for international bonds and BNDW for both. Without the exchange filter the count rises to 325, because many of these ETFs are also listed in Europe.</p></div>
<div class="ca-nums"><span><b>35</b>US-listed bond ETFs</span><span><b>10</b>target maturity ETFs</span><span><b>8</b>categories</span></div>
</div>

<div class="mcp-show" id="ex-dutch-tech" markdown="1">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which Dutch technology and communication companies on Euronext Amsterdam are Large or Mega Cap?</p></div>
<div class="mcp-show__meta"><span><b>2</b> tool calls</span><span><b>3</b> industry groups</span><span><b>6</b> companies</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What the assistant looked up</summary><ol><li><code>show_options</code><span>The industry groups of Dutch technology and communication companies on Euronext Amsterdam: Hardware &amp; Electronics, Media, Entertainment &amp; Internet, Semiconductors, Software &amp; IT Services and Telecommunications</span></li><li><code>equities</code><span>Netherlands, Information Technology and Communication Services, Large and Mega Cap, Euronext Amsterdam</span></li></ol></details>

<div class="mcp-show__result" markdown="1">

| Company | Ticker | Industry group | Market cap |
|:---|:---|:---|:---|
| ASML | ASML.AS | Semiconductors | Mega Cap |
| ASM International | ASM.AS | Semiconductors | Large Cap |
| BE Semiconductor Industries | BESI.AS | Semiconductors | Large Cap |
| Prosus | PRX.AS | Media, Entertainment & Internet | Large Cap |
| Universal Music Group | UMG.AS | Media, Entertainment & Internet | Large Cap |
| KPN | KPN.AS | Telecommunications | Large Cap |

</div>

<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> The answer</p><p>Six companies. ASML is the only Mega Cap, at $200 billion or more; the other five are Large Cap. Three are chipmakers (ASML, ASM International and BESI), two are in media and internet (Prosus and Universal Music Group) and one is a telecom operator (KPN). Of the five industry groups that occur among these Dutch companies, hardware and software have none of this size. These tickers go straight into the Finance Toolkit MCP server to compare their margins and returns.</p></div>
<div class="ca-nums"><span><b>6</b>Large or Mega Caps</span><span><b>3</b>chipmakers</span><span><b>1</b>Mega Cap</span></div>
</div>

## Installation

Pick the [remote server](#remote-server) if you want to get going without installing anything, or the [local server](#local-clients) if you prefer to run the process yourself. Neither needs an API key.

### Remote Server

Point your client at the URL below. There is no sign-in step: the tools are available as soon as the connector is added.

```
https://financedatabase.jeroenbouma.com/mcp
```

Pick your client below for the exact steps; most clients accept the URL through their settings or with a single command. The [privacy policy](https://github.com/JerBouma/FinanceDatabase/blob/main/PRIVACY.md){:target="_blank"} describes what the hosted server processes.

<div class="ft-tabs" markdown="1">

<details class="ft-details" id="remote-claude-desktop" markdown="1">
  <summary><i class="fas fa-robot"></i> <h3>Claude Desktop</h3></summary>

  1. Open **Claude Desktop** and go to **Customize → Connectors**.
  2. Click **+ Add** and select **Add custom connector**.
  3. Enter a name, e.g. *Finance Database*, paste the URL and click **Continue**:
     ```
     https://financedatabase.jeroenbouma.com/mcp
     ```
  4. Review the detected authentication settings. The server needs no sign-in, so choose **No sign in** and click **Continue**.
  5. Click **Add** and the Finance Database tools are available in your conversations.

  On a Team or Enterprise plan, an owner adds the connector once under **Organization settings → Connectors** (**Add → Custom → Web**), after which members click **Connect** next to it under **Customize → Connectors**.

  Connectors are tied to your Claude account, so one added in Claude.ai shows up in Claude Desktop as well.

</details>

<details class="ft-details" id="remote-claude-ai" markdown="1">
  <summary><i class="fas fa-globe"></i> <h3>Claude.ai</h3></summary>

  1. Open [claude.ai](https://claude.ai){:target="_blank"} and go to **Customize → Connectors**.
  2. Click **+ Add** and select **Add custom connector**.
  3. Enter a name, e.g. *Finance Database*, paste the URL and click **Continue**:
     ```
     https://financedatabase.jeroenbouma.com/mcp
     ```
  4. Review the detected authentication settings. The server needs no sign-in, so choose **No sign in** and click **Continue**.
  5. Click **Add** and the Finance Database tools are available in your conversations.

  On a Team or Enterprise plan, an owner adds the connector once under **Organization settings → Connectors** (**Add → Custom → Web**), after which members click **Connect** next to it under **Customize → Connectors**.

</details>

<details class="ft-details" id="remote-claude-code" markdown="1">
  <summary><i class="fas fa-terminal"></i> <h3>Claude Code</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     claude mcp add --transport http --scope user finance-database https://financedatabase.jeroenbouma.com/mcp
     ```
     `--scope user` makes the server available in every project; without it, it only applies to the current one.
  2. Start Claude Code and run `/mcp` to confirm that *finance-database* is connected.

</details>

<details class="ft-details" id="remote-chatgpt" markdown="1">
  <summary><i class="fas fa-comment-dots"></i> <h3>ChatGPT</h3></summary>

  ChatGPT adds custom MCP servers as plugins. Whether you can add one depends on your plan, and in a Business or Enterprise workspace an admin may need to allow it.

  1. Open [Plugins](https://chatgpt.com/plugins){:target="_blank"}, click the **+** button and select **Add custom MCP server**.
  2. Enter a name, e.g. *Finance Database*, and under **Connection** paste the URL:
     ```
     https://financedatabase.jeroenbouma.com/mcp
     ```
  3. Choose **No authentication**, review the warning and confirm.
  4. Select **Create as a plugin** and install it.
  5. In a chat, type `@` and select *Finance Database* to use its tools.

</details>

<details class="ft-details" id="remote-codex" markdown="1">
  <summary><i class="fas fa-code"></i> <h3>Codex CLI</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     codex mcp add finance-database --url https://financedatabase.jeroenbouma.com/mcp
     ```
  2. Start `codex` and the Finance Database tools are available in every session.

</details>

<details class="ft-details" id="remote-vs-code" markdown="1">
  <summary><i class="fab fa-microsoft"></i> <h3>VS Code and GitHub Copilot</h3></summary>

  1. Open the **Command Palette** (`Cmd+Shift+P` / `Ctrl+Shift+P`) and run **MCP: Add Server**.
  2. Select **HTTP** as the server type.
  3. Enter the URL `https://financedatabase.jeroenbouma.com/mcp` and the server ID *finance-database*.
  4. Choose where to save it: **Global** makes it available in every workspace, **Workspace** only in the current one.
  5. The tools then show up in Copilot Chat; open **Configure Tools** in the chat input to check that they are enabled.

</details>

<details class="ft-details" id="remote-cursor" markdown="1">
  <summary><i class="fas fa-i-cursor"></i> <h3>Cursor</h3></summary>

  Add the server to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` in your project, creating the file if needed:

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "url": "https://financedatabase.jeroenbouma.com/mcp"
      }
    }
  }
  ```

  Cursor picks the file up by itself; the server and its tools appear under **Customize** in the sidebar.

</details>

<details class="ft-details" id="remote-windsurf" markdown="1">
  <summary><i class="fas fa-wind"></i> <h3>Devin Desktop (Windsurf)</h3></summary>

  Devin Desktop is the new name of Windsurf.

  1. Add the server to `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows), creating the file if needed:
     ```json
     {
       "mcpServers": {
         "finance-database": {
           "url": "https://financedatabase.jeroenbouma.com/mcp",
           "transport": "http"
         }
       }
     }
     ```
  2. In the Agents window, open **Customize → MCPs**, set **Install MCPs for** to **This computer** and switch the server on.

</details>

<details class="ft-details" id="remote-gemini" markdown="1">
  <summary><i class="fab fa-google"></i> <h3>Gemini CLI</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     gemini mcp add --transport http finance-database https://financedatabase.jeroenbouma.com/mcp
     ```
     Alternatively, add the entry to `~/.gemini/settings.json` by hand:
     ```json
     {
       "mcpServers": {
         "finance-database": {
           "httpUrl": "https://financedatabase.jeroenbouma.com/mcp"
         }
       }
     }
     ```
  2. Start `gemini` and run `/mcp` to confirm the server is connected.

</details>

</div>

### Local Clients

The local server runs on your own machine through `uvx` and works with every client that supports the `stdio` transport. The setup wizard finds the config file of Claude Desktop, Claude Code, VS Code, Cursor, Gemini CLI or Devin Desktop (Windsurf) and writes the entry for you:

```bash
uvx --from "financedatabase[mcp]" financedatabase-mcp-setup
```

If you prefer to do it by hand, pick your client below and add the snippet to its config file. The database is downloaded on first use, cached on your machine and checked for updates at most once a day, exactly like the Python package.

<div class="ft-tabs" markdown="1">

<details class="ft-details" id="local-claude-desktop" markdown="1">
  <summary><i class="fas fa-robot"></i> <h3>Claude Desktop</h3></summary>

  **Easiest installation is via the MCPB bundle**, which handles configuration automatically. Download the [Finance Database MCPB bundle](https://github.com/JerBouma/FinanceDatabase/releases/latest/download/financedatabase.mcpb), double-click it and click **Install** in Claude Desktop.

  Alternatively, open **Settings → Developer → Edit Config** in Claude Desktop, add the entry inside `mcpServers` of `claude_desktop_config.json` and restart Claude Desktop. The file lives in:

  - macOS: `~/Library/Application Support/Claude/`
  - Windows: `%APPDATA%\Claude\`
  - Linux: `~/.config/Claude/`

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-claude-ai" markdown="1">
  <summary><i class="fas fa-globe"></i> <h3>Claude.ai</h3></summary>

  Claude.ai runs in the browser and cannot start a process on your machine, so it only connects to servers over HTTP. Use the [remote server](#remote-claude-ai) instead, or [host the server yourself](#self-hosting) behind a public URL.

</details>

<details class="ft-details" id="local-claude-code" markdown="1">
  <summary><i class="fas fa-terminal"></i> <h3>Claude Code</h3></summary>

  Run the following command once in your terminal; `--scope user` makes the server available in every project:

  ```bash
  claude mcp add --transport stdio --scope user finance-database -- uvx --from "financedatabase[mcp]" financedatabase-mcp
  ```

  Or edit `~/.claude.json` (create it if needed) and merge the entry inside the top-level `mcpServers`:

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-chatgpt" markdown="1">
  <summary><i class="fas fa-comment-dots"></i> <h3>ChatGPT</h3></summary>

  ChatGPT only connects to MCP servers over HTTP and cannot start a local process. Use the [remote server](#remote-chatgpt) instead, or [host the server yourself](#self-hosting) behind a public URL.

</details>

<details class="ft-details" id="local-codex" markdown="1">
  <summary><i class="fas fa-code"></i> <h3>Codex CLI</h3></summary>

  Run the following command once in your terminal:

  ```bash
  codex mcp add finance-database -- uvx --from "financedatabase[mcp]" financedatabase-mcp
  ```

  Or add the entry to `~/.codex/config.toml`:

  ```toml
  [mcp_servers.finance-database]
  command = "uvx"
  args = ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
  ```

</details>

<details class="ft-details" id="local-vs-code" markdown="1">
  <summary><i class="fab fa-microsoft"></i> <h3>VS Code and GitHub Copilot</h3></summary>

  **Workspace**: create or edit `.vscode/mcp.json` in your workspace root. This file uses `servers` as the top-level key (not `mcpServers`):

  ```json
  {
    "servers": {
      "finance-database": {
        "type": "stdio",
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

  **Global (all workspaces)**: create or edit `~/.copilot/mcp-config.json`, which uses `mcpServers`:

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-cursor" markdown="1">
  <summary><i class="fas fa-i-cursor"></i> <h3>Cursor</h3></summary>

  Create or edit `.cursor/mcp.json` in your project (or `~/.cursor/mcp.json` for all projects):

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-windsurf" markdown="1">
  <summary><i class="fas fa-wind"></i> <h3>Devin Desktop (Windsurf)</h3></summary>

  Edit `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows; create it if needed), then switch the server on under **Customize → MCPs → This computer**:

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-gemini" markdown="1">
  <summary><i class="fab fa-google"></i> <h3>Gemini CLI</h3></summary>

  Edit `~/.gemini/settings.json` (create it if needed):

  ```json
  {
    "mcpServers": {
      "finance-database": {
        "command": "uvx",
        "args": ["--from", "financedatabase[mcp]", "financedatabase-mcp"]
      }
    }
  }
  ```

</details>

</div>

`financedatabase-mcp-inspector` opens the [MCP Inspector](https://github.com/modelcontextprotocol/inspector){:target="_blank"} in your browser, so you can try every tool by hand.

## How It Works

You ask a question in plain English. The assistant picks the asset class and the filters, asks the server for the matching symbols and writes its answer around the list that comes back. This section explains each step in plain words. Under **Technical details** you find how the code does it, for those who want to extend or self-host the server.

### Finding the Right Search

The database is small enough that nothing has to be picked from a long menu. The server has one tool for each asset class (equities, ETFs, indices, currencies and cryptocurrencies) and three tools that work across all of them: one lists the categories, one lists the valid values of a filter and one finds a ticker, a name or an ISIN. The assistant fills in filters such as country, sector and market cap in the words you would use yourself. "USA", "Tech" and "megacap" all work, and a near miss such as "Finacials" comes back with a suggestion instead of an error.

<details class="ft-details ft-details--tech" id="tech-routing" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

#### Module Overview

| Module | Role |
|:---|:---|
| `mcp_controller.py` | Entry points (`main`, `run_setup`, `run_inspector`), config loading, server assembly, `/health` route, transport wiring |
| `registry_model.py` | Builds and registers one tool per asset class, with a typed signature generated from the package's filters |
| `tools_model.py` | Registers the three utility tools: `search_categories`, `show_options` and `search_instruments` |
| `provider_model.py` | Query engine: caches one Finance Database instance per asset class, resolves filters, runs lazy queries and adds suggestions to errors |
| `ranking_model.py` | Orders matches by relevance: match tiers for a `query`, preference for primary listings and larger companies, and merging the results of several asset classes |
| `coercion_model.py` | Turns loosely typed input from a model into clean values: booleans, clamped integers, comma-separated lists, accent-insensitive matching, synonyms and "did you mean" matches |
| `formatting_model.py` | Converts a page of results into compact JSON with paging notes, and renders small Markdown tables |
| `analytics_model.py` | Optional usage counter behind `/stats` (calls, tools and unique users via a keyed hash), off unless `FD_MCP_ANALYTICS` is set |
| `setup_model.py` | Interactive and CLI setup wizard: writes the server entry into client config files |
| `config.yaml` | Server instructions, output limits, cache lifetime, filter descriptions, filter value synonyms, identifier columns and the asset class definitions |
| `mcpb/` | Source of the MCP Bundle: `manifest.json`, build script and icon |

Downloading and caching the data happens in the package's own `cache_model.py` and `database_controller.py`, the same code paths as `import financedatabase as fd`. Which listing of an instrument counts as its primary one is also decided in the package, by `listings_model.py`.

#### Startup Sequence

When the server process starts (`uvx --from financedatabase[mcp] financedatabase-mcp`), `mcp_controller._build_mcp_app()` runs these steps:

1. **Read `config.yaml`**: the server name and instructions, the output limits, the instance lifetime, the synonyms, the identifier columns and the list of asset classes. Each asset class entry becomes an `AssetClassSpec` dataclass.
2. **Create the provider**: a `DatabaseProvider` is built from the specs, the synonyms and the identifier columns. It loads no data yet; the first tool call for an asset class does that.
3. **Create the FastMCP instance**: with the server instructions from the config. FastMCP takes no version, so the server sets the installed `financedatabase` version itself. Clients see the package version in `serverInfo` rather than the MCP SDK's.
4. **Set up analytics**: only when `FD_MCP_ANALYTICS` is on. Otherwise this step returns nothing and no statistics file is written.
5. **Register tools**: `AssetToolRegistry` registers the five asset class tools, then `UtilityToolRegistry` registers the three utility tools.
6. **Register routes**: `/stats` (when analytics are on) and `/health`, which returns `{"status": "ok"}`.
7. **Start the transport**: `main()` picks `--transport`, then `MCP_TRANSPORT`, then `stdio`. For HTTP transports it adds CORS middleware and starts Uvicorn.

#### One Tool per Asset Class

The Finance Database has a small, fixed surface: five asset classes, each with a `select()` method and a handful of filters, so each becomes its own tool. A model sees `equities`, `etfs`, `indices`, `currencies` and `cryptos`, and each tool lists exactly the filters that apply to it. There is no router or `indicator` parameter to learn.

`AssetToolRegistry._build_wrapper()` generates each tool from its `config.yaml` entry:

- The **filters** come from the package class's `FIELDS` attribute, so the MCP tool and `select()` can never drift apart. Equities get `country`, `sector`, `industry_group`, `industry`, `currency`, `exchange`, `mic`, `market` and `market_cap`; currencies get `base_currency` and `quote_currency`.
- Each filter gets its **description** from `filter_descriptions` in the config, with examples of real values (for example `'Information Technology'` for sector, `'NMS'` for exchange).
- The **common parameters** are added after the filters: `query`, `include_delisted` and `only_primary_listing` where the asset class supports them, then `show_columns`, `include_summary`, `limit` and `offset`.

The wrapper's `__signature__` is replaced with an `inspect.Signature` built from these parameters, so FastMCP generates an accurate JSON Schema for each tool. Every tool is annotated as read-only and idempotent.

Adding an asset class or changing a description is a config change.

#### Filters and Arguments

`coercion_model.py` and `DatabaseProvider.resolve_filters()` accept the common shapes models send instead of rejecting them.

| Argument | Behavior |
|:---|:---|
| Filters | One value, a comma-separated string (`"Netherlands, Belgium"`) or a list. Matching ignores case and accents, and accepts common synonyms (see below). |
| `query` | Case-insensitive literal substring on symbol and name, so `S&P 500` or `BRK.B` need no escaping. An ISIN, CUSIP or FIGI matches exactly where the asset class has those columns. |
| `include_delisted` | Equities and ETFs only. Delisted entries are excluded by default; this includes them and adds a `delisted` column. |
| `only_primary_listing` | Equities and ETFs only. Keeps one listing per instrument: the one on the main exchange of its home market (`ASML.AS` for ASML), or without one the listing on the largest main exchange abroad. Cross-listings, over-the-counter lines, depositary receipts (such as CDRs and ADR lines abroad), foreign regional lines and extra share classes are left out. If none match, all matching listings are kept. |
| `show_columns` | Comma-separated column names, matched case-insensitively. The symbol column always comes first. An unknown column returns suggestions and the full column list. |
| `include_summary` | Adds the business or ETF description. Off by default to keep responses small. |
| `limit` / `offset` | Page size and starting row. |

Splitting on commas is not enough on its own, because some valid values contain commas, such as the industry `Hotels, Restaurants & Leisure`. `resolve_values()` therefore re-joins the parts greedily: at each position it takes the longest run of parts that forms a known value.

Values are compared without accents (`fold_accents()`), so a value typed without them matches one stored with them. The `synonyms` section of `config.yaml` maps other names to the database value per filter: `USA`, `UK`, `Holland`, `Korea` and `Côte d'Ivoire` for countries (the database uses Ivory Coast), `Tech` and `Healthcare` for sectors, and `megacap` or `Mid-cap` for market cap tiers. Adding a synonym is a config change. For the ETF `family` filter, a brand name such as `iShares` resolves to the family that issues most ETFs named after it.

Booleans accept `true`, `1` and `yes` as strings. Integers are parsed from strings or floats and clamped to their range, because a model asking for `limit=1000` should get the maximum rather than an error.

The filtering itself is the package's own logic on a Polars `LazyFrame`. Only the requested page and columns are collected, so a call reads 25 rows rather than the full table with every summary.

#### Ranking

`ranking_model.py` decides the order of the rows. When a `query` is given, each match gets a relevance tier:

1. The symbol or an identifier (ISIN, CUSIP, FIGI) equals the query. Separators in symbols are ignored, so `brk.b` finds `BRK-B`.
2. The name equals the query once legal forms such as "Inc." or "N.V." are dropped, or the symbol's base equals it.
3. The name starts with the query as whole words, then contains it as whole words.
4. The symbol starts with the query, then the name does, then any other match.

Names are compared without accents and punctuation, so `hermes` finds Hermès and `loreal` finds L'Oréal. Within a tier, primary listings come before secondary lines, leveraged and inverse products come after regular ones, and then larger market cap tiers, instruments listed on more exchanges, fewer missing fields and shorter names go first. The best match is followed by the same company's listing on the largest other main exchange, so `ASML.AS` is followed by `ASML` on NASDAQ. This is why `query="apple"` lists Apple Inc. before Apple Hospitality.

Without a query, primary listings come first, ordered by market cap tier (the database holds tiers, not exact market caps) and, within a tier, by the number of exchanges an instrument is listed on.

#### Utility Tools

`UtilityToolRegistry` registers three tools that work across asset classes:

- `search_categories`: a Markdown table of the asset classes with their tool name, number of entries, filters and a short description.
- `show_options`: the valid values of one filter for an asset class, optionally narrowed by other filters. For example, the industries of the Health Care sector in Germany. Without a `selection` it gives an overview of every filter.
- `search_instruments`: finds a ticker, name or ISIN across all asset classes at once. Each asset class is ranked as described under [Ranking](#ranking), then the lists are merged by taking turns within each relevance level, so an exact company match is not pushed down by dozens of ETFs named after it. The best company's main listings stay together at the top. Each row says which asset class tool holds the full record, and the response counts the matches per asset class. With `include_delisted` on, a `delisted` column shows which rows are no longer listed.

#### Errors and Suggestions

Every tool body runs inside `run_tool()`, which returns failures as text instead of raising, so the model gets a message explaining how to fix the call rather than a bare protocol error.

Many near misses never become errors. A value that differs only in case or accents, or that is listed as a synonym, is resolved before the query runs, so `equities(sector="Tech", market_cap="megacap", country="USA")` simply works. When a value is a single word that starts exactly one option, such as `Information` for Information Technology, that option is used as well.

What remains is a value that is close to, but not, a real one. Asking for `equities(sector="Finacials")` returns:

```text
Invalid input for `equities`: The sector 'Finacials' is not available in the database. Please check the available sectors using the 'show_options' method.
Did you mean 'Financials' or 'Industrials' instead of 'Finacials'?
Available sector values: Communication Services, Consumer Discretionary, Consumer Staples, Energy, Financials, Health Care, Industrials, Information Technology, Materials, Real Estate, Utilities.
```

The first sentence is the package's own validation message. The provider then adds suggestions from `coercion_model.suggest()`, which combines `difflib` close matches (typos such as `Finacials`) with options that contain the value (partial names such as `Semiconductors`). When a filter has 40 values or fewer they are all listed. For larger filters, such as countries or industries, the message gives the count and the exact `show_options` call to list them.

The same approach covers other mistakes: an unknown filter name, an unknown column in `show_columns` and an unknown asset class all return "Did you mean" suggestions with the valid choices.

</details>

### What Comes Back

Each answer is a page of matches with the columns the assistant asked for: 25 rows by default and at most 200, with the total number of matches and a note on how to get the next page. The best match comes first. Exact symbols and identifiers go before names, main listings before secondary lines and larger companies before smaller ones.

<details class="ft-details ft-details--tech" id="tech-answers" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

#### Responses and Limits

Every asset class tool returns compact JSON from `formatting_model.format_page()`. A real response for Dutch technology companies with `limit=2`:

```json
{"asset_class":"equities","total":98,"returned":2,"offset":0,"limit":2,
 "columns":["symbol","name","currency","sector","industry_group","industry","exchange","country","market_cap"],
 "rows":[{"symbol":"ASML.AS","name":"ASML Holding N.V.", ...}, {"symbol":"NXPI","name":"NXP Semiconductors NV", ...}],
 "_notes":["Showing rows 1-2 of 98. Use offset=2 to get the next page, or narrow the filters."]}
```

The limits come from `config.yaml` and bound every call, so no request can return the full dataset:

| Limit | Value | Applies to |
|:---|:---|:---|
| `default_limit` | 25 | Rows per call when `limit` is not set |
| `max_limit` | 200 | Largest page; a higher `limit` is capped with a note |
| `max_text_length` | 300 | Characters per text value; longer values end in `…` |
| `default_options` | 100 | Values returned by `show_options` for one filter |
| `max_options` | 500 | Largest `show_options` limit |
| `overview_options` | 25 | Values per filter in the `show_options` overview |

The `_notes` field tells the model what to do next: the `offset` of the next page, or that nothing matched and `show_options` can check the values. JSON is written without whitespace and keeps non-ASCII characters such as in Société Générale.

</details>

### No API Key, Fresh Data Every Week

The hosted server asks for no API key, account or sign-in. It answers from the published Finance Database files, which are rebuilt every week and after every change, and it checks once a day whether a newer version exists.

<details class="ft-details ft-details--tech" id="tech-data" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

#### Data and Caching

The server answers from the published Finance Database files, not from a live API.

- **Source**: the typed Parquet files in the repository's `compression/` folder on GitHub. CI builds them from the database CSVs on every merge and every Sunday. If a Parquet file is missing, the package falls back to the older bz2 CSV and converts it to the same types.
- **First use**: the file for an asset class is downloaded on the first call that needs it and written to the cache directory atomically. The directory is `FINANCEDATABASE_CACHE_DIR` if set, otherwise the platform cache folder (for example `~/.cache/financedatabase` on Linux). In production it is a Docker volume, so restarts don't download again.
- **Updates**: a cached file is checked at most once a day with a conditional request carrying its ETag. An unchanged file is not downloaded again. If GitHub can't be reached, the cached copy is used.
- **Instances**: `DatabaseProvider` keeps one Finance Database instance per asset class, guarded by a lock, and rebuilds it after `instance_ttl_seconds` (86,400, so 24 hours). That rebuild is what triggers the daily update check. If a refresh fails, the previous instance is kept.

Setting `FINANCEDATABASE_MCP_LOCAL=1` makes the server read the compression files of a local checkout instead, which is useful when testing database changes before they are published.

</details>

### Running It Yourself

To serve the database to a team or to a browser-based client, run the server over HTTP:

```bash
uvx --from "financedatabase[mcp]" financedatabase-mcp --transport streamable-http --port 8000
```

The repository also includes a `Dockerfile` and `docker-compose.yml`: `docker compose up -d` starts the server at `http://localhost:8000/mcp` and keeps the downloaded database in a volume. `/health` answers health checks, and with `FD_MCP_ANALYTICS=1` the server also publishes anonymous usage totals at `/stats`. The technical details below have the rest.

<details class="ft-details ft-details--tech" id="tech-self-hosting" markdown="1">
  <summary><i class="fas fa-code" aria-hidden="true"></i> <b>Technical details</b></summary>

#### Transports and Self-Hosting

`stdio` is the default and is what local clients such as Claude Desktop and VS Code use. While a tool runs, anything printed to stdout is redirected to stderr, so the JSON-RPC stream is never corrupted. `streamable-http` and `sse` are available for hosted deployments, configured with `--host` and `--port` or the `MCP_HOST` and `MCP_PORT` environment variables (default `0.0.0.0:8000`).

The repository's `Dockerfile` builds a `python:3.12-slim` image with `uv`, sets `MCP_TRANSPORT=streamable-http` and points `FINANCEDATABASE_CACHE_DIR` at `/data/financedatabase`. Its health check calls `/health`. `docker-compose.yml` adds a named volume for the cache, so a self-hosted server is one command:

```bash
docker compose up -d
```

The server then listens on `http://localhost:8000/mcp`.

The hosted server at `https://financedatabase.jeroenbouma.com/mcp` runs exactly this setup with Docker Compose on a dedicated container, behind Cloudflare, using about 130 MB of memory. It uses streamable HTTP with no API key, OAuth or sign-in.

With `FD_MCP_ANALYTICS=1`, `analytics_model.py` counts tool calls and publishes the totals at `/stats`: calls and users per day over the last 30 days, calls per tool with average duration, the success rate, uptime and the number of unique users (today, over 7 and 30 days, and new in the last week). To tell users apart, it combines the client's IP address (from Cloudflare's `CF-Connecting-IP` or `X-Forwarded-For` behind a proxy) and user agent into an HMAC-SHA256 keyed hash and keeps only the first 12 characters of it. The address and user agent themselves are never stored, and neither are tool arguments. The hash secret comes from `FD_MCP_SECRET_KEY`; without it, a random secret is generated once and kept in a `.secret` file next to the statistics file. `/stats` publishes totals only, never the hashed codes: as JSON for scripts and other non-browser clients, and as a usage dashboard when opened in a browser. The counts are saved to a JSON file (`FD_MCP_STATS_FILE`, by default in the cache directory) every five calls and on shutdown. `docker-compose.yml` passes both variables through from a `.env` file. The hosted server has this switched on; a local installation does not. See the [privacy policy](https://github.com/JerBouma/FinanceDatabase/blob/main/PRIVACY.md){:target="_blank"} for details.

#### Setup Wizard

`setup_model.py` powers both the interactive wizard (`financedatabase-mcp-setup`) and the non-interactive `--client` path. It supports seven clients:

| Client | `--client` | Config file |
|:---|:---|:---|
| Claude Desktop | `claude-desktop` | `claude_desktop_config.json` in the platform's Claude folder (`~/.config/Claude/` on Linux) |
| Claude Code | `claude-code` | `~/.claude.json` |
| VS Code | `vscode` | `.vscode/mcp.json` in the current folder |
| Cursor | `cursor` | `.cursor/mcp.json` in the current folder |
| Gemini CLI | `gemini` | `~/.gemini/settings.json` |
| Devin Desktop (Windsurf) | `devin` | `devin/mcp_config.json` in the user's config folder: `~/.config/devin/` (or `$XDG_CONFIG_HOME/devin/`), `%APPDATA%\devin\` on Windows |
| Windsurf (older versions) | `windsurf` | `~/.codeium/windsurf/mcp_config.json` |

The wizard writes a `finance-database` entry that starts the server through `uvx --from financedatabase[mcp] financedatabase-mcp`, so nothing needs to be installed first and no environment variables are needed. Other server entries in the file are left untouched. An existing entry is only replaced with `--overwrite` or after confirmation. If a client's config folder doesn't exist, the wizard prints the block to paste instead.

#### MCP Bundle

The `mcpb/` folder holds the source of `financedatabase.mcpb`, an [MCP Bundle](https://github.com/modelcontextprotocol/mcpb){:target="_blank"} that installs the server into Claude Desktop with a double-click and no Python setup. The install asks for no API key.

`build-mcpb.sh` regenerates the tool list in `manifest.json` from `config.yaml` and stamps the version from the root `pyproject.toml`. By default the bundle depends on the published PyPI release pinned to that version. With `--local` it builds `financedatabase-local.mcpb` against the local checkout instead, for testing uncommitted changes end to end.

To install the bundle or connect a client, see the [installation section](/projects/financedatabase/mcp#installation) of the main page.

</details>


## FAQ

The questions that come up most often about the server and the data behind it. Anything missing? Open an issue on [GitHub](https://github.com/JerBouma/FinanceDatabase/issues){:target="_blank"}.

<details class="ft-details" markdown="1">
  <summary><h3>Is the Finance Database MCP server free?</h3></summary>

  Yes. The server and the [Finance Database](/projects/financedatabase) are open source under the MIT license (see the [repository](https://github.com/JerBouma/FinanceDatabase){:target="_blank"}), the hosted server is free to use and no API key or account is needed.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Can I try it before setting it up?</h3></summary>

  Yes, in the [Playground](/projects/mcp-chat?server=fd). It replays the answers the server gave to dozens of example prompts, with the tool calls, the filters and the lists that came back. These are saved answers, not live data: for your own questions, add the server to your assistant as described under [Installation](#installation).

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Which AI assistants and clients does it work with?</h3></summary>

  Any client that speaks the Model Context Protocol. There are step-by-step cards for Claude Desktop, claude.ai, Claude Code, ChatGPT, Codex CLI, VS Code, Cursor, Devin Desktop (Windsurf) and Gemini CLI under [Remote Server](#remote-server) and [Local Clients](#local-clients).

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Do I need to install Python?</h3></summary>

  No. The [remote server](#remote-server) needs nothing installed. The [local server](#local-clients) runs through [uv](https://docs.astral.sh/uv/getting-started/installation/){:target="_blank"}, which downloads the right Python and the package by itself, and the Claude Desktop bundle installs everything in one click.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>What happens when I open the URL in my browser?</h3></summary>

  You get a short setup page: the URL is an endpoint for MCP clients, which talk to it with streaming requests a browser doesn't send, so the page shows how to add it to your assistant in three steps, with the local `uvx` alternative. The same steps are under [Remote Server](#remote-server). To check that the server is up, open [/health](https://financedatabase.jeroenbouma.com/health){:target="_blank"}; [/stats](https://financedatabase.jeroenbouma.com/stats){:target="_blank"} shows the anonymous usage totals as a dashboard.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>What data does the server cover?</h3></summary>

  The Finance Database: 300,000+ equities, ETFs, indices, currencies and cryptocurrencies with their classifications, such as sector, industry, country, exchange, market cap tier, ETF category and issuer, and identifiers such as ISIN, CUSIP and FIGI. It holds no prices or financial statements; for those, pair it with the [Finance Toolkit MCP server](/projects/financetoolkit/mcp). Mutual funds and money market funds were retired from the database in October 2026, because no public source keeps them current; funds that trade on an exchange are included as ETFs.

</details>

<details class="ft-details" id="faq-tools" markdown="1">
  <summary><h3>Which tools does the server expose?</h3></summary>

  The server has one tool per asset class and three tools to search and explore. The assistant picks the tool; you only ask the question.

  | Tool | What it does |
  |:---|:---|
  | `equities` | Stocks by country, sector, industry group, industry, currency, exchange, market identifier code, market or market cap tier |
  | `etfs` | ETFs by category group, category, issuer family, currency or exchange |
  | `indices` | Market indices by category group, category, currency or exchange |
  | `currencies` | Currency pairs by base and quote currency |
  | `cryptos` | Cryptocurrency pairs by coin and the currency they are quoted in |
  | `search_instruments` | Find a symbol by ticker, name, ISIN, CUSIP or FIGI across all asset classes at once |
  | `show_options` | Every valid value of a filter, such as all sectors or countries, optionally narrowed by other filters |
  | `search_categories` | The asset classes with their size, filters and description |

  Every filter accepts several comma-separated values and understands the names people actually use: accents are optional and common synonyms work, so "Holland", "USA", "Tech", "Healthcare" or "megacap" find the right category. Every asset class tool also takes a free-text query on symbol and name. Results come back as compact tables of 25 rows by default and at most 200, with a note on how to get the next page, so no answer ever floods the conversation. A value that still doesn't match returns a suggestion: ask for the country "Netherland" and the server answers "Did you mean 'Netherlands'?". The [architecture page](#finding-the-right-search) explains how it works under the hood.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>How current is the data?</h3></summary>

  The database is maintained on [GitHub](https://github.com/JerBouma/FinanceDatabase){:target="_blank"} and updated automatically every week from public sources: the exchanges' own listing directories for new equities and ETFs (from the US, Hong Kong, India and Japan to Xetra, Euronext and SIX), CoinGecko for cryptocurrencies and the ISO 4217 list for currencies. Each source runs on its own, a check before every update undoes anything that would damage the data, and delisted tickers are kept and marked rather than removed. The server checks for new data at most once a day, so it follows the database without a new release.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Can I use it together with the Finance Toolkit MCP server?</h3></summary>

  Yes, and that is what it is designed for. Add both servers to your client: the Finance Database finds the companies, ETFs or indices that match your question, and the [Finance Toolkit MCP server](/projects/financetoolkit/mcp) analyzes them, from financial statements and ratios to valuation and risk.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>What does the hosted server store about me?</h3></summary>

  It needs no account and stores no personal data. It keeps anonymous usage totals, such as calls per day and per tool, and counts unique users with a keyed hash of the IP address and user agent, which is never stored in readable form. The totals are published at [/stats](https://financedatabase.jeroenbouma.com/stats){:target="_blank"} and the [privacy policy](https://github.com/JerBouma/FinanceDatabase/blob/main/PRIVACY.md){:target="_blank"} has the details. If you prefer to keep everything on your own machine, use the [local server](#local-clients).

</details>

<details class="ft-details" markdown="1">
  <summary><h3>How do I contribute or report a wrong classification?</h3></summary>

  The Finance Database is community-managed. Open an issue or a pull request on [GitHub](https://github.com/JerBouma/FinanceDatabase){:target="_blank"} with the symbol and the correction; once it is merged, every server picks it up within a day.

</details>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is the Finance Database MCP server free?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. The server and the Finance Database are open source under the MIT license (see the repository), the hosted server is free to use and no API key or account is needed."
      }
    },
    {
      "@type": "Question",
      "name": "Can I try it before setting it up?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, in the Playground. It replays the answers the server gave to dozens of example prompts, with the tool calls, the filters and the lists that came back. These are saved answers, not live data: for your own questions, add the server to your assistant as described under Installation."
      }
    },
    {
      "@type": "Question",
      "name": "Which AI assistants and clients does it work with?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Any client that speaks the Model Context Protocol. There are step-by-step cards for Claude Desktop, claude.ai, Claude Code, ChatGPT, Codex CLI, VS Code, Cursor, Devin Desktop (Windsurf) and Gemini CLI under Remote Server and Local Clients."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need to install Python?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. The remote server needs nothing installed. The local server runs through uv, which downloads the right Python and the package by itself, and the Claude Desktop bundle installs everything in one click."
      }
    },
    {
      "@type": "Question",
      "name": "What happens when I open the URL in my browser?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "You get a short setup page: the URL is an endpoint for MCP clients, which talk to it with streaming requests a browser doesn't send, so the page shows how to add it to your assistant in three steps, with the local uvx alternative. To check that the server is up, open https://financedatabase.jeroenbouma.com/health; https://financedatabase.jeroenbouma.com/stats shows the anonymous usage totals as a dashboard."
      }
    },
    {
      "@type": "Question",
      "name": "What data does the server cover?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The Finance Database: 300,000+ equities, ETFs, indices, currencies and cryptocurrencies with their classifications, such as sector, industry, country, exchange, market cap tier, ETF category and issuer, and identifiers such as ISIN, CUSIP and FIGI. It holds no prices or financial statements; for those, pair it with the Finance Toolkit MCP server. Mutual funds and money market funds were retired from the database in October 2026, because no public source keeps them current; funds that trade on an exchange are included as ETFs."
      }
    },
    {
      "@type": "Question",
      "name": "Which tools does the server expose?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The server has one tool per asset class and three tools to search and explore. The assistant picks the tool; you only ask the question. They are equities, etfs, indices, currencies and cryptos, plus search_instruments, show_options and search_categories. Every filter accepts several comma-separated values and understands the names people actually use: accents are optional and common synonyms work, so \"Holland\", \"USA\", \"Tech\", \"Healthcare\" or \"megacap\" find the right category. Every asset class tool also takes a free-text query on symbol and name. Results come back as compact tables of 25 rows by default and at most 200, with a note on how to get the next page, so no answer ever floods the conversation. A value that still doesn't match returns a suggestion: ask for the country \"Netherland\" and the server answers \"Did you mean 'Netherlands'?\". The architecture page explains how it works under the hood."
      }
    },
    {
      "@type": "Question",
      "name": "How current is the data?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The database is maintained on GitHub and updated automatically every week from public sources: the exchanges' own listing directories for new equities and ETFs (from the US, Hong Kong, India and Japan to Xetra, Euronext and SIX), CoinGecko for cryptocurrencies and the ISO 4217 list for currencies. Each source runs on its own, a check before every update undoes anything that would damage the data, and delisted tickers are kept and marked rather than removed. The server checks for new data at most once a day, so it follows the database without a new release."
      }
    },
    {
      "@type": "Question",
      "name": "Can I use it together with the Finance Toolkit MCP server?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, and that is what it is designed for. Add both servers to your client: the Finance Database finds the companies, ETFs or indices that match your question, and the Finance Toolkit MCP server analyzes them, from financial statements and ratios to valuation and risk."
      }
    },
    {
      "@type": "Question",
      "name": "What does the hosted server store about me?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "It needs no account and stores no personal data. It keeps anonymous usage totals, such as calls per day and per tool, and counts unique users with a keyed hash of the IP address and user agent, which is never stored in readable form. The totals are published at /stats and the privacy policy has the details. If you prefer to keep everything on your own machine, use the local server."
      }
    },
    {
      "@type": "Question",
      "name": "How do I contribute or report a wrong classification?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The Finance Database is community-managed. Open an issue or a pull request on GitHub with the symbol and the correction; once it is merged, every server picks it up within a day."
      }
    }
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Finance Database MCP Server",
  "alternateName": "FinanceDatabase MCP",
  "url": "https://www.jeroenbouma.com/projects/financedatabase/mcp",
  "applicationCategory": "FinanceApplication",
  "operatingSystem": "Any",
  "softwareVersion": "2.5.1",
  "license": "https://github.com/JerBouma/FinanceDatabase/blob/main/LICENSE",
  "codeRepository": "https://github.com/JerBouma/FinanceDatabase",
  "installUrl": "https://financedatabase.jeroenbouma.com/mcp",
  "offers": {
    "@type": "Offer",
    "price": "0",
    "priceCurrency": "USD"
  },
  "author": {
    "@type": "Person",
    "name": "Jeroen Bouma",
    "url": "https://www.jeroenbouma.com"
  },
  "description": "Open-source Model Context Protocol server that gives Claude, ChatGPT, Cursor, VS Code and other AI assistants access to the Finance Database: 300,000+ equities, ETFs, indices, currencies and cryptocurrencies, searchable by sector, industry, country, exchange, issuer and ISIN.",
  "featureList": [
    "300,000+ categorized financial instruments",
    "Hosted server, no installation required",
    "No API key, account or sign-in",
    "Search by ticker, name, ISIN, CUSIP or FIGI",
    "Understands accents and common synonyms",
    "Works with any MCP-compatible client"
  ]
}
</script>

{% include mcp-page-script.html %}
