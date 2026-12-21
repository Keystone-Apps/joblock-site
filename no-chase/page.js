(function () {
  var $ = function (id) { return document.getElementById(id); };
  var form = $('make'), about = $('about');
  var PER_TEXT = { cname: '[Name]', cday: '[day]', ctime: '[time]', camount: '[$X]' };

  var TOUCH = navigator.maxTouchPoints > 0; // "Text it" needs a phone

  function val(id) { return $(id).value.trim(); }
  function radio(name) { return form.elements[name].value; }
  function state() {
    var fee = radio('fee');
    var pay = Array.prototype.filter.call(form.elements.pay, function (e) { return e.checked; }).map(function (e) { return e.value; });
    return {
      v: { business: val('business'), me: val('me'), phone: phone(val('phone')), notice: radio('notice'), fee: fee === '100' ? 'the full price' : fee + '% of the price', wait: radio('wait'), due: radio('due'), pay: NoChase.list(pay), lateDays: radio('lateDays') },
      o: { team: radio('who') === 'team', free: $('free').checked, card: $('card').checked }
    };
  }
  function phone(s) {
    var d = s.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, '');
    return d.length === 10 ? '(' + d.slice(0, 3) + ') ' + d.slice(3, 6) + '-' + d.slice(6) : s;
  }
  function perText(v) {
    var out = {}; for (var k in v) out[k] = v[k];
    for (var id in PER_TEXT) if (val(id)) out[PER_TEXT[id]] = id === 'camount' ? '$' + val(id).replace(/^\$/, '') : val(id);
    return out;
  }

  function draw() {
    var s = state();
    $('policy').innerHTML = NoChase.policyHtml(CONTENT, s.v, s.o);
    var left = $('policy').querySelectorAll('mark').length;
    $('left').textContent = left ? 'Fill in the blue ' + (left === 1 ? 'blank' : 'blanks') + ' above first.' : 'Ready to send.';
    $('texts').innerHTML = NoChase.texts(CONTENT, perText(s.v), s.o).map(function (t, i) {
      var h = NoChase.esc(t.h);
      return '<li><h3>' + h + '</h3><p class="msg">' + NoChase.html(t.p) + '</p><div class="acts"><button type="button" class="mini" data-copy="' + i + '" aria-label="Copy: ' + h + '">Copy</button>' +
        (TOUCH ? '<a class="mini" href="sms:?&amp;body=' + encodeURIComponent(NoChase.plain(t.p)) + '" aria-label="Text it: ' + h + '">Text it</a>' : '') + '</div></li>';
    }).join('');
  }

  // The policy answers are kept on this phone. Client details never are.
  function save() {
    var o = {};
    form.querySelectorAll('input').forEach(function (e) { if (e.type === 'radio') { if (e.checked) o[e.name] = e.value; } else if (e.name === 'pay') { (o.pay = o.pay || []); if (e.checked) o.pay.push(e.value); } else o[e.id] = e.type === 'checkbox' ? e.checked : e.value; });
    try { localStorage.setItem('jl_no_chase', JSON.stringify(o)); } catch (e) {}
  }
  function load() {
    var o; try { o = JSON.parse(localStorage.getItem('jl_no_chase') || 'null'); } catch (e) {}
    if (!o) return;
    form.querySelectorAll('input').forEach(function (e) {
      if (e.type === 'radio') { if (o[e.name] === e.value) e.checked = true; }
      else if (e.name === 'pay') { if (Array.isArray(o.pay)) e.checked = o.pay.indexOf(e.value) > -1; }
      else if (e.type === 'checkbox') { if (typeof o[e.id] === 'boolean') e.checked = o[e.id]; }
      else if (typeof o[e.id] === 'string') e.value = o[e.id];
    });
  }

  function copy(text, button) {
    var was = button.dataset.label || (button.dataset.label = button.textContent);
    var say = function (m) { button.textContent = m; setTimeout(function () { button.textContent = was; }, 2200); };
    if (!navigator.clipboard) { say('Press and hold the words to copy'); return; }
    navigator.clipboard.writeText(text).then(function () { say('Copied'); }, function () { say('Press and hold the words to copy'); });
  }

  form.addEventListener('input', function () { draw(); save(); });
  form.addEventListener('submit', function (e) {
    e.preventDefault(); draw();
    $('policy').focus({ preventScroll: true });
    $('policy').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  });
  about.addEventListener('input', draw);
  about.addEventListener('submit', function (e) { e.preventDefault(); });
  $('texts').addEventListener('click', function (e) {
    var b = e.target.closest('[data-copy]'); if (!b) return;
    var s = state(); copy(NoChase.plain(NoChase.texts(CONTENT, perText(s.v), s.o)[b.dataset.copy].p), b);
  });
  $('copy-policy').addEventListener('click', function () { var s = state(); copy(NoChase.policyText(CONTENT, s.v, s.o), this); });
  $('print').addEventListener('click', function () { window.print(); });
  $('send').addEventListener('click', function () {
    var b = this, text = 'This makes you a cancellation policy and 10 texts for your clients. It\u2019s free, no sign-up.', url = 'https://getjoblock.com/no-chase-policy/?src=share';
    if (navigator.share) navigator.share({ text: text, url: url }).catch(function (e) { if (e.name !== 'AbortError') copy(text + ' ' + url, b); });
    else copy(text + ' ' + url, b);
  });
  load(); draw();
})();
