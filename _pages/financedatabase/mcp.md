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

<div class="page-header-action"><a href="/projects/mcp-chat?server=fd"><i class="fas fa-comments"></i> Playground</a><a href="/projects/financedatabase/explorer"><i class="fas fa-magnifying-glass"></i> Database Explorer</a><a href="https://github.com/JerBouma/FinanceDatabase#mcp-server" target="_blank" rel="noopener"><i class="fab fa-github"></i> View on GitHub</a></div>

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

## What You Can Ask

You never have to name a tool or a filter value: ask in plain English and the assistant looks up the valid options and picks the right tool. A few examples of what that covers:

<div class="mcp-uses">
  <div class="mcp-use"><i class="fas fa-building" aria-hidden="true"></i><h3>Screen companies</h3><p>"Which Dutch technology companies are Large or Mega Cap?"</p><span>equities by country, sector, industry, exchange and market cap</span></div>
  <div class="mcp-use"><i class="fas fa-fingerprint" aria-hidden="true"></i><h3>Find a symbol</h3><p>"Which ticker belongs to ISIN US0378331005, and where is it listed?"</p><span>search by ticker, name, ISIN, CUSIP or FIGI</span></div>
  <div class="mcp-use"><i class="fas fa-layer-group" aria-hidden="true"></i><h3>ETFs</h3><p>"What bond ETFs does Vanguard list in the US?"</p><span>by category, issuer, currency and exchange</span></div>
  <div class="mcp-use"><i class="fas fa-earth-europe" aria-hidden="true"></i><h3>Listings and exchanges</h3><p>"On which European exchanges do the large chipmakers trade?"</p><span>exchanges, market identifier codes, primary listings</span></div>
  <div class="mcp-use"><i class="fas fa-chart-area" aria-hidden="true"></i><h3>Indices, currencies and crypto</h3><p>"Which currency pairs quote against the Swiss franc?"</p><span>indices, currency pairs and cryptocurrencies</span></div>
  <div class="mcp-use"><i class="fas fa-list-ul" aria-hidden="true"></i><h3>Explore the categories</h3><p>"Which industries are there in the Health Care sector?"</p><span>every valid value of a filter, narrowed by other filters</span></div>
</div>

The [example conversations](#example-conversations) below show what that looks like for four questions, with the real results. The [Playground](/projects/mcp-chat?server=fd) has more of them, with the answers the server gave, so you can see what comes back before you set anything up.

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

### Self-Hosting

To serve the database to a team or to a browser-based client, run the server over HTTP:

```bash
uvx --from "financedatabase[mcp]" financedatabase-mcp --transport streamable-http --port 8000
```

The repository also includes a `Dockerfile` and `docker-compose.yml`: `docker compose up -d` starts the server at `http://localhost:8000/mcp` and keeps the downloaded database in a volume. `/health` answers health checks, and with `FD_MCP_ANALYTICS=1` the server also publishes anonymous usage totals at `/stats`. The [architecture page](/projects/financedatabase/mcp/architecture#transports-and-self-hosting) has the details.

## Example Conversations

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

  Every filter accepts several comma-separated values and understands the names people actually use: accents are optional and common synonyms work, so "Holland", "USA", "Tech", "Healthcare" or "megacap" find the right category. Every asset class tool also takes a free-text query on symbol and name. Results come back as compact tables of 25 rows by default and at most 200, with a note on how to get the next page, so no answer ever floods the conversation. A value that still doesn't match returns a suggestion: ask for the country "Netherland" and the server answers "Did you mean 'Netherlands'?". The [architecture page](/projects/financedatabase/mcp/architecture) explains how it works under the hood.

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
