// Fills the policy and texts. Inlined into the page by scripts/no-chase.mjs and
// used there to build the first view, so the page also works without JavaScript.
// In content.json: <team|solo> picks the wording, {notice} is filled once for
// everything, and [Name] is a blank for each text.
var NoChase = (function () {
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }

  // Pieces of a line: { t: words, blank: still to fill in }.
  function pieces(line, v, blanks, team) {
    return line.replace(/<([^|>]*)\|([^>]*)>/g, function (m, a, b) { return team ? a : b; })
      .split(/(\{\w+\}|\[[^\]]+\])/).filter(Boolean).map(function (part) {
        var key = /^\{(\w+)\}$/.exec(part), own = /^\[(.+)\]$/.exec(part);
        if (key) return v[key[1]] ? { t: v[key[1]] } : { t: '[' + blanks[key[1]] + ']', blank: true };
        if (own) return v[own[0]] ? { t: v[own[0]] } : { t: own[0], blank: true };
        return { t: part };
      });
  }
  function plain(p) { return p.map(function (x) { return x.t; }).join(''); }
  function html(p) { return p.map(function (x) { return x.blank ? '<mark>' + esc(x.t) + '</mark>' : esc(x.t); }).join(''); }

  function policy(c, v, o) {
    var f = function (l) { return pieces(l, v, c.blanks, o.team); };
    return {
      title: f('{business}').concat([{ t: ': How we work together' }]),
      parts: c.policy.filter(function (x) { return !x.only || o[x.only]; }).map(function (x) { return { h: f(x.h), p: f(x.p + (x.card && o.card ? x.card : '')) }; }),
      end: f(c.end)
    };
  }
  function policyText(c, v, o) {
    var p = policy(c, v, o);
    return [plain(p.title)].concat(p.parts.map(function (x) { return plain(x.h) + '\n' + plain(x.p); }), [plain(p.end)]).join('\n\n');
  }
  function policyHtml(c, v, o) {
    var p = policy(c, v, o);
    return '<h2>' + html(p.title) + '</h2>' + p.parts.map(function (x) { return '<h3>' + html(x.h) + '</h3><p>' + html(x.p) + '</p>'; }).join('') + '<p class="q">' + html(p.end) + '</p>';
  }
  function texts(c, v, o) { return c.texts.map(function (x) { return { h: x.h, p: pieces(x.p, v, c.blanks, o.team) }; }); }

  function list(a) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' or ' + a[a.length - 1]; }
  return { policyText: policyText, policyHtml: policyHtml, texts: texts, plain: plain, html: html, list: list, esc: esc };
})();
if (typeof module !== 'undefined') module.exports = NoChase;
