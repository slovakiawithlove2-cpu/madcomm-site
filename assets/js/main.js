// Sticky header: show a hairline border once the page is scrolled.
(function () {
  var h = document.getElementById('site-header');
  if (!h) return;
  function onScroll() { h.classList.toggle('scrolled', window.scrollY > 4); }
  // Mobile menu (hamburger)
  var btn = h.querySelector('.menu-btn');
  function setOpen(open) { h.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); }
  if (btn) {
    btn.addEventListener('click', function () { setOpen(btn.getAttribute('aria-expanded') !== 'true'); });
    h.querySelectorAll('.nav a').forEach(function (a) { a.addEventListener('click', function () { setOpen(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();

// Package picker: selecting a card syncs the contact form's package field.
(function () {
  var cards = document.querySelectorAll('.pkg');
  var select = document.getElementById('f-pkg');
  function pick(id) {
    cards.forEach(function (c) { c.setAttribute('aria-pressed', String(c.dataset.id === id)); });
    if (select) select.value = id;
  }
  cards.forEach(function (c) { c.addEventListener('click', function () { pick(c.dataset.id); }); });
  if (select) select.addEventListener('change', function () { pick(select.value); });

  // Contact form: opens the visitor's email app with the message filled in.
  var form = document.getElementById('contact-form');
  if (!form) return;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var pkgName = select ? select.options[select.selectedIndex].text : '';
    var body = (d.get('message') || '') + '\n\n' + d.get('name') + '\n' + d.get('email') + '\n' + form.dataset.pkgLabel + ': ' + pkgName;
    window.location.href = 'mailto:' + form.dataset.to + '?subject=' + encodeURIComponent(form.dataset.subject + ' – ' + pkgName) + '&body=' + encodeURIComponent(body);
    form.style.display = 'none';
    document.getElementById('thanks').style.display = 'block';
  });
})();

// Back-to-top arrow: appears after scrolling down, scrolls smoothly to the top.
(function () {
  var b = document.getElementById('to-top');
  if (!b) return;
  function onScroll() { b.classList.toggle('show', window.scrollY > 600); }
  b.addEventListener('click', function (e) {
    e.preventDefault();
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    history.replaceState(null, '', location.pathname);
  });
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
