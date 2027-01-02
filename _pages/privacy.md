---
title: Privacy Policy
description: What data jeroenbouma.com and my own tools collect, including the hosted Finance Toolkit and Finance Database MCP servers and my uploader for YouTube (through the YouTube API Services) and Instagram, and how to reach me about it.
permalink: /privacy
redirect_from:
  - /privacy-policy
layout: single
classes: custom-document
author_profile: false
---

**Effective date:** 2 January 2027

This page explains what data this website (jeroenbouma.com) and my own tools collect and what I do with it. In short: the site has no accounts, forms or comments, the hosted MCP servers keep no accounts (the Finance Toolkit one stores no API keys), I don't sell or share data, and my uploader only works with my own YouTube channel and Instagram account.

## This website

**Hosting.** The site is hosted on [GitHub Pages](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) and served through [Cloudflare](https://www.cloudflare.com/privacypolicy/). Like any web server, they process technical data such as your IP address, browser and the page you request to deliver the site and protect it against abuse. I don't have access to those logs.

**Plausible Analytics.** I count visits with [Plausible](https://plausible.io/data-policy), which I run on my own server (plausible.jeroenbouma.com). It uses no cookies and stores no personal data: it records the page, the referring site, the country, the device type and clicks on links, such as those to my projects and profiles. I use these numbers to see which pages people read. In the [Playground](/playground) it also records the question you type and the answer it led to, so I can see which answers are missing. It doesn't record who typed it, and email addresses, links and long numbers are taken out before the question is sent.

**Google Analytics.** The site also uses Google Analytics, which sets cookies (such as `_ga`) to tell repeat visits apart and sends your IP address and browser details to Google. I only look at the aggregate statistics. Google's handling of this data is covered by the [Google Privacy Policy](https://policies.google.com/privacy), and you can opt out with the [Google Analytics opt-out add-on](https://tools.google.com/dlpage/gaoptout) or by blocking cookies in your browser.

**Content from other services.** Pages load scripts from jsDelivr. The site search runs in your browser, so what you type into it is never sent anywhere. On the Appearances and Insights pages, video thumbnails load from YouTube. On the Appearances page a video only loads from YouTube when you press play, after which YouTube's own policies apply. Each of these services receives your IP address when your browser fetches from it.

**Your browser.** The site remembers whether you chose the light or dark theme in your browser's local storage. That setting never leaves your device.

**Affiliate link.** The link at jeroenbouma.com/fmp sends you to Financial Modeling Prep with my discount code. Plausible counts that visit; after that, Financial Modeling Prep's own privacy policy applies.

## Finance Toolkit MCP Server

The hosted [Finance Toolkit MCP server](/projects/financetoolkit/mcp) at financetoolkit.jeroenbouma.com/mcp lets AI assistants such as Claude calculate financial data with the Finance Toolkit. It works with your own API keys and keeps no accounts.

- **What it accesses.** You sign in through an OAuth page where you enter your Financial Modeling Prep API key. During sign-in the key stays in the server's memory for at most 5 minutes. After that it only travels inside your access and refresh tokens, encrypted with a server secret. The server writes no keys to disk. Access tokens last 24 hours and refresh tokens 90 days.
- **What it stores.** Usage counts: the calls and failures per tool and indicator, the calls per day and the calls per app. The app is Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf, Gemini or "Other", taken from the name and redirect address an app registers when you sign in; any name outside that list is stored as "Other". These are totals per app, not per user. Per user it keeps a call count and the date of the first call, under a pseudonym: a keyed hash of the Financial Modeling Prep key, from which the key can't be recovered. It stores no IP addresses, tickers or other arguments. Public data fetched from FRED, the OECD, Yahoo Finance and other open sources is cached and shared between users. Financial Modeling Prep data is fetched live with your own key and isn't cached to disk.
- **Logs.** The web server logs each request with the client's IP address, the path and the status. Keys are redacted from all logs. Tool arguments are sent in the request body and aren't logged. Requests reach the server through [Cloudflare](https://www.cloudflare.com/privacypolicy/), which processes your IP address to deliver them and protect the server against abuse.
- **Public statistics.** [financetoolkit.jeroenbouma.com/stats](https://financetoolkit.jeroenbouma.com/stats) shows totals only: the total number of calls, the number of users, the calls per day, the calls per app and the most used tools. It has no figures per user.
- **Third parties.** Your Financial Modeling Prep key and the tickers you ask about go to Financial Modeling Prep. The series you ask about go to the Federal Reserve Bank of St. Louis with the server's own FRED key. Tickers and series go to Yahoo Finance and the official statistics sources without any key. Nothing is sold or shared for any other purpose.
- **How long data is kept.** Your Financial Modeling Prep key stays in the server's memory for at most 5 minutes during sign-in. After that it exists only inside your access token (valid 24 hours) and refresh token (valid 90 days), encrypted with a server secret, and is gone when they expire. It is written to no disk. The usage counts (calls per tool, indicator, day and app, and per user a call count and the date of the first call under a pseudonym) are totals that are kept as long as the server runs, and they contain no key, IP address or ticker. The web server's request logs (IP address, path, status) are kept in a rotating log of at most 30 MB, so they cover the most recent requests only, and they are also removed whenever the server is redeployed. Cached public data (FRED, OECD, Yahoo Finance and other open sources) is kept until its refresh interval has passed and is then replaced. Financial Modeling Prep data is not cached to disk. Removing the connector ends the access at once.
- **Deleting your data.** There is no account to delete. Removing the connector in your AI assistant ends the access, and the tokens expire on their own.

## Finance Database MCP Server

The hosted [Finance Database MCP server](/projects/financedatabase/mcp) at financedatabase.jeroenbouma.com/mcp lets AI assistants such as Claude and ChatGPT search the Finance Database. It needs no sign-in, no API key and keeps no accounts.

- **What it receives.** The name of the tool and its arguments, for example a country or sector filter or a ticker to search for. It does not receive your conversation or any other content from your assistant. What your assistant does with your conversation is covered by its provider's own privacy policy.
- **Logs.** The server keeps standard technical logs of requests (time, path and response status) and, when a tool call fails, the error message, which can include the filter value that caused it. They are used only to keep the server running and to fix problems.
- **Usage statistics.** The server counts how often each tool is called per day, how often calls fail or are refused for invalid input, how long they take, which app the calls come from (Claude, ChatGPT, Cursor and so on; only that app name is kept) and how many different users make calls. To tell users apart it combines your IP address and your client's user agent into a keyed hash with a secret only the server holds, and keeps only that pseudonymous code, never the address or user agent themselves.
- **Public statistics.** [financedatabase.jeroenbouma.com/stats](https://financedatabase.jeroenbouma.com/stats) shows totals only, with no arguments, IP addresses, codes or other information about who made a call.
- **Third parties.** Requests reach the server through Cloudflare, which processes them, including your IP address, as described in [Cloudflare's privacy policy](https://www.cloudflare.com/privacypolicy/).
- **How long data is kept.** The logs are kept in three files of at most 10 MB, so only recent requests are kept, and they are removed when the server's container is recreated, which happens at every update. The usage counts are totals that are kept on the server and carry over from one update to the next. They contain no arguments, IP addresses or other information about who made a call.
- **Deleting your data.** There is no account to delete, and your conversations never reach the server. Removing the connector in your AI assistant ends the access.

## YouTube and Instagram {#youtube-api-services}

I publish the Finance Toolkit's daily videos and weekly posts to its own YouTube channel and Instagram account with a private tool, the Market Watcher uploader. On YouTube it uses the YouTube API Services: by using it, I agree to the [YouTube Terms of Service](https://www.youtube.com/t/terms), and Google's handling of data through these services is covered by the [Google Privacy Policy](https://policies.google.com/privacy). On Instagram it uses the Instagram Graph API through a Meta app, under the [Meta Platform Terms](https://developers.facebook.com/terms/), and Meta's handling of data is covered by the [Meta Privacy Policy](https://www.facebook.com/privacy/policy/).

- **Who uses it.** Only me. It has no login screen, it isn't offered to anyone else, and nobody else can sign in to it.
- **Which accounts.** On YouTube, only the Finance Toolkit channel, a Brand Account I manage, signed in with Google OAuth. On Instagram, only the professional account @finance.toolkit, through an access token of my own Meta business portfolio.
- **Permissions.** On YouTube: `youtube.upload`, `youtube.readonly` and `youtube.force-ssl`. On Instagram: `instagram_basic`, `instagram_content_publish` and `public_profile`. The Instagram token also holds `instagram_manage_comments` and `instagram_manage_messages`, which the tool doesn't use.
- **What it does on YouTube.** On the channel's own videos only, it uploads videos with their title, description, tags, category, privacy setting and publish time, sets thumbnails, creates playlists and adds the uploads to them, makes a private upload public and deletes one of its own uploads when I ask it to. It reads the status of an upload, the channel's list of videos and their public statistics. It also reads YouTube Analytics reports for the channel's own videos: views, watch time, retention, traffic sources and the audience split by country, device type, age group and gender, as percentages.
- **What it does on Instagram.** It publishes Reels and image posts with their captions, checks whether a post has finished processing and reads its link and time. It reads the account's own username, follower count and post count, and the time and type of its recent posts, so it doesn't post twice, as well as the account's publishing quota.
- **Data about other people.** It doesn't read comments, messages, subscriber or follower lists, or anything about individual viewers. The analytics and the follower count are totals for my own channel and account.
- **What it stores.** On my own server: the OAuth token and the Instagram access token, readable only by the tool, the statistics and analytics per video and for the channel, a short record per Instagram post (its ID, link, time and caption) and the video files themselves. A video and its cover are hosted briefly at covers.jeroenbouma.com so Instagram can fetch them, and removed once it has processed them.
- **Sharing.** It doesn't share, sell or transfer any data to anyone.
- **Revoking access.** YouTube access can be revoked at any time on Google's security settings page, [myaccount.google.com/permissions](https://myaccount.google.com/permissions). Instagram access ends when the access token or the app's access to the account is removed in Meta's Business settings.

## Questions

For any question about privacy, or to ask what data I hold about you and have it removed, email me at [info@jeroenbouma.com](mailto:info@jeroenbouma.com). If this policy changes, I update this page and its effective date.
