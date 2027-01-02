(function () {
  'use strict';

  function track(event, props) {
    if (typeof plausible === 'function') {
      plausible(event, props ? { props: props } : undefined);
    }
  }

  function getPage() {
    return window.location.pathname;
  }

  function getLinkLocation(el) {
    if (el.closest('.author__urls-wrapper')) return 'sidebar';
    if (el.closest('.site-footer, footer[role="contentinfo"]')) return 'footer';
    if (el.closest('.contact-channels')) return 'contact-card';
    if (el.closest('.bento-card')) return 'bento-card';
    if (el.closest('.page-header-action')) return 'page-header';
    if (el.closest('.github-profile-card')) return 'github-card';
    if (el.closest('.stats-band')) return 'stats-band';
    if (el.closest('.testimonial-content')) return 'testimonial';
    if (el.closest('.btn')) return 'cta-button';
    return 'content';
  }

  // on narrow screens the masthead links sit in the menu opened by the toggle
  function isPhoneMenu() {
    var t = document.querySelector('.site-nav__toggle');
    return !!(t && t.offsetParent !== null);
  }

  // which Finance Toolkit or Finance Database server a page is about
  function getServer() {
    var p = window.location.pathname;
    return /financetoolkit/.test(p) ? 'ft' : /financedatabase/.test(p) ? 'fd' : 'other';
  }

  // the assistant a setup button or copy field belongs to: the card on the page
  // (ChatGPT, Claude...) or the heading of the guide it sits in (VS Code, Codex...)
  function getAssistant(el) {
    var card = el.closest('.mcp-main__card');
    var name = card && card.querySelector('.mcp-main__head strong');
    if (!name) {
      var det = el.closest('details.ft-details');
      name = det && det.querySelector('summary h3');
    }
    return name ? name.textContent.trim() : 'any';
  }

  function getMode(el) {
    var det = el.closest('details.ft-details');
    var id = det ? det.id : '';
    return /^local-/.test(id) ? 'local' : /^remote-/.test(id) ? 'hosted' : el.closest('.mcp-main') ? 'hosted' : 'page';
  }

  // what a copied piece of code is, for the install and connection events
  function copyKind(text) {
    if (/pip\s+install\s+[^\n]*(financetoolkit|financedatabase)/i.test(text)) return 'pip';
    if (/uvx\s+[^\n]*(financetoolkit|financedatabase)/i.test(text)) return 'uvx';
    if (/(financetoolkit|financedatabase)\.jeroenbouma\.com\/mcp/i.test(text)) return 'mcp';
    return '';
  }

  document.addEventListener('click', function (e) {
    // Copy buttons of the MCP pages: the server URL or the setup command
    var mcpCopy = e.target.closest('.mcp-copy[data-copy]');
    if (mcpCopy) {
      var copied = mcpCopy.getAttribute('data-copy') || '';
      // (the install button on the Finance Toolkit page)
      if (copyKind(copied) === 'pip') {
        track('Pip Install Copy', { page: getPage(), package: /financedatabase/i.test(copied) ? 'financedatabase' : 'financetoolkit' });
        return;
      }
      track('MCP Copy', {
        page: getPage(),
        server: getServer(),
        what: /^https?:/.test(copied) ? 'server url' : 'setup command',
        assistant: getAssistant(mcpCopy)
      });
      return;
    }

    // Setup buttons on the MCP pages: which assistant, hosted or local
    var setup = e.target.closest('a.mcp-main__btn, a.mcp-client__btn');
    if (setup) {
      track('MCP Setup Click', {
        page: getPage(),
        server: getServer(),
        assistant: getAssistant(setup),
        mode: getMode(setup)
      });
    }

    // Code copy button
    if (e.target.closest('.copy-code-button')) {
      var container = e.target.closest('div.highlighter-rouge');
      var langEl = container && container.querySelector('.code-lang');
      track('Code Copy', {
        language: langEl ? langEl.textContent.trim() : 'unknown',
        page: getPage()
      });
      // an install or connection command gets its own event, so it is easy to set as a goal
      var codeEl = container && container.querySelector('pre');
      var kind = copyKind(codeEl ? codeEl.textContent : '');
      if (kind === 'pip') {
        track('Pip Install Copy', { page: getPage(), package: /financedatabase/i.test(codeEl.textContent) ? 'financedatabase' : 'financetoolkit' });
      } else if (kind === 'uvx' || kind === 'mcp') {
        track('MCP Copy', { page: getPage(), server: /financedatabase/i.test(codeEl.textContent) ? 'fd' : 'ft', what: kind === 'uvx' ? 'setup command' : 'server url', assistant: getAssistant(container) });
      }
      return;
    }

    // The Python, MCP, Parameters... buttons of a chart: which one is opened, on which page
    var chartButton = e.target.closest('.ft-chart-action[data-panel]');
    if (chartButton) {
      if (chartButton.getAttribute('aria-expanded') !== 'false') {
        track('Chart Button', { button: chartButton.getAttribute('data-panel'), page: getPage() });
      }
      return;
    }

    var el = e.target.closest('a[href]');
    if (!el) return;

    // "Get started" in the sidebar of the articles and the documentation: Python or MCP
    if (el.closest('.article-start')) {
      track('Get Started Click', { to: el.getAttribute('href'), page: getPage() });
      return;
    }

    // The next-step cards under a docs method's example: which one, from which page
    if (el.closest('.docs-next')) {
      track('Docs Next Step', { to: el.getAttribute('href'), page: getPage() });
      return;
    }

    var href = el.getAttribute('href') || '';
    var fullHref = el.href || '';
    var page = getPage();
    var loc = getLinkLocation(el);

    // Every way into the Playground: which button or link, on which page
    if (/^\/projects\/mcp-chat(\.html)?([?#]|$)/.test(href.replace(/^https?:\/\/[^/]+/, ''))) {
      var from = el.closest('.masthead') ? (isPhoneMenu() ? 'phone menu' : 'menu button')
        : el.closest('.hp-actions') ? 'homepage button'
        : el.closest('.page-header-action') ? 'page header button'
        : el.closest('.sidebar, .nav__list') ? 'sidebar'
        : 'text link';
      var server = (href.match(/[?&]server=(\w+)/) || [])[1];
      track('Playground Click', { from: from, page: page, server: server || 'default' });
      return;
    }

    // Email links
    if (href.startsWith('mailto:')) {
      track('Email Click', { page: page, location: loc });
      return;
    }

    // Internal FMP referral paths (/fmp, /financialmodelingprep)
    if (href === '/fmp' || href === '/financialmodelingprep' ||
        href.startsWith('/fmp/') || href.startsWith('/financialmodelingprep/')) {
      track('FMP Outbound', { page: page, location: loc });
      return;
    }

    // Only proceed for external http(s) links
    var isExternal = false;
    try {
      var url = new URL(fullHref, window.location.href);
      isExternal = url.hostname !== window.location.hostname && url.protocol.startsWith('http');
    } catch (e) {}
    if (!isExternal) return;

    // GitHub links
    if (fullHref.includes('github.com')) {
      var repoMatch = fullHref.match(/github\.com\/JerBouma\/([^/?#]+)/i);
      var props = { page: page, location: loc };
      props.type = fullHref.includes('/sponsors/') ? 'sponsors' : repoMatch ? 'repo' : 'other';
      if (repoMatch) props.repo = repoMatch[1];
      track('GitHub Outbound', props);
      return;
    }

    // FinancialModelingPrep links
    if (fullHref.includes('financialmodelingprep.com') || fullHref.includes('jeroenbouma.com/fmp')) {
      track('FMP Outbound', { page: page, location: loc });
      return;
    }

    // All other external links
    var domain = '';
    try { domain = new URL(fullHref).hostname.replace(/^www\./, ''); } catch (e) {}
    track('Other Outbound', { page: page, location: loc, domain: domain });
  });

})();
