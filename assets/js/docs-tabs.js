/*
 * Tabs on the Finance Toolkit method pages: the example's Python code and the same
 * question for ChatGPT or Claude. The first panel shows;
 * a button shows its own panel and hides the others.
 */
(function () {
  Array.prototype.forEach.call(document.querySelectorAll('.docs-tabs'), function (box) {
    var buttons = box.querySelectorAll(':scope > .docs-tabs__bar > .docs-tabs__tab');
    var panels = box.querySelectorAll(':scope > .docs-tabs__panel');
    function show(i) {
      Array.prototype.forEach.call(buttons, function (b, j) {
        b.classList.toggle('is-active', i === j);
        b.setAttribute('aria-selected', String(i === j));
      });
      Array.prototype.forEach.call(panels, function (p, j) { p.hidden = i !== j; });
    }
    Array.prototype.forEach.call(buttons, function (button, i) {
      button.addEventListener('click', function () { show(i); });
    });
    // a link to something in a closed panel (#mcp-question) opens that panel
    var target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    Array.prototype.forEach.call(panels, function (p, i) { if (target && p.contains(target)) show(i); });
  });
})();
