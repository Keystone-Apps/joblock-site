(function () {
  var $ = function (id) { return document.getElementById(id); };
  var IDS = ['charge', 'hours', 'driveMin', 'miles', 'supplies', 'helper', 'helperHours', 'fees', 'monthly', 'perMonth', 'adminMin'];
  var slug = START, target = 0, graded = false, last = null, grade = '', sent = {};
  // Where they came from: ?src=fb, dm, coach, video or share. A grade link is always a share.
  var channel = /\/real-pay\/[a-z-]+\/[a-f]\/?$/.test(location.pathname) ? 'share' : ((/[?&]src=(share|fb|dm|coach|video)(&|$)/.exec(location.search) || [])[1] || 'other');
  var CPM = DATA.mileage.centsPerMile;

  function T() { return DATA.trades[slug]; }
  function money(c, always) {
    var s = (Math.abs(c) / 100).toLocaleString('en-US', { minimumFractionDigits: always || c % 100 ? 2 : 0, maximumFractionDigits: 2 });
    return (c < 0 ? '\u2212$' : '$') + s;
  }
  function span(mins) {
    var m = Math.round(mins), h = Math.floor(m / 60), r = m % 60;
    return [h ? h + (h === 1 ? ' hour' : ' hours') : '', r ? r + ' min' : ''].filter(Boolean).join(' ') || '0 min';
  }
  function num(id) {
    var raw = $(id).value.replace(/[$,\s]/g, '');
    if (raw === '') return null;
    return /^\d*\.?\d+$|^\d+\.$/.test(raw) ? Number(raw) : NaN;
  }
  function read() { var o = {}; IDS.forEach(function (k) { o[k] = num(k); }); return o; }
  function an(s) { return (/^[aeiouAEIOU]|^HVAC/.test(s) ? 'an ' : 'a ') + s; }

  // Counts what happened, never the numbers typed. If counting is off or
  // blocked, the grader works the same.
  function count(what) {
    if (!/(^|\.)getjoblock\.com$/.test(location.hostname) || sent[what + slug]) return;
    sent[what + slug] = 1;
    try { navigator.sendBeacon('/.netlify/functions/real-pay-count', JSON.stringify({ e: what, t: slug, g: grade || '-', c: channel })); } catch (e) {}
  }

  // First thing wrong, as [field, message], or null.
  function problem(i) {
    if (i.charge === null) return ['charge', 'Add what you charged, like 110.'];
    if (i.hours === null && !(i.helperHours > 0)) return ['hours', 'Add your hours there, like 2.5.'];
    for (var n = 0; n < IDS.length; n++) if (i[IDS[n]] !== null && isNaN(i[IDS[n]])) return [IDS[n], 'Use numbers only, like 2.5.'];
    if (i.helper > 0 && !(i.helperHours > 0)) return ['helperHours', 'Add their hours too, like 6. We grade the price on everyone\u2019s time.'];
    if (!(i.helper > 0) && i.helperHours > 0) return ['helper', 'Add what you paid them, like 120.'];
    if (!(i.hours > 0) && !(i.helperHours > 0)) return ['hours', 'Hours need to be more than 0. If your crew did it, add their hours below.'];
    if (i.helperHours > 5000) return ['helperHours', 'That\u2019s more than 5,000 hours. Check the number.'];
    if (i.hours > 500) return ['hours', 'That\u2019s more than 500 hours. Check the number.'];
    if (i.charge > 1000000) return ['charge', 'That\u2019s over $1,000,000. Check the number.'];
    if (i.monthly > 0 && !(i.perMonth > 0)) return ['perMonth', 'Add how many ' + T().units + ' you do a month.'];
    return null;
  }

  function verdict(r) {
    var w = '$' + T().wage.toFixed(2), who = T().worker + 's with a boss';
    if (r.keep <= 0) return 'You paid to do this ' + T().unit + '.';
    if (r.grade === 'f') return 'Less than the middle pay for ' + who + ' (' + w + ').';
    if (r.grade === 'd') return 'About the middle pay for ' + who + ' (' + w + '), but nobody pays your days off.';
    if (r.grade === 'c') return 'More than the middle pay for ' + who + ' (' + w + '). Not enough to cover slow weeks and days off.';
    if (r.grade === 'b') return 'Good price. Well above the middle pay for ' + who + ' (' + w + ').';
    return 'Great price. At least twice the middle pay for ' + who + ' (' + w + ').';
  }

  function row(a, b, cls) { return '<div' + (cls ? ' class="' + cls + '"' : '') + '><dt>' + a + '</dt><dd>' + b + '</dd></div>'; }

  function drawStub(i, r, example) {
    var c = r.costs, h = '';
    h += example ? '<span class="eg">Example</span>' : '';
    h += '<div class="stub-top"><div><h2>' + (r.crew ? 'This price pays' : example ? 'Real pay' : 'Your real pay') + '</h2><p class="big">' + money(r.hourly, true) + '</p><p class="per">' + (r.crew ? 'per work hour' : 'an hour') + '</p></div>';
    h += '<div class="g g-' + r.grade + '" role="img" aria-label="Grade ' + r.grade.toUpperCase() + '">' + r.grade.toUpperCase() + '</div></div>';
    h += '<p class="verdict">' + verdict(r) + '</p><p class="wnote">' + RealPay.wageNote(T()) + '</p><dl>';
    h += row('Charged', money(r.charge, true));
    if (c.supplies) h += row(T().supplies, money(-c.supplies, true));
    if (c.miles) h += row((+i.miles).toLocaleString('en-US') + (+i.miles === 1 ? ' mile' : ' miles') + ' at ' + CPM + '¢', money(-c.miles, true));
    if (c.helper) h += row('Paid to ' + T().crew, money(-c.helper, true));
    if (c.fees) h += row('Fees', money(-c.fees, true));
    if (c.bills) h += row('Share of monthly bills', money(-c.bills, true));
    if (r.tax) h += row('Extra tax with no boss', money(-r.tax, true));
    h += row(r.keep < 0 ? 'You lost' : 'You keep', money(r.keep, true), 'sum');
    h += row((r.crew ? 'Everyone\u2019s time' : 'Your time') + (i.driveMin ? ', driving included' : ''), span(r.mins)) + '</dl>';
    if (!example) {
      var miss = [];
      if (i.driveMin === null || i.miles === null) miss.push('driving');
      if (i.supplies === null) miss.push(T().supplies.toLowerCase());
      if (!i.monthly) miss.push('insurance and phone');
      if (!i.adminMin) miss.push(T().adminMiss);
      if (miss.length) h += '<p class="missing">Not counted yet: ' + miss.join(', ') + '. Your real pay is a bit lower than this.</p>';
    }
    $('stub').innerHTML = h;
  }

  function drawNext(i, r) {
    var t = T(), price = RealPay.priceFor(i, target, CPM), diff = price - r.charge, a = r.grade.toUpperCase();
    var up = diff > 0;
    $('tgt').textContent = '$' + target;
    if (up) {
      $('p-head').textContent = 'Next time, charge ' + money(price);
      $('p-why').textContent = 'That pays you $' + target + ' an hour' + (r.crew ? ' for everyone\u2019s time' : ', all in,') + ' for the same ' + t.unit + '.' + (r.charge > 0 && diff / r.charge > 0.25 ? ' If that\u2019s a big jump for a ' + t.person + ' you like, go to ' + money(Math.ceil((r.charge + diff / 2) / 500) * 500) + ' first.' : '');
      $('p-gain').textContent = slug === 'house-cleaning' ? 'Every other week, that\u2019s ' + money(diff * 26) + ' more a year from one client.' : 'Over 10 ' + (t.recurring ? 'visits' : 'jobs') + ' like this, that\u2019s ' + money(diff * 10) + ' more.';
    } else {
      $('p-head').textContent = 'Keep this price';
      $('p-why').textContent = 'It already pays you $' + target + ' an hour or more. Raise the target to see what the next step up looks like.';
      $('p-gain').textContent = '';
    }
    // Half the drive: two stops close together share the trip.
    var alt = '';
    if (up && i.driveMin > 0) {
      var near = {}; IDS.forEach(function (k) { near[k] = i[k]; });
      near.driveMin = i.driveMin / 2; near.miles = (i.miles || 0) / 2;
      alt = 'Can\u2019t raise it? Book ' + (t.unit === 'cleaning' ? 'a client' : 'another job') + ' nearby on the same day. Half the driving takes this one to ' + money(RealPay.check(near, t.wage, CPM).hourly, true) + ' an hour.';
    }
    $('p-alt').textContent = alt;
    $('textbox').hidden = !up;
    $('m-head').textContent = t.recurring ? 'How to say it' : 'How to say it next time';
    $('msg').textContent = t.recurring
      ? 'Hi [name], a heads up that starting [date], your ' + (t.unit === 'cleaning' ? 'cleaning' : 'lawn service') + ' will be ' + money(price) + (t.unit === 'cleaning' ? '. That covers the time, supplies and drive for your home. Your regular day stays the same. Thank you for having me.' : ' a visit. That covers the time, gas and drive. Your regular day stays the same. Thanks for your business.')
      : 'Hi [name], the price for [the work] is ' + money(price) + '. That covers labor, materials and the trip. Want me to put you on the schedule?';
    $('s-head').textContent = 'Know another ' + t.peer + ' who charges too little?';
    $('send').textContent = 'Send it to them';
    $('share').textContent = 'Share my ' + a + ' instead';
    var trip = r.costs.miles > 0 ? money(r.costs.miles, true) + ' in driving' : 'the drive';
    $('j-head').textContent = t.unit === 'cleaning' ? 'Now protect it. A locked door pays nothing.' : 'Now protect it from no-shows.';
    $('j-body').textContent = (t.unit === 'cleaning'
      ? 'If this client forgot, you\u2019d be out the ' + (r.charge > 0 ? money(r.charge) + ' and ' : '') + trip + '. '
      : 'If this customer forgot, you\u2019d be out ' + trip + ' and the time you saved for them. ') +
      'JobLock texts your ' + t.person + 's before you come, so they\u2019re there or they tell you early.';
    if (slug === 'landscaping') {
      $('j-head').textContent = 'Now get paid for every visit.';
      $('j-body').textContent = 'Send the invoice from the truck, and your customer pays by card from the text. Weekly visits repeat on their own in JobLock, so you set them up once.';
    }
    // Cleaners get a hand with setup. Without a text number (see README), they
    // get the trial button like every other trade.
    var help = slug === 'house-cleaning' && Boolean($('setup'));
    if ($('setup')) $('setup').hidden = !help;
    $('trial').className = help ? 'text-link' : 'btn';
    $('trial').textContent = help ? 'Or start the free trial yourself' : 'Start free trial';
    $('trial').href = 'https://app.getjoblock.com/signup?utm_source=real-pay-' + slug;
  }

  function update() {
    var i = read(), p = problem(i);
    if (p) { last = null; if (graded) { $('next').hidden = true; graded = false; } example(); return p; }
    last = RealPay.check(i, T().wage, CPM); grade = last.grade;
    drawStub(i, last, false); drawNext(i, last);
    return null;
  }
  function example() { drawStub(T().ex, RealPay.check(T().ex, T().wage, CPM), true); }

  function showProblem(p) {
    document.querySelectorAll('.rp-in.bad').forEach(function (e) { e.classList.remove('bad'); });
    IDS.forEach(function (k) { $(k).removeAttribute('aria-invalid'); if (k === 'driveMin') $(k).setAttribute('aria-describedby', 'driveHint'); else $(k).removeAttribute('aria-describedby'); });
    $('err').hidden = !p;
    if (!p) return;
    $('err').textContent = p[1];
    if ($(p[0]).closest('details')) $('more').open = true;
    $(p[0]).closest('.rp-in').classList.add('bad');
    $(p[0]).setAttribute('aria-invalid', 'true'); $(p[0]).setAttribute('aria-describedby', 'err');
    $(p[0]).focus();
  }

  function save() { try { var o = { slug: slug }; IDS.forEach(function (k) { o[k] = $(k).value; }); localStorage.setItem('jl_real_pay', JSON.stringify(o)); } catch (e) {} }

  function setTrade(s) {
    slug = s; var t = T();
    target = RealPay.target(t.wage);
    document.querySelectorAll('[data-t]').forEach(function (a) { if (a.dataset.t === s) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    var words = RealPay.words(t);
    document.querySelectorAll('[data-w]').forEach(function (e) { e.textContent = words[e.dataset.w]; });
    ['charge', 'hours', 'driveMin', 'miles', 'supplies'].forEach(function (k) { $(k).placeholder = t.ex[k]; });
    $('tb').innerHTML = tableRows(t);
    update();
  }

  function tableRows(t) {
    var rows = RealPay.table(t, CPM);
    var max = rows[rows.length - 1][1];
    return rows.map(function (r) { return '<div><span>' + r[0] + (r[0] === 1 ? ' hour' : ' hours') + '</span><b style="width:' + Math.round(r[1] / max * 100) + '%">' + money(r[1]) + '</b></div>'; }).join('');
  }

  $('rp').addEventListener('submit', function (e) {
    e.preventDefault();
    var p = update(); showProblem(p);
    if (p) return;
    graded = true; $('next').hidden = false; save(); count('graded');
    $('stub').focus({ preventScroll: true });
    $('stub').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  });
  IDS.forEach(function (k) { $(k).addEventListener('input', function () { if (!$('err').hidden) showProblem(null); update(); save(); }); });
  document.querySelectorAll('[data-t]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault(); setTrade(a.dataset.t); save();
      try { history.replaceState(null, '', a.getAttribute('href') + location.search); } catch (x) {}
    });
  });
  function step(n) { target = Math.min(500, Math.max(1, target + n)); if (last) drawNext(read(), last); }
  $('less').addEventListener('click', function () { step(-1); });
  $('plus').addEventListener('click', function () { step(1); });

  function copyText(text) {
    return navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject(new Error('no clipboard'));
  }
  $('copy').addEventListener('click', function () {
    var b = $('copy');
    copyText($('msg').textContent).then(function () { b.textContent = 'Copied'; }, function () {
      getSelection().selectAllChildren($('msg')); b.textContent = 'Selected. Now copy it';
    }).then(function () { setTimeout(function () { b.textContent = 'Copy the text'; }, 2500); });
  });
  function share(text, url) {
    var done = function () { $('s-done').textContent = 'Copied. Paste it in a text or your group.'; count('shared'); };
    var fallback = function () { copyText(text + ' ' + url).then(done, function () { $('s-done').textContent = 'Copy this: ' + text + ' ' + url; }); };
    if (navigator.share) navigator.share({ text: text, url: url }).then(function () { count('shared'); }, function (e) { if (e.name !== 'AbortError') fallback(); });
    else fallback();
  }
  $('send').addEventListener('click', function () {
    share('This shows what you really make an hour on ' + an(T().unit) + ', counting the drive. It\u2019s free, no sign-up.', 'https://getjoblock.com/real-pay/' + slug + '/?src=share');
  });
  $('share').addEventListener('click', function () {
    share('I graded the price on my last ' + T().unit + ', counting the drive. It got ' + (grade === 'a' || grade === 'f' ? 'an ' : 'a ') + grade.toUpperCase() + '. What does yours get?', 'https://getjoblock.com/real-pay/' + slug + '/' + grade + '/');
  });
  $('trial').addEventListener('click', function () { count('trial'); });
  if ($('text')) $('text').addEventListener('click', function () { count('text'); });

  try {
    var s = JSON.parse(localStorage.getItem('jl_real_pay') || '{}');
    IDS.forEach(function (k) { if (typeof s[k] === 'string') $(k).value = s[k]; });
    if (/\/real-pay\/?$/.test(location.pathname) && DATA.trades[s.slug]) slug = s.slug;
  } catch (e) {}
  setTrade(slug); count('opened');
})();
