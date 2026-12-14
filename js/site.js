/* Sprinkle Me Silly — small site behaviors */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* Mobile menu */
  var toggle = $('.nav-toggle'), nav = $('#site-nav');
  if (toggle && nav) toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* Open a collapsed section when a link points at it */
  function openHash() { var t = location.hash && document.getElementById(location.hash.slice(1)); if (t && t.tagName === 'DETAILS') t.open = true; }
  window.addEventListener('hashchange', openHash); openHash();

  /* Saved cake picks (kept in this browser only) */
  var KEY = 'smsCakePicks';
  function getPicks() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function setPicks(p) { try { localStorage.setItem(KEY, JSON.stringify(p)); } catch (e) {} }

  /* Lightbox, shared by galleries and reviews */
  var lb = $('dialog.lb'), lbItems = [], lbIndex = 0;
  function lbShow(i) {
    if (!lb || !lbItems.length) return;
    lbIndex = (i + lbItems.length) % lbItems.length;
    var it = lbItems[lbIndex];
    $('img', lb).src = it.full; $('img', lb).alt = it.alt || '';
    $('.lb-label', lb).textContent = it.label || '';
    if (!lb.open) { if (lb.showModal) lb.showModal(); else lb.setAttribute('open', ''); }
  }
  if (lb) {
    $('.lb-close', lb).addEventListener('click', function () { lb.close(); });
    $('.lb-prev', lb).addEventListener('click', function () { lbShow(lbIndex - 1); });
    $('.lb-next', lb).addEventListener('click', function () { lbShow(lbIndex + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.open) return;
      if (e.key === 'ArrowLeft') lbShow(lbIndex - 1);
      if (e.key === 'ArrowRight') lbShow(lbIndex + 1);
    });
  }
  function visible(el) { return !el.hidden; }

  /* Gallery: show more, search, save */
  var gallery = $('.gallery');
  if (gallery) {
    var items = $$('.g-item', gallery), STEP = 24, shown = STEP, query = '';
    var more = $('#g-more'), search = $('#g-search'), empty = $('#g-empty'), bar = $('.picks-bar');
    function render() {
      var n = 0, matches = 0;
      items.forEach(function (it) {
        var ok = !query || it.getAttribute('data-q').indexOf(query) !== -1;
        if (ok) matches++;
        var show = ok && (query ? true : n < shown);
        if (ok && !query) n++;
        it.hidden = !show;
      });
      if (more) more.hidden = !!query || shown >= items.length;
      if (empty) empty.hidden = matches > 0;
    }
    function picksBar() {
      var p = getPicks();
      if (bar) { bar.classList.toggle('on', p.length > 0); $('.picks-count', bar).textContent = p.length + (p.length === 1 ? ' design saved' : ' designs saved') + ': ' + p.join(', '); }
      items.forEach(function (it) {
        var b = $('.g-save', it), on = p.indexOf(it.getAttribute('data-ref')) !== -1;
        b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? 'Saved' : 'Save';
      });
    }
    if (more) more.addEventListener('click', function () { shown += STEP; render(); });
    if (search) search.addEventListener('input', function () { query = search.value.trim().toLowerCase(); render(); });
    gallery.addEventListener('click', function (e) {
      var z = e.target.closest('.g-zoom'), s = e.target.closest('.g-save');
      if (z) {
        var vis = items.filter(visible);
        lbItems = vis.map(function (it) { var b = $('.g-zoom', it); return { full: b.getAttribute('data-full'), label: b.getAttribute('data-label'), alt: $('img', b).alt }; });
        lbShow(vis.indexOf(z.closest('.g-item')));
      }
      if (s) {
        var ref = s.closest('.g-item').getAttribute('data-ref'), p = getPicks(), i = p.indexOf(ref);
        if (i === -1) p.push(ref); else p.splice(i, 1);
        setPicks(p); picksBar();
      }
    });
    render(); picksBar();
  }

  /* Reviews */
  var reviews = $('.reviews');
  if (reviews) reviews.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var all = $$('button', reviews);
    lbItems = all.map(function (x) { return { full: x.getAttribute('data-full'), label: x.getAttribute('data-label'), alt: $('img', x).alt }; });
    lbShow(all.indexOf(b));
  });

  /* Order page: saved picks */
  var picksBox = $('#picks-box');
  if (picksBox) {
    picksBox.value = getPicks().join(', ');
    var st = $('#picks-status');
    $('#picks-copy').addEventListener('click', function () {
      if (!picksBox.value) { st.textContent = 'No saved designs yet. Save some from the Cake Gallery.'; return; }
      copy(picksBox.value, st, 'Image numbers copied.');
    });
    $('#picks-clear').addEventListener('click', function () { setPicks([]); picksBox.value = ''; st.textContent = 'Saved designs cleared.'; });
  }
  function copy(text, statusEl, msg) {
    function done() { statusEl.textContent = msg; }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { statusEl.textContent = 'Could not copy. Select the text and copy it by hand.'; });
    else statusEl.textContent = 'Select the text and copy it by hand.';
  }

  /* Policies and payment numbers come live from Dream Cake Builder, so a change there shows here by itself.
     The page already holds a copy from the last build, used if this lookup fails. */
  var polBox = $('#live-policies'), nums = $$('[data-dcb]');
  if (polBox || nums.length) {
    var SB = 'https://gcorvodfcxhumesttwvj.supabase.co', PK = 'sb_publishable_6ruYyVr__8c65Az5WCsiaA_jD9AcOgb';
    var OK = { B: 1, I: 1, U: 1, STRONG: 1, EM: 1, BR: 1, DIV: 1, P: 1, UL: 1, OL: 1, LI: 1 };
    var EMOJI = /[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u{2661}\u{2665}]/gu;
    function clean(node, into) {
      Array.prototype.forEach.call(node.childNodes, function (n) {
        if (n.nodeType === 3) into.appendChild(document.createTextNode(n.nodeValue.replace(EMOJI, '')));
        else if (n.nodeType === 1) { if (OK[n.tagName]) { var el = document.createElement(n.tagName); into.appendChild(el); clean(n, el); } else if (n.tagName !== 'SCRIPT' && n.tagName !== 'STYLE') clean(n, into); }
      });
    }
    function richNode(h) { var d = document.createElement('div'); d.className = 'rich'; clean(new DOMParser().parseFromString(String(h || ''), 'text/html').body, d); return d; }
    fetch(SB + '/rest/v1/rpc/shop_policies', { method: 'POST', headers: { apikey: PK, Authorization: 'Bearer ' + PK, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_slug: 'sprinklemesilly' }) })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (!d) return;
        nums.forEach(function (el) { var v = d[el.getAttribute('data-dcb')]; if (v !== null && v !== undefined && String(v) !== '') el.textContent = String(v); });
        if (!polBox || !d.policies || !d.policies.length) return;
        var frag = document.createDocumentFragment();
        d.policies.concat(d.terms ? [{ t: 'Terms & Conditions', h: d.terms }] : []).forEach(function (p) {
          var h = document.createElement('h4'); h.textContent = p.t; frag.appendChild(h); frag.appendChild(richNode(p.h));
        });
        polBox.textContent = ''; polBox.appendChild(frag);
      }).catch(function () {});
  }

  /* FAQ search */
  var fs = $('#faq-search');
  if (fs) fs.addEventListener('input', function () {
    var q = fs.value.trim().toLowerCase(), any = false;
    $$('details.qa').forEach(function (d) {
      var ok = !q || d.textContent.toLowerCase().indexOf(q) !== -1;
      d.hidden = !ok; if (ok) any = true;
    });
    $$('.faq-group').forEach(function (g) { g.hidden = !$$('details.qa', g).some(visible); });
    $('#faq-empty').hidden = any;
  });

  /* Contact form: opens the visitor's email app */
  var form = $('form.msg');
  if (form) {
    var status = $('.status', form);
    function body() {
      return 'Name: ' + form.name.value + '\nEmail: ' + form.email.value + '\nAbout: ' + form.topic.value + '\n\n' + form.message.value;
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      window.location.href = 'mailto:hello@sprinklemesilly.com?subject=' + encodeURIComponent('Sprinkle Me Silly: ' + form.topic.value) + '&body=' + encodeURIComponent(body());
      status.textContent = 'Your email app should open with the message filled in. Press Send there.';
    });
    $('#msg-copy').addEventListener('click', function () { copy(body(), status, 'Message copied. Paste it into a new email to hello@sprinklemesilly.com.'); });
  }
})();
