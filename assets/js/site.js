// Embodied Reclamation Studio: small enhancements. The site works without this file.

// Mobile menu
(function () {
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (!btn || !nav) return;
  btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
  });
})();

// RRR Method tabs on the home page
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  if (!tabs.length) return;
  function select(tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { select(t); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      var next = tabs[(i + d + tabs.length) % tabs.length];
      select(next); next.focus(); e.preventDefault();
    });
  });
})();

// Contact form: sends to Alynne's Zoho CRM as a new Lead (same Web-to-Lead
// form alynnedavis.com uses), tagged as coming from the Studio site.
(function () {
  var form = document.getElementById('studio-contact');
  if (!form) return;
  var loadedAt = Date.now();
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = new FormData(form);
    // Bot trap. Browser autofill can fill this hidden box for real people,
    // so flag the lead instead of silently dropping it.
    var trapped = !!data.get('hp_extra');
    var ok = form.parentNode.querySelector('.form-msg.ok');
    var err = form.parentNode.querySelector('.form-msg.err');
    var btn = form.querySelector('button[type="submit"]');
    var name = String(data.get('name') || '').trim();
    var parts = name.split(/\s+/);
    var first = parts.length > 1 ? parts.slice(0, -1).join(' ') : '';
    var last = parts.length > 1 ? parts[parts.length - 1] : name;
    var body = '[Embodied Reclamation Studio website]\n\n' +
      '• Interested in: ' + (data.get('interest') || 'Not given') + '\n' +
      '• Letters by email: ' + (data.get('newsletter') ? 'Yes please' : 'No') + '\n\n' +
      '▸ Message: ' + (data.get('message') || '');
    if (trapped) body = '[FLAGGED: hidden bot-trap field was filled]\n\n' + body;
    if (Date.now() - loadedAt < 3000) body = '[FLAGGED: possible automated submission]\n\n' + body;
    var fd = new FormData();
    fd.append('xnQsjsdp', '8425ac2239dca3158a6dc88baeb011135c65cfdb091276a6084ec8fcaf555b26');
    fd.append('xmIwtLD', 'd8842fa0a69510b1291cb8dc592c21d6c8764e90e64ecb1881712d94b6b8474793f7cdc52c37fffe48c8313e1ae646e1');
    fd.append('actionType', 'TGVhZHM=');
    fd.append('returnURL', 'null');
    fd.append('First Name', first);
    fd.append('Last Name', last);
    fd.append('Email', String(data.get('email') || ''));
    fd.append('Phone', String(data.get('phone') || ''));
    // Own Lead Source so studio leads can be filtered and get their own
    // auto-reply. Needs "Embodied Reclamation Studio" in the CRM Lead Source picklist.
    fd.append('Lead Source', 'Embodied Reclamation Studio');
    fd.append('Description', body);
    btn.disabled = true; btn.textContent = 'Sending…';
    fetch('https://crm.zoho.com/crm/WebToLeadForm', { method: 'POST', body: fd, mode: 'no-cors' })
      .then(function () { form.hidden = true; ok.style.display = 'block'; ok.focus(); })
      .catch(function () { err.style.display = 'block'; btn.disabled = false; btn.textContent = 'Send'; });
  });
})();
