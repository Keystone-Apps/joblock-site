(function () {
  // Forms: send to Netlify Forms without leaving the page. Without JS the form
  // still posts normally and lands on /thanks/.
  // Record where the visitor came from (?from=investor, ?src=phone) in each
  // form's hidden "source" field, so Rohit can see who was referred.
  var params = new URLSearchParams(location.search);
  var source = [params.get('from'), params.get('src')].filter(Boolean).join(', ') || 'direct';
  try {
    if (params.get('from') || params.get('src')) sessionStorage.setItem('jl_source', source);
    else source = sessionStorage.getItem('jl_source') || source;
  } catch (e) {}
  document.querySelectorAll('input[name="source"]').forEach(function (i) { i.value = source; });

  document.querySelectorAll('.js-form').forEach(function (form) {
    var error = form.querySelector('.form-error');
    var done = form.parentNode.querySelector('.form-done');
    var button = form.querySelector('button[type="submit"]');
    var label = button.textContent;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      error.hidden = true;
      button.disabled = true;
      button.textContent = 'Sending…';
      var data = new URLSearchParams(new FormData(form)).toString();
      fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: data
      }).then(function (res) {
        if (!res.ok) throw new Error('status ' + res.status);
        var name = (form.elements.name && form.elements.name.value.trim().split(' ')[0]) || 'thanks';
        done.textContent = form.getAttribute('data-done').replace('{name}', name);
        form.hidden = true;
        done.hidden = false;
        done.focus();
      }).catch(function () {
        error.hidden = false;
        button.disabled = false;
        button.textContent = 'Try again';
      }).finally(function () {
        if (!form.hidden && button.textContent === 'Sending…') button.textContent = label;
      });
    });
  });

  // "Invite your contractor": the phone's own share sheet, else a text.
  // JobLock never sends this message; the investor's phone does.
  document.querySelectorAll('.js-share').forEach(function (link) {
    var text = link.getAttribute('data-text');
    link.addEventListener('click', function (e) {
      if (navigator.share) {
        e.preventDefault();
        navigator.share({ text: text }).catch(function () {});
      }
    });
  });
})();
