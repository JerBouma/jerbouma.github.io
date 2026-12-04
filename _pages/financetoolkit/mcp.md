---
permalink: /projects/financetoolkit/mcp
title: Finance Toolkit MCP Server
seo_title: "Finance Toolkit MCP Server: Financial Data for Claude and AI"
seo_title_suffix: false
excerpt: "Connect Claude, ChatGPT, Cursor, VS Code or any other MCP client to the Finance Toolkit, hosted or on your own machine, and analyze stocks, financial statements, technical indicators and macro data in plain English."
description: "Open-source MCP server for stock analysis: 1400+ financial methods, valuation models, technical indicators and macro data in Claude, ChatGPT or Cursor."
classes: wide-sidebar
author_profile: false
layout: single
last_modified_at: 2026-10-05
redirect_from:
  - /mcp
  - /projects/financetoolkit/mcp-server
sidebar:
  nav: "financetoolkit-mcp"
  cta:
    label: Connect in Claude
    note: One-click install
    url: https://claude.ai/directory/financetoolkit
    icon: fas fa-robot
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

<div class="page-header-action notebook-viewer-actions"><a href="/projects/mcp-chat?server=ft"><i class="fas fa-comments"></i> Playground</a><a href="/projects/financetoolkit/docs"><i class="fas fa-book"></i> Documentation</a><a href="https://github.com/JerBouma/FinanceToolkit#mcp-server" target="_blank" rel="noopener"><i class="fab fa-github"></i> View on GitHub</a></div>

<div class="ft-hero ft-hero--compact">
  <div class="mcp-video-wrapper ft-hero__video">
    <video class="mcp-demo-video" autoplay muted playsinline controls preload="auto" width="1920" height="1080"
           poster="/assets/images/projects/financetoolkit-mcp-launch.jpg"
           aria-label="Questions answered with charts by the Finance Toolkit MCP server: every answer fully transparent and reproducible, 1400+ metrics, and it works with Claude, Copilot, Cursor and any other MCP client.">
      <source src="/assets/video/financetoolkit-mcp-launch.mp4" type="video/mp4">
    </video>
  </div>
  <div class="mcp-facts ft-hero__facts">
    <div class="mcp-fact"><strong>1400+</strong><span>metrics in 33 tools, plus 3 for search</span></div>
    <div class="mcp-fact"><strong>Calculated</strong><span>not recalled: the same number in any model</span></div>
    <div class="mcp-fact"><strong>Free</strong><span>hosted, or run locally; MIT-licensed</span></div>
    <div class="mcp-fact"><strong>Any client</strong><span>Claude, ChatGPT, Copilot, Cursor and more</span></div>
  </div>
</div>

Ask an AI assistant for Apple's return on invested capital and you will usually get a number. Whether it is right depends on what the model remembers from its training data, which of the several definitions it picked and whether the arithmetic held up along the way. Ask twice and you may get two different answers.

The Finance Toolkit MCP server takes the calculation out of the model's hands. It is an open-source [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) server that connects Claude, ChatGPT, GitHub Copilot, Cursor, Gemini and other assistants to the [Finance Toolkit](/projects/financetoolkit): current financial statements and market data, and 1400+ documented methods that turn them into ratios, valuations, risk metrics, technical indicators and macroeconomic series. The assistant decides what to calculate and explains the result; the numbers themselves come from code you can read.

## Why the Finance Toolkit MCP

There is a growing number of MCP servers for financial data, from the official Financial Modeling Prep and Yahoo Finance servers to dozens of community wrappers. Most of them expose raw API endpoints, such as a quote, an income statement or a list of prices, and leave the analysis to the language model. That is exactly where language models are least reliable.

<div class="mcp-compare">
<table>
<thead><tr><th><span class="visually-hidden">Aspect</span></th><th>Raw data servers</th><th>Finance Toolkit MCP</th></tr></thead>
<tbody>
<tr><th scope="row">What the assistant receives</th><td data-label="Raw data servers">Prices and financial statements</td><td data-label="Finance Toolkit MCP">Calculated ratios, models, risk metrics and indicators, plus the underlying data</td></tr>
<tr><th scope="row">Who does the arithmetic</th><td data-label="Raw data servers">The language model</td><td data-label="Finance Toolkit MCP">The open-source Finance Toolkit</td></tr>
<tr><th scope="row">Same question, two chats</th><td data-label="Raw data servers">Often two different numbers</td><td data-label="Finance Toolkit MCP">The same number</td></tr>
<tr><th scope="row">Definitions</th><td data-label="Raw data servers">Implicit, chosen by the model</td><td data-label="Finance Toolkit MCP"><a href="/projects/financetoolkit/docs">Documented</a> for every metric</td></tr>
<tr><th scope="row">Macroeconomic data</th><td data-label="Raw data servers">Rarely included</td><td data-label="Finance Toolkit MCP">60+ countries from the OECD, the Global Macro Database and FRED</td></tr>
</tbody>
</table>
</div>

The Finance Toolkit behind the server has been downloaded over 600,000 times and every formula is in the [documentation](/projects/financetoolkit/docs), so a number from a chat can be traced back to its calculation. I designed the 33 categorical tools so that small and large models alike use them reliably.

If you only need a quote or a headline number, a raw data server is fine. If you want to ask *"which of these banks is the most solvent, and why"* and get an answer you can defend, that is what I built this server for.

## What You Can Ask

You never have to name a tool or an indicator: ask in plain English and the assistant picks the right one. A few examples of what that covers:

<div class="mcp-uses">
  <div class="mcp-use"><i class="fas fa-building" aria-hidden="true"></i><h3>Company fundamentals</h3><p>"Which is more profitable, Apple or Microsoft, and does that change when you look at return on capital?"</p><span>profitability, efficiency, liquidity, solvency</span></div>
  <div class="mcp-use"><i class="fas fa-scale-balanced" aria-hidden="true"></i><h3>Valuation and credit</h3><p>"What growth is priced into Nvidia's share price based on a discounted cash flow?"</p><span>valuation, models (DCF, WACC, DuPont, Altman Z)</span></div>
  <div class="mcp-use"><i class="fas fa-shield-halved" aria-hidden="true"></i><h3>Performance and risk</h3><p>"Compare the Value at Risk and maximum drawdown of Berkshire Hathaway, Visa and Costco since 2020."</p><span>performance, risk, options</span></div>
  <div class="mcp-use"><i class="fas fa-chart-line" aria-hidden="true"></i><h3>Technical analysis</h3><p>"Is the semiconductor sector overbought? Check the RSI and moving averages of NVDA, AMD and ASML."</p><span>momentum, overlap, volatility, breadth</span></div>
  <div class="mcp-use"><i class="fas fa-earth-europe" aria-hidden="true"></i><h3>Macro and rates</h3><p>"How do real interest rates in the US and the Eurozone compare since the inflation peak?"</p><span>macroeconomics, rates, jobs, government, fixed income</span></div>
  <div class="mcp-use"><i class="fas fa-square-root-variable" aria-hidden="true"></i><h3>Econometrics</h3><p>"Regress Apple's weekly returns on its suppliers and peers. Which coefficients are significant?"</p><span>econometrics</span></div>
</div>

The [example conversations](#example-conversations) below show what that looks like for four larger questions, from an investment case to the economic cycle. For a single metric, its page in the [documentation](/projects/financetoolkit/docs) gives the formula behind it and a question to ask. To see more answers before you set anything up, the [Playground](/projects/mcp-chat?server=ft) has hundreds of example prompts with the answers the server gave, from a single ratio to a full comparison.



## Installation

The hosted server needs nothing installed: pick your assistant below, and the first time it uses the Finance Toolkit a browser page asks for your [FMP API key](/fmp){:target="_blank"}, once. To run it on your own machine instead, see the [local server](#local-clients) further down.

### Remote Server

<div class="mcp-main">
  <div class="mcp-main__card">
    <div class="mcp-main__head"><span class="mcp-main__icon"><i class="fas fa-robot" aria-hidden="true"></i></span><div><strong>Claude</strong><span>Claude.ai and Claude Desktop</span></div></div>
    <p>The Finance Toolkit is in Claude's connector directory. Open it, click <b>Connect</b> and enter your FMP API key.</p>
    <a class="mcp-main__btn" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener">Connect in Claude <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="#remote-claude-desktop">Or add it by hand as a custom connector</a>
  </div>
  <div class="mcp-main__card">
    <div class="mcp-main__head"><span class="mcp-main__icon"><i class="fas fa-comment-dots" aria-hidden="true"></i></span><div><strong>ChatGPT</strong><span>As a custom plugin</span></div></div>
    <ol class="mcp-main__steps">
      <li>Open Plugins, click <b>+</b> and choose <b>Add custom MCP server</b></li>
      <li>Paste the URL <button type="button" class="mcp-copy mcp-copy--chip" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy URL</span></button></li>
      <li>Choose <b>OAuth</b> and create it as a plugin</li>
    </ol>
    <a class="mcp-main__btn" href="https://chatgpt.com/plugins" target="_blank" rel="noopener">Open ChatGPT plugins <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="#remote-chatgpt">Full steps</a>
  </div>
</div>

<div class="mcp-clients">
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fas fa-i-cursor" aria-hidden="true"></i></span><strong>Cursor</strong><a class="mcp-client__guide" href="#remote-cursor">Steps</a></div>
    <a class="mcp-client__btn" href="cursor://anysphere.cursor-deeplink/mcp/install?name=finance-toolkit&config=eyJ1cmwiOiJodHRwczovL2ZpbmFuY2V0b29sa2l0Lmplcm9lbmJvdW1hLmNvbS9tY3AifQ%3D%3D">Add to Cursor <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
  </div>
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fab fa-microsoft" aria-hidden="true"></i></span><strong>VS Code</strong><a class="mcp-client__guide" href="#remote-vs-code">Steps</a></div>
    <a class="mcp-client__btn" href="https://vscode.dev/redirect/mcp/install?name=finance-toolkit&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Ffinancetoolkit.jeroenbouma.com%2Fmcp%22%7D">Add to VS Code <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
  </div>
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fas fa-terminal" aria-hidden="true"></i></span><strong>Claude Code</strong><a class="mcp-client__guide" href="#remote-claude-code">Steps</a></div>
    <button type="button" class="mcp-copy" data-copy="claude mcp add --transport http --scope user finance-toolkit https://financetoolkit.jeroenbouma.com/mcp" title="Copy the command"><code>claude mcp add --transport http --scope user finance-toolkit https://financetoolkit.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
  </div>
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fas fa-code" aria-hidden="true"></i></span><strong>Codex CLI</strong><a class="mcp-client__guide" href="#remote-codex">Steps</a></div>
    <button type="button" class="mcp-copy" data-copy="codex mcp add finance-toolkit --url https://financetoolkit.jeroenbouma.com/mcp" title="Copy the command"><code>codex mcp add finance-toolkit --url https://financetoolkit.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
  </div>
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fab fa-google" aria-hidden="true"></i></span><strong>Gemini CLI</strong><a class="mcp-client__guide" href="#remote-gemini">Steps</a></div>
    <button type="button" class="mcp-copy" data-copy="gemini mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp" title="Copy the command"><code>gemini mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
  </div>
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fas fa-plug" aria-hidden="true"></i></span><strong>Any other client</strong></div>
    <button type="button" class="mcp-copy" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the URL"><code>https://financetoolkit.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
  </div>
</div>

<div class="ft-tabs ft-tabs--guides" data-label="Step-by-step guide for" markdown="1">

<details class="ft-details" id="remote-claude-desktop" markdown="1">
  <summary><i class="fas fa-robot"></i> <h3>Claude (custom connector)</h3></summary>

  The [connector directory](https://claude.ai/directory/financetoolkit){:target="_blank"} is the quickest way in. To add the server by hand instead:

  1. Open **Claude Desktop** or [claude.ai](https://claude.ai){:target="_blank"} and go to **Customize → Connectors**.
  2. Click **+ Add** and select **Add custom connector**.
  3. Enter a name, e.g. *Finance Toolkit*, paste the URL and click **Continue**:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  4. Review the detected authentication settings. Claude detects that the server uses OAuth; leave that as it is and click **Continue**.
  5. Click **Add**. The first time Claude uses the connector, a browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once and the server remembers it.

  On a Team or Enterprise plan, an owner adds the connector once under **Organization settings → Connectors** (**Add → Custom → Web**), after which members click **Connect** next to it under **Customize → Connectors**.

</details>

<details class="ft-details" id="remote-claude-code" markdown="1">
  <summary><i class="fas fa-terminal"></i> <h3>Claude Code</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     claude mcp add --transport http --scope user finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
     ```
     `--scope user` makes the server available in every project; without it, it only applies to the current one.
  2. Start Claude Code, run `/mcp`, select *finance-toolkit* and choose **Authenticate**. The browser opens for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}. You can also run `claude mcp login finance-toolkit` from the terminal.

</details>

<details class="ft-details" id="remote-chatgpt" markdown="1">
  <summary><i class="fas fa-comment-dots"></i> <h3>ChatGPT</h3></summary>

  ChatGPT adds custom MCP servers as plugins. Whether you can add one depends on your plan, and in a Business or Enterprise workspace an admin may need to allow it.

  1. Open [Plugins](https://chatgpt.com/plugins){:target="_blank"}, click the **+** button and select **Add custom MCP server**.
  2. Enter a name, e.g. *Finance Toolkit*, and under **Connection** paste the URL:
     ```
     https://financetoolkit.jeroenbouma.com/mcp
     ```
  3. Choose **OAuth** as the authentication, review the warning and confirm.
  4. Select **Create as a plugin** and install it.
  5. In a chat, type `@` and select *Finance Toolkit*. The first time, a browser window asks for your [FMP API key](/fmp){:target="_blank"}; enter it once.

</details>

<details class="ft-details" id="remote-codex" markdown="1">
  <summary><i class="fas fa-code"></i> <h3>Codex CLI</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     codex mcp add finance-toolkit --url https://financetoolkit.jeroenbouma.com/mcp
     ```
  2. Authenticate with `codex mcp login finance-toolkit`, which opens the browser for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}.
  3. Start `codex` and the Finance Toolkit tools are available in every session.

</details>

<details class="ft-details" id="remote-vs-code" markdown="1">
  <summary><i class="fab fa-microsoft"></i> <h3>VS Code and GitHub Copilot</h3></summary>

  1. Open the **Command Palette** (`Cmd+Shift+P` / `Ctrl+Shift+P`) and run **MCP: Add Server**.
  2. Select **HTTP** as the server type.
  3. Enter the URL `https://financetoolkit.jeroenbouma.com/mcp` and the server ID *finance-toolkit*.
  4. Choose where to save it: **Global** makes it available in every workspace, **Workspace** only in the current one.
  5. When the server starts for the first time, VS Code asks you to sign in; the browser then asks for your [FMP API key](/fmp){:target="_blank"}.

</details>

<details class="ft-details" id="remote-cursor" markdown="1">
  <summary><i class="fas fa-i-cursor"></i> <h3>Cursor</h3></summary>

  Add the server to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` in your project, creating the file if needed:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "url": "https://financetoolkit.jeroenbouma.com/mcp"
      }
    }
  }
  ```

  Cursor picks the file up by itself. On the first tool call it opens the browser for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}.

</details>

<details class="ft-details" id="remote-windsurf" markdown="1">
  <summary><i class="fas fa-wind"></i> <h3>Devin Desktop (Windsurf)</h3></summary>

  Devin Desktop is the new name of Windsurf.

  1. Add the server to `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows), creating the file if needed:
     ```json
     {
       "mcpServers": {
         "finance-toolkit": {
           "url": "https://financetoolkit.jeroenbouma.com/mcp",
           "transport": "http"
         }
       }
     }
     ```
  2. In the Agents window, open **Customize → MCPs**, set **Install MCPs for** to **This computer** and switch the server on.
  3. Click **Authenticate** when the server asks for it; the browser then asks for your [FMP API key](/fmp){:target="_blank"}.

</details>

<details class="ft-details" id="remote-gemini" markdown="1">
  <summary><i class="fab fa-google"></i> <h3>Gemini CLI</h3></summary>

  1. Run the following command once in your terminal:
     ```bash
     gemini mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
     ```
     Alternatively, add the entry to `~/.gemini/settings.json` by hand:
     ```json
     {
       "mcpServers": {
         "finance-toolkit": {
           "httpUrl": "https://financetoolkit.jeroenbouma.com/mcp"
         }
       }
     }
     ```
  2. Start `gemini` and run `/mcp auth finance-toolkit`; the browser opens for the OAuth step where you enter your [FMP API key](/fmp){:target="_blank"}. `/mcp` shows whether the server is connected.

</details>

</div>

### Local Clients

The local server runs on your own machine through `uvx`, for clients that can start a local process (Claude.ai and ChatGPT can't, so they use the hosted server).

<div class="mcp-clients mcp-clients--two">
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fas fa-robot" aria-hidden="true"></i></span><strong>Claude Desktop</strong><a class="mcp-client__guide" href="#local-claude-desktop">Steps</a></div>
    <a class="mcp-client__btn" href="https://github.com/JerBouma/FinanceToolkit/releases/latest/download/financetoolkit.mcpb">Download the extension <i class="fas fa-download" aria-hidden="true"></i></a>
  </div>
  <div class="mcp-client">
    <div class="mcp-client__head"><span class="mcp-client__icon"><i class="fas fa-wand-magic-sparkles" aria-hidden="true"></i></span><strong>Any other client</strong></div>
    <button type="button" class="mcp-copy" data-copy="uvx --from &quot;financetoolkit[mcp]&quot; financetoolkit-mcp-setup" title="Copy the command"><code>uvx --from &quot;financetoolkit[mcp]&quot; financetoolkit-mcp-setup</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
  </div>
</div>

Double-click the extension and Claude Desktop asks for your FMP API key. The setup wizard does the same for every other client: it finds their config files and writes the entry, key included. To do it by hand, choose your client below and replace `FINANCIAL_MODELING_PREP_KEY` with your [FMP API key](/fmp){:target="_blank"}; the [API keys and environment variables](#local-api-keys) card covers the `.env` file option and the optional FRED key.

<div class="ft-tabs ft-tabs--guides" data-label="Step-by-step guide for" markdown="1">

<details class="ft-details" id="local-claude-desktop" markdown="1">
  <summary><i class="fas fa-robot"></i> <h3>Claude Desktop</h3></summary>

  The [Finance Toolkit extension](https://github.com/JerBouma/FinanceToolkit/releases/latest/download/financetoolkit.mcpb) installs with a double-click and asks for your FMP API key. To edit the config file by hand instead:

  Open **Settings → Developer → Edit Config** in Claude Desktop, add the entry inside `mcpServers` of `claude_desktop_config.json` and restart Claude Desktop. The file lives in:

  - macOS: `~/Library/Application Support/Claude/`
  - Windows: `%APPDATA%\Claude\`
  - Linux: `~/.config/Claude/`

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-claude-code" markdown="1">
  <summary><i class="fas fa-terminal"></i> <h3>Claude Code</h3></summary>

  Run the following command once in your terminal; `--scope user` makes the server available in every project:

  ```bash
  claude mcp add --env FINANCIAL_MODELING_PREP_API_KEY=FINANCIAL_MODELING_PREP_KEY --transport stdio --scope user finance-toolkit -- uvx --from "financetoolkit[mcp]" financetoolkit-mcp
  ```

  Or edit `~/.claude.json` (create it if needed) and merge the entry inside the top-level `mcpServers`:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-codex" markdown="1">
  <summary><i class="fas fa-code"></i> <h3>Codex CLI</h3></summary>

  Run the following command once in your terminal:

  ```bash
  codex mcp add finance-toolkit --env FINANCIAL_MODELING_PREP_API_KEY=FINANCIAL_MODELING_PREP_KEY -- uvx --from "financetoolkit[mcp]" financetoolkit-mcp
  ```

  Or add the entry to `~/.codex/config.toml`:

  ```toml
  [mcp_servers.finance-toolkit]
  command = "uvx"
  args = ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"]
  env = { FINANCIAL_MODELING_PREP_API_KEY = "FINANCIAL_MODELING_PREP_KEY" }
  ```

</details>

<details class="ft-details" id="local-vs-code" markdown="1">
  <summary><i class="fab fa-microsoft"></i> <h3>VS Code and GitHub Copilot</h3></summary>

  **Workspace**: create or edit `.vscode/mcp.json` in your workspace root. This file uses `servers` as the top-level key (not `mcpServers`):

  ```json
  {
    "servers": {
      "finance-toolkit": {
        "type": "stdio",
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

  **Global (all workspaces)**: create or edit `~/.copilot/mcp-config.json`, which uses `mcpServers`:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

<details class="ft-details" id="local-cursor" markdown="1">
  <summary><i class="fas fa-i-cursor"></i> <h3>Cursor</h3></summary>

  **Workspace**: create or edit `.cursor/mcp.json` in your workspace root:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

  **Global (all projects)**: create or edit `~/.cursor/mcp.json`:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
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
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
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
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

</details>

</div>

<details class="ft-details ft-details--warning" id="local-api-keys" markdown="1">
  <summary><i class="fas fa-key"></i> <h3>API keys and environment variables</h3></summary>

  In every snippet `uvx` is the *command* and the rest are *args*. The `env` block takes either `FINANCIAL_MODELING_PREP_API_KEY` with the key inline, or `FINANCETOOLKIT_ENV_FILE` with the path to a `.env` file that contains `FINANCIAL_MODELING_PREP_API_KEY=FINANCIAL_MODELING_PREP_KEY`; when both are present the inline key wins.

  A second key, `FRED_API_KEY`, is optional and free. Moody's US corporate bond yields need it. Most other US series come straight from their publishers without it, and a few go back further with it, such as nonfarm payrolls from 1939. The setup wizard picks it up automatically from your environment or `.env` file; [register for one here](https://fred.stlouisfed.org/docs/api/api_key.html){:target="_blank"}.

  `financetoolkit[mcp]` also installs the `econometrics` extra, so `statsmodels` and `linearmodels` come along and the `econometrics` tool works out of the box.

</details>

## Example Conversations

Four questions of the kind an analyst or portfolio manager would ask, each answered by Claude through the server. None of them is a single lookup: Claude decides which calculations it needs, chains them across tools and builds its conclusion on the results. Every number and chart below comes from a Finance Toolkit calculation, with data up to October 2, 2026.

The server returns the same calculated data to every model, and I designed its 33 categorical tools to be simple enough for smaller models as well: GPT-5 mini, Claude Haiku and similar models pick the right tools and report the same numbers. A larger model mostly adds depth, such as the follow-up calculations and caveats you see here.

A shorter, silent loop of the server at work:

<div class="mcp-video-wrapper">
  <video class="mcp-demo-video" autoplay muted playsinline loop preload="metadata"
         width="1280" height="720" poster="/assets/images/projects/FinanceToolkitMCP.webp">
    <source src="/assets/video/mcp-demo.mp4" type="video/mp4">
  </video>
</div>

<div class="ca-nav ca-nav--4">
  <a href="#ex-asml"><i class="fas fa-microchip" aria-hidden="true"></i>An investment case for ASML</a>
  <a href="#ex-bank-solvency"><i class="fas fa-landmark" aria-hidden="true"></i>Europe's most solid bank</a>
  <a href="#ex-us-cycle"><i class="fas fa-earth-americas" aria-hidden="true"></i>Where is the US cycle?</a>
  <a href="#ex-diversification"><i class="fas fa-shuffle" aria-hidden="true"></i>What really diversifies?</a>
</div>

<div class="mcp-show" id="ex-asml">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Build an investment case for ASML against Applied Materials, Lam Research and KLA: profitability, valuation, returns and risk. Is its premium justified?</p></div>
<div class="mcp-show__meta"><span><b>6</b> tool calls</span><span><b>4</b> companies</span><span><b>150+</b> calculated values</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What Claude calculated</summary><ol><li><code>profitability</code><span>Return on invested capital, 2020 to 2025</span></li><li><code>profitability</code><span>Gross margin, 2020 to 2025</span></li><li><code>valuation</code><span>EV/EBITDA, 2020 to 2026</span></li><li><code>valuation</code><span>Price-to-earnings, 2020 to 2026</span></li><li><code>performance</code><span>Annual returns since 2021, against the S&P 500</span></li><li><code>risk</code><span>Maximum drawdown since 2021</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-asml-quality" src="/assets/data/article-charts.json" label="ROIC and gross margin of ASML and peers" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-asml-price" src="/assets/data/article-charts.json" label="ROIC against EV/EBITDA" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-asml-valuation" src="/assets/data/article-charts.json" label="EV/EBITDA and P/E of ASML and peers over time" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-asml-annual" src="/assets/data/article-charts.json" label="Annual returns of ASML and peers" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcp-asml-risk" src="/assets/data/article-charts.json" label="Growth of a dollar and maximum drawdown" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> Claude's conclusion</p><p>ASML's premium has turned into a discount. It earned the highest return on invested capital of the four in 2025 (33.0%), yet trades at 27.6 times EBITDA, below KLA (30.7x) and Lam Research (34.8x). The market has rewarded the peers' cyclical recovery instead: a dollar in ASML at the start of 2021 grew to $3.93, against $8.42 for KLA and $7.70 for Lam. KLA stands out on quality and resilience, with the highest gross margin (60.9%) and the shallowest drawdown (−35%), but it has also re-rated the most since. ASML is the only one of the four whose valuation is lower today than in 2020.</p></div>
<div class="ca-nums"><span><b>33.0%</b>ASML ROIC 2025, the highest</span><span><b>27.6x vs 34.8x</b>EV/EBITDA, ASML vs Lam</span><span><b>$3.93 vs $8.42</b>$1 since 2021, ASML vs KLA</span></div>
</div>

<div class="mcp-show" id="ex-bank-solvency">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which of Europe's largest banks is the most solid, and does the market pay for it?</p></div>
<div class="mcp-show__meta"><span><b>5</b> tool calls</span><span><b>8</b> banks</span><span><b>100+</b> calculated values</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What Claude calculated</summary><ol><li><code>quality_models</code><span>Equity multiplier (total assets per unit of equity), 2021 to 2025</span></li><li><code>solvency</code><span>Debt to equity and debt service coverage</span></li><li><code>profitability</code><span>Return on equity, 2023 to 2025</span></li><li><code>valuation</code><span>Price to book, 2023 to 2025</span></li><li><code>market_data</code><span>Balance sheets, converted to US dollars</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-banks-lev" src="/assets/data/article-charts.json" label="Equity multiplier of eight European banks" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-banks-levtrend" src="/assets/data/article-charts.json" label="Equity multiplier since 2021" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-banks-value" src="/assets/data/article-charts.json" label="Return on equity against price to book" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-banks-pb" src="/assets/data/article-charts.json" label="Price to book since 2023" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcp-banks-roe" src="/assets/data/article-charts.json" label="Return on equity of eight European banks, 2023 against 2025" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> Claude's conclusion</p><p>UniCredit is the most solid bank of the group and the most profitable: the thickest equity buffer (an equity multiplier of 12.6x), the highest debt service coverage and a return on equity of 17.3%. The market does pay for it: UniCredit's price to book went from 0.61 in 2023 to 1.64, the highest of the group. The cheapest banks are cheap for a reason: BNP Paribas trades at 0.68 times book with a 9.2% return on equity and among the most leverage, Société Générale earns 7.2%.</p></div>
<div class="ca-nums"><span><b>12.6x</b>UniCredit equity multiplier, lowest</span><span><b>17.3%</b>UniCredit return on equity</span><span><b>1.64x vs 0.68x</b>price to book, UniCredit vs BNP</span></div>
</div>

<div class="mcp-show" id="ex-us-cycle">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Where is the US economy in the cycle? Look at the yield curve, inflation, the policy rate, unemployment and growth.</p></div>
<div class="mcp-show__meta"><span><b>5</b> tool calls</span><span><b>4</b> years of daily yields</span><span><b>1,100+</b> data points</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What Claude calculated</summary><ol><li><code>rates</code><span>US Treasury yield curve, daily since 2022</span></li><li><code>macroeconomics</code><span>Inflation rate</span></li><li><code>rates</code><span>Central bank policy rate</span></li><li><code>jobs</code><span>Unemployment rate</span></li><li><code>macroeconomics</code><span>Real GDP growth</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcp-macro-curve" src="/assets/data/article-charts.json" label="US 10-year minus 2-year Treasury spread" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-macro-rates" src="/assets/data/article-charts.json" label="US inflation against the policy rate" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-macro-real" src="/assets/data/article-charts.json" label="US unemployment and real GDP growth" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcp-macro-shape" src="/assets/data/article-charts.json" label="US Treasury curve shape and yield levels" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> Claude's conclusion</p><p>Late in the cycle, but not in recession. The yield curve inverted from July 2022 to September 2024, at its deepest −1.08 percentage points in July 2023, the classic recession signal. The recession never came: real GDP grew 2.5% to 2.9% a year in 2022 to 2024, and unemployment rose only gradually, from 3.6% to 4.4%. With inflation back at 1.9% in 2025 and the policy rate at 4.3%, the real policy rate is still clearly positive, which leaves the Fed room to ease. The curve is upward sloping again, at +0.45 percentage points, but at a higher level: the 10-year yield is 5.28%, up from 4.10% a year ago.</p></div>
<div class="ca-nums"><span><b>+0.45 pp</b>10y − 2y spread today</span><span><b>1.9%</b>inflation 2025</span><span><b>4.3%</b>policy rate 2025</span><span><b>4.4%</b>unemployment 2025</span></div>
</div>

<div class="mcp-show" id="ex-diversification">
<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>My portfolio is heavy in Nvidia and Microsoft. Which of JPMorgan, ExxonMobil and Johnson & Johnson actually diversifies it?</p></div>
<div class="mcp-show__meta"><span><b>3</b> tool calls</span><span><b>5</b> stocks plus the S&P 500</span><span><b>3</b> portfolios compared</span></div>
<details class="mcp-show__trace"><summary><i class="fas fa-list-check" aria-hidden="true"></i> What Claude calculated</summary><ol><li><code>performance</code><span>Correlation matrix of weekly returns, October 2023 to October 2026</span></li><li><code>performance</code><span>Quarterly returns</span></li><li><code>performance</code><span>Three equal-weighted portfolios built from the quarterly returns</span></li></ol></details>

<div class="mcp-show__grid">
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-div-corr" src="/assets/data/article-charts.json" label="Correlation matrix of weekly returns" %}</div>
<div class="mcp-show__cell">{% include ft-chart.html id="mcp-div-quarters" src="/assets/data/article-charts.json" label="Quarterly returns of NVDA, MSFT, XOM and JNJ" %}</div>
<div class="mcp-show__cell mcp-show__cell--wide">{% include ft-chart.html id="mcp-div-portfolios" src="/assets/data/article-charts.json" label="Equal-weighted portfolios with and without XOM and JNJ" %}</div>
</div>
<div class="mcp-show__verdict"><p class="mcp-show__label"><i class="fas fa-robot" aria-hidden="true"></i> Claude's conclusion</p><p>ExxonMobil and Johnson & Johnson are the real diversifiers; JPMorgan mostly adds more market exposure. JPMorgan moves with Nvidia (a correlation of 0.34) and with the market (0.63). ExxonMobil and J&amp;J are negatively correlated with both Nvidia and Microsoft and barely related to the S&amp;P 500. The quarters that matter confirm it: in the first quarter of 2025, Nvidia fell 19.3% and Microsoft 10.7% while ExxonMobil rose 11.6% and J&amp;J 15.6%, and in the first quarter of 2026 Microsoft lost 23.3% while ExxonMobil gained 41.9%. Claude then builds the portfolios: adding the two halves the volatility of quarterly returns (8.8% against 18.8%) and limits the worst quarter to −2.2% instead of −15.0%, for a lower but still strong return ($2.51 against $3.06 per dollar since late 2023).</p></div>
<div class="ca-nums"><span><b>−0.23</b>MSFT and XOM correlation</span><span><b>0.63</b>JPM and S&amp;P 500 correlation</span><span><b>−2.2% vs −15.0%</b>worst quarter, diversified vs tech only</span></div>
</div>

## FAQ

The questions that come up most often about the server, its data sources and how it compares to other financial MCP servers. Anything missing? Open an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

<details class="ft-details" markdown="1">
  <summary><h3>Is the Finance Toolkit MCP server free?</h3></summary>

  Yes. The server and the [Finance Toolkit](/projects/financetoolkit) it is built on are open source under the MIT license (see the [repository](https://github.com/JerBouma/FinanceToolkit){:target="_blank"}) and the hosted server is free to use. The only thing you need is a [Financial Modeling Prep API key](/fmp){:target="_blank"}; the free plan is enough to try the server, and the paid plans add full history, all exchanges and higher request limits.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Can I try it before setting it up?</h3></summary>

  Yes, in the [Playground](/projects/mcp-chat?server=ft). It replays the answers the server gave to hundreds of example prompts, with the tool calls, the formulas and the charts. These are saved answers, not live data: for your own questions, add the server to your assistant as described under [Installation](#installation).

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Which AI assistants and clients does it work with?</h3></summary>

  Any client that speaks the Model Context Protocol. There are step-by-step cards for Claude, Claude Code, ChatGPT, Codex CLI, VS Code, Cursor, Devin Desktop (Windsurf) and Gemini CLI under [Remote Server](#remote-server) and [Local Clients](#local-clients); other clients work the same way with the URL or the `uvx` command from those cards.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>How do I add the server to my client?</h3></summary>

  For the remote server, give your client the URL and enter your FMP API key on the OAuth page that opens the first time:

  ```
  https://financetoolkit.jeroenbouma.com/mcp
  ```

  Clients with a command line take it in one go, for example Claude Code:

  ```bash
  claude mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
  ```

  For the local server, let the wizard write the config entry for you:

  ```bash
  uvx --from "financetoolkit[mcp]" financetoolkit-mcp-setup
  ```

  The exact steps and settings dialogs per client are in the [Remote Server](#remote-server) and [Local Clients](#local-clients) cards.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Do I need to install Python?</h3></summary>

  No. The [remote server](#remote-server) needs nothing installed. The [local server](#local-clients) runs through [uv](https://docs.astral.sh/uv/getting-started/installation/){:target="_blank"}, which downloads the right Python and the package by itself, so even then you never install Python or run `pip` yourself.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Can I run the server locally?</h3></summary>

  Yes. Run the setup wizard and pick your client, it writes the config entry including your API key:

  ```bash
  uvx --from "financetoolkit[mcp]" financetoolkit-mcp-setup
  ```

  Or add the entry to your client's MCP config by hand:

  ```json
  {
    "mcpServers": {
      "finance-toolkit": {
        "command": "uvx",
        "args": ["--from", "financetoolkit[mcp]", "financetoolkit-mcp"],
        "env": { "FINANCIAL_MODELING_PREP_API_KEY": "FINANCIAL_MODELING_PREP_KEY" }
      }
    }
  }
  ```

  Config file locations per client are in the [Local Clients](#local-clients) cards, the `.env` file option and the optional FRED key in the [API keys and environment variables](#local-api-keys) card, and Claude Desktop users can skip all of this with the [MCPB bundle](#local-claude-desktop).

  To host the server yourself over HTTP, start it with `MCP_TRANSPORT=streamable-http`. Every request stands on its own, so a conversation that resumes after a pause doesn't lose its connection. With `FINANCIAL_MODELING_PREP_API_KEY` set on the server, callers still sign in or bring their own key, unless you also set `FT_MCP_ALLOW_ANONYMOUS=1` to let them use yours.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>Is my Financial Modeling Prep API key stored on the server?</h3></summary>

  No. During the OAuth login your key is sealed inside a signed token that your MCP client holds and sends with every request; the server reads it for the duration of that request and never writes it to disk or a database. That token lasts 24 hours and your client renews it with a refresh token that lasts 90 days, so a client in use stays signed in. The full flow is on the [Under the Hood](/projects/financetoolkit/mcp/architecture#oauth-21-and-api-key-resolution) page.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>What data does the server cover?</h3></summary>

  Company data comes from [Financial Modeling Prep](/fmp){:target="_blank"}: historical prices, financial statements, profiles, ESG scores and estimates for stocks and ETFs on exchanges worldwide, subject to your FMP plan. Macroeconomic data comes from the OECD and, optionally, [FRED](https://fred.stlouisfed.org/docs/api/api_key.html){:target="_blank"}. [Which tools does the server expose?](#faq-tools) lists what is computed on top of that, and the [Finance Toolkit documentation](/projects/financetoolkit/docs) describes every metric and model in detail.

</details>

<details class="ft-details" id="faq-tools" markdown="1">
  <summary><h3>Which tools does the server expose?</h3></summary>

  The 1400+ Finance Toolkit methods are grouped into 33 categorical tools, each taking an `indicator` parameter that selects the exact metric (e.g. `valuation` with `indicator='get_price_to_earnings_ratio'`), plus three search tools to navigate them. You never pick these by hand: the assistant chooses the tool and indicator from your plain-English question. Equity tools accept `tickers` (e.g. `'AAPL,MSFT'`), macro tools accept `countries` (e.g. `'United States,Germany'`), and all accept `start_date`, `end_date` and `quarterly`. `indicator` also takes a list of up to five indicators of the same tool, each answered under its own name as if it were asked alone. When the assistant asks a tool for an indicator that belongs to another tool, the tool that has it answers, with a note.

| Category | Tool | Description |
|:---|:---|:---|
| Fundamentals | `discovery` | Stock and ETF screener, gainers/losers, most active |
| Fundamentals | `market_data` | Historical prices, financial statements, company profile, real-time quote |
| Fundamentals | `environment` | ESG scores, carbon footprint, renewable energy usage |
| Fundamentals | `performance` | Sharpe ratio, Sortino ratio, Alpha, Beta, CAPM, Fama-French, Carhart, market timing, minimum track record length |
| Fundamentals | `risk` | Value at Risk, CVaR, VaR backtests, drawdowns, skewness, kurtosis, L-moments, tail indexes, Hurst exponent |
| Fundamentals | `volatility_models` | GARCH models with forecasts and simulations, realized variance and jump tests, HAR-RV forecast, EWMA volatility |
| Fundamentals | `market_liquidity` | Amihud illiquidity, price impact, Roll and bid-ask spreads, share turnover, VPIN, idiosyncratic volatility |
| Fundamentals | `systemic_risk` | Copulas, tail dependence, CoVaR, marginal expected shortfall, SRISK, absorption ratio, financial turbulence |
| Fundamentals | `options` | Black-Scholes pricing, binomial tree, Greeks, implied volatility, exotic options |
| Portfolios and ETFs | `etf` | ETF holdings, sector and country weightings, overlap, concentration, tracking error, premium or discount to NAV |
| Portfolios and ETFs | `portfolio` | Optimal weights (minimum variance, maximum Sharpe, risk parity, HRP, HERC, nested clustered optimization, Black-Litterman, Michaud resampling and more), efficient frontier, walk-forward backtests, discrete allocation, stress tests, look-through exposure, Brinson attribution |
| Portfolios and ETFs | `portfolio_performance` | Value, returns, positions and money-weighted return of a portfolio from its transactions, holdings, weights or a classic preset such as 60/40 |
| Econometrics | `econometrics` | Regression (OLS to panels, IV, Fama-MacBeth, cointegrating), VAR with lag selection, VECM, ARIMA and exponential smoothing forecasts, seasonal and trend-cycle decompositions, spectral density, local projections, regimes, connectedness, and how unusual a level, a move or a streak is, also for the indicators of other tools |
| Econometrics | `statistical_tests` | Unit root, bubble and cointegration tests, Granger causality, normality, runs, BDS, variance ratio and long memory tests, structural breaks, forecast comparisons and specification tests |
| Econometrics | `causal_inference` | Difference-in-differences, event studies, synthetic control, regression discontinuity, propensity score matching |
| Ratios and Models | `efficiency` | Asset/inventory turnover, days of sales outstanding, cash conversion cycle |
| Ratios and Models | `liquidity` | Current ratio, quick ratio, cash ratio, working capital |
| Ratios and Models | `profitability` | Gross/net/operating margin, ROE, ROA, ROIC, ROCE |
| Ratios and Models | `solvency` | Debt-to-equity, interest coverage, net debt to EBITDA |
| Ratios and Models | `valuation` | P/E, EPS, EV/EBITDA, P/B, P/S, dividend yield, free cash flow yield, market cap to GDP |
| Ratios and Models | `models` | DCF and other valuation models (dividend discount, residual income, APV, reverse DCF), EVA, Tobin's Q, normalized earnings, relative valuation, analyst forecasts, FCFF/FCFE |
| Ratios and Models | `cost_of_capital` | WACC, optimal capital structure, unlevered and bottom-up beta, Fama-French cost of equity, implied cost of capital |
| Ratios and Models | `distress_models` | Altman Z-Score, Ohlson O-Score, Merton distance to default, synthetic credit rating, financial constraint indexes, with their zones |
| Ratios and Models | `quality_models` | Piotroski F-Score, Beneish M-Score, Quality Minus Junk, accruals and earnings quality, DuPont analysis, growth rates, magic formula, rule of 40 |
| Technical Indicators | `momentum` | RSI, MACD, Stochastic oscillator, Williams %R, Aroon |
| Technical Indicators | `overlap` | Moving averages (simple, exponential, weighted, Hull and more), Bollinger Bands, Keltner Channels |
| Technical Indicators | `volatility` | Average True Range, True Range, volatility series |
| Technical Indicators | `breadth` | McClellan oscillator, OBV, Advance/Decline line, Chaikin |
| Macro and Fixed Income | `macroeconomics` | GDP, CPI, inflation, purchasing power, producer, export and import prices, commodity prices, ship transits through chokepoints, trade balances, investment, consumption |
| Macro and Fixed Income | `government` | Government debt, deficit, expenditure (also by function), interest expenditure, revenue, tax rates |
| Macro and Fixed Income | `jobs` | Unemployment, population, poverty, income inequality |
| Macro and Fixed Income | `rates` | Central bank rates, government bond yields, EURIBOR, US Treasury par yield curve, TIPS real yields, nominal yields split into real yield and breakeven inflation |
| Macro and Fixed Income | `fixed_income` | Every US Treasury and thousands of corporate bonds: price, YTM, duration, convexity, Z-spread, key rate duration, par/forward rates, issuer spreads at fixed maturities, mortgage payments and amortization |
| Search | `search_metric_categories` | Lists all categories and the number of tools each contains |
| Search | `search_by_category` | Lists every metric available within a given category |
| Search | `search_metrics` | Finds the right tool and indicator for a question, in analyst wording ("how expensive is the stock", "bankruptcy risk", "option greeks"), abbreviations such as P/E or VaR, and with typos. Every hit comes as a ready call line, and the exact name of an indicator gives its full description and parameters |

  Looking up a ticker by company name or ISIN is left to the [Finance Database MCP server](/projects/financedatabase/mcp), which searches 300,000+ instruments and pairs naturally with this one.

  Each tool wraps dozens of underlying Finance Toolkit functions; the [Finance Toolkit documentation](/projects/financetoolkit/docs) describes every metric, model and parameter that can be reached through them, each with an example question. To explore interactively, run `uvx --from "financetoolkit[mcp]" financetoolkit-mcp-inspector`.

</details>

<details class="ft-details" id="faq-answers" markdown="1">
  <summary><h3>What does an answer from the server look like?</h3></summary>

  Each answer is a compact table, `columns` with the field names and `rows` with the values, with rates and ratios as decimals (`0.05` is 5%). It is kept small enough for an assistant to read:

  - `limit` works like head and tail: `5` returns the first five periods, `-5` the last five. With several tickers in rows, it takes them per ticker.
  - `show_columns` keeps only the fields you name, in any casing.
  - `sample` (`weekly`, `monthly`, `quarterly` or `yearly`) keeps the last row of every period of a daily answer, so a 200-day moving average can be read once a week. It works together with `limit`.
  - `rebase_to` indexes a time series to 100 at its average over a base period: a year, a month, a day or a range such as `'2019-2020'`.
  - The `performance`, `risk`, `volatility_models`, `market_liquidity`, `systemic_risk`, `models`, `cost_of_capital`, `distress_models`, `quality_models` and `portfolio` tools take `risk_free_rate`: the US Treasury yield to use, `13w` (the 13-week bill), `5y`, `10y` (the default) or `30y`.
  - An answer over 60,000 characters is cut to its most recent rows, with a note on how to narrow the request.
  - Earnings call transcripts come back in full, one company and one fiscal period per call.
  - Parameters that make a call very large are capped, such as 10,000 simulated draws or a backtest lookback of 504 days; a call over a limit is refused with the limit. On the hosted server a call stops after 180 seconds and each user has at most three calls running at a time.
  - Notes in `_notes` say what was left out, ignored, assumed or converted: tickers without data, unknown columns, data that only exists yearly, a sample yield curve, assumed bond inputs, fiscal years mapped to calendar years and currency conversion.
  - `_sources` names the publishers the data comes from, such as the IMF, Eurostat or Financial Modeling Prep.
  - `rank=true` ranks the tickers or countries within every period, from the highest value to the lowest, with how far each stands from its neighbour.

  The server also sends instructions to the assistant when it connects, so it knows how to find the right tool with `search_metrics` before it starts.

</details>

<details class="ft-details" markdown="1">
  <summary><h3>How is this different from the Financial Modeling Prep or Yahoo Finance MCP servers?</h3></summary>

  Those servers return raw data and leave the calculations to the language model. The Finance Toolkit MCP computes 1400+ metrics, ratios, models and indicators with the open-source [Finance Toolkit](/projects/financetoolkit) code, so the numbers are consistent, documented and reproducible regardless of which model you use. [Why the Finance Toolkit MCP](#why-the-finance-toolkit-mcp) goes into this in more depth.

</details>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is the Finance Toolkit MCP server free?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. The server and the Finance Toolkit it is built on are open source under the MIT license (see the repository) and the hosted server is free to use. The only thing you need is a Financial Modeling Prep API key; the free plan is enough to try the server, and the paid plans add full history, all exchanges and higher request limits."
      }
    },
    {
      "@type": "Question",
      "name": "Can I try it before setting it up?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, in the Playground. It replays the answers the server gave to hundreds of example prompts, with the tool calls, the formulas and the charts. These are saved answers, not live data: for your own questions, add the server to your assistant as described under Installation."
      }
    },
    {
      "@type": "Question",
      "name": "Which AI assistants and clients does it work with?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Any client that speaks the Model Context Protocol. There are step-by-step cards for Claude, Claude Code, ChatGPT, Codex CLI, VS Code, Cursor, Devin Desktop (Windsurf) and Gemini CLI under Remote Server and Local Clients; other clients work the same way with the URL or the uvx command from those cards."
      }
    },
    {
      "@type": "Question",
      "name": "How do I add the server to my client?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "For the remote server, give your client the URL and enter your FMP API key on the OAuth page that opens the first time: https://financetoolkit.jeroenbouma.com/mcp Clients with a command line take it in one go, for example Claude Code: claude mcp add --transport http finance-toolkit https://financetoolkit.jeroenbouma.com/mcp For the local server, let the wizard write the config entry for you: uvx --from \"financetoolkit[mcp]\" financetoolkit-mcp-setup The exact steps and settings dialogs per client are in the Remote Server and Local Clients cards."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need to install Python?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. The remote server needs nothing installed. The local server runs through uv, which downloads the right Python and the package by itself, so even then you never install Python or run pip yourself."
      }
    },
    {
      "@type": "Question",
      "name": "Can I run the server locally?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Run the setup wizard and pick your client, it writes the config entry including your API key: uvx --from \"financetoolkit[mcp]\" financetoolkit-mcp-setup Or add the entry to your client's MCP config by hand: { \"mcpServers\": { \"finance-toolkit\": { \"command\": \"uvx\", \"args\": [\"--from\", \"financetoolkit[mcp]\", \"financetoolkit-mcp\"], \"env\": { \"FINANCIAL_MODELING_PREP_API_KEY\": \"FINANCIAL_MODELING_PREP_KEY\" } } } } Config file locations per client are in the Local Clients cards, the .env file option and the optional FRED key in the API keys and environment variables card, and Claude Desktop users can skip all of this with the MCPB bundle."
      }
    },
    {
      "@type": "Question",
      "name": "Is my Financial Modeling Prep API key stored on the server?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. During the OAuth login your key is sealed inside a signed token that your MCP client holds and sends with every request; the server reads it for the duration of that request and never writes it to disk or a database. That token lasts 24 hours and your client renews it with a refresh token that lasts 90 days, so a client in use stays signed in. The full flow is on the Under the Hood page."
      }
    },
    {
      "@type": "Question",
      "name": "What data does the server cover?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Company data comes from Financial Modeling Prep: historical prices, financial statements, profiles, ESG scores and estimates for stocks and ETFs on exchanges worldwide, subject to your FMP plan. Macroeconomic data comes from the OECD and, optionally, FRED. The question on which tools the server exposes lists what is computed on top of that, and the Finance Toolkit documentation describes every metric and model in detail."
      }
    },
    {
      "@type": "Question",
      "name": "Which tools does the server expose?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The 1400+ Finance Toolkit methods are grouped into 33 categorical tools, each taking an indicator parameter that selects the exact metric, plus three search tools to navigate them: discovery, market_data, environment, performance, risk, volatility_models, market_liquidity, systemic_risk, options, econometrics, statistical_tests, causal_inference, etf, portfolio, portfolio_performance, efficiency, liquidity, profitability, solvency, valuation, models, cost_of_capital, distress_models, quality_models, momentum, overlap, volatility, breadth, macroeconomics, government, jobs, rates, fixed_income, search_metric_categories, search_by_category and search_metrics. The assistant chooses the tool and indicator from your plain-English question; equity tools accept tickers, macro tools accept countries, and all accept start_date, end_date and quarterly. indicator also takes a list of up to five indicators of the same tool, and an indicator asked of the wrong tool is answered by the tool that has it, with a note. Looking up a ticker by name or ISIN is left to the Finance Database MCP server."
      }
    },
    {
      "@type": "Question",
      "name": "What does an answer from the server look like?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Each answer is a compact table of columns and rows, with rates and ratios as decimals (0.05 is 5%), kept small enough for an assistant to read. limit works like head and tail (5 returns the first five periods, -5 the last five, per ticker when tickers are rows), show_columns keeps only the fields you name, sample keeps the last row of every week, month, quarter or year of a daily answer, rebase_to indexes a time series to 100 over a base period, an answer over 60,000 characters is cut to its most recent rows with a note on how to narrow the request, and earnings call transcripts come back in full, one company and one fiscal period per call. The performance, risk, models and portfolio tools take risk_free_rate ('13w', '5y', '10y' or '30y'). Very large calls are refused with the limit, and on the hosted server a call stops after 180 seconds with at most three calls per user at a time. Notes say what was left out, ignored, assumed or converted, and _sources names the publishers the data comes from. rank=true ranks the tickers or countries within every period. The server also sends instructions to the assistant when it connects."
      }
    },
    {
      "@type": "Question",
      "name": "How is this different from the Financial Modeling Prep or Yahoo Finance MCP servers?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Those servers return raw data and leave the calculations to the language model. The Finance Toolkit MCP computes 1400+ metrics, ratios, models and indicators with the open-source Finance Toolkit code, so the numbers are consistent, documented and reproducible regardless of which model you use. Why the Finance Toolkit MCP goes into this in more depth."
      }
    }
  ]
}
</script>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Finance Toolkit MCP Server",
  "alternateName": "FinanceToolkit MCP",
  "url": "https://www.jeroenbouma.com/projects/financetoolkit/mcp",
  "applicationCategory": "FinanceApplication",
  "operatingSystem": "Any",
  "softwareVersion": "2.2.0",
  "license": "https://github.com/JerBouma/FinanceToolkit/blob/main/LICENSE",
  "codeRepository": "https://github.com/JerBouma/FinanceToolkit",
  "installUrl": "https://financetoolkit.jeroenbouma.com/mcp",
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
  "description": "Open-source Model Context Protocol server that gives Claude, ChatGPT, Cursor, VS Code and other AI assistants access to 1400+ financial analysis methods: ratios, valuation models, technical indicators, risk metrics and macroeconomic data.",
  "featureList": [
    "1400+ financial methods, models and indicators",
    "Hosted server, no installation required",
    "OAuth 2.1 with PKCE, API key never stored",
    "Macroeconomic data for 60+ countries",
    "Works with any MCP-compatible client"
  ]
}
</script>

{% include mcp-page-script.html %}

{% include ft-charts-script.html %}
