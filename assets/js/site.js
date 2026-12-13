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

// Studio Letters (Zoho Campaigns list). Posts the web-optin into a hidden
// iframe, the same way Zoho's own embed does; fetch() is blocked by CORS here.
function subscribeToStudioLetters(email, first, last) {
  try {
    var host = 'zujep-zgpm.maillist-manage.com';
    var frame = document.getElementById('zc-optin-sink');
    if (!frame) {
      frame = document.createElement('iframe');
      frame.id = 'zc-optin-sink'; frame.name = 'zc-optin-sink';
      frame.style.display = 'none';
      document.body.appendChild(frame);
    }
    var f = document.createElement('form');
    f.method = 'POST'; f.action = 'https://' + host + '/weboptin.zc';
    f.target = 'zc-optin-sink'; f.style.display = 'none';
    var fields = {
      CONTACT_EMAIL: email, FIRSTNAME: first || '', LASTNAME: last || '',
      zcld: '112b6b96937e6afa1', zctd: '112b6b96937a107a9', zx: '133b9bf30',
      zc_formIx: '3ze3e6758228146c51143cb829bf2e9a3ecc325240704c3ff91ca0ab6d94f3452a',
      viewFrom: 'URL_ACTION', zcvers: '3.0', submitType: 'optinCustomView',
      mode: 'OptinCreateView', formType: 'QuickForm', zc_trackCode: 'ZCFORMVIEW',
      oldListIds: '', emailReportId: '', document_domain: '', zc_Url: host,
      new_optin_response_in: '0', duplicate_optin_response_in: '0'
    };
    Object.keys(fields).forEach(function (k) {
      var i = document.createElement('input');
      i.type = 'hidden'; i.name = k; i.value = fields[k];
      f.appendChild(i);
    });
    document.body.appendChild(f);
    f.submit();
    setTimeout(function () { f.remove(); }, 1000);
  } catch (e) { /* never block the contact form */ }
}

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
      '• Discovery call: ' + (data.get('discovery_call') ? 'YES, wants a free 30-minute call' : 'No') + '\n' +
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
    if (data.get('newsletter') && !trapped && data.get('email')) {
      subscribeToStudioLetters(String(data.get('email')), first, last);
    }
    btn.disabled = true; btn.textContent = 'Sending…';
    fetch('https://crm.zoho.com/crm/WebToLeadForm', { method: 'POST', body: fd, mode: 'no-cors' })
      .then(function () { form.hidden = true; ok.style.display = 'block'; ok.focus(); })
      .catch(function () { err.style.display = 'block'; btn.disabled = false; btn.textContent = 'Send'; });
  });
})();
