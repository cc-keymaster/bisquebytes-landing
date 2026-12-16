(function () {
  var root = document.documentElement;
  var titleDe = document.title;
  var buttons = document.querySelectorAll('[data-set-lang]');
  // The language travels in the link (?lang=en), so nothing is stored in the browser.
  function setLang(lang) {
    root.lang = lang;
    document.title = lang === 'en' ? root.getAttribute('data-title-en') : titleDe;
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === lang)); });
    document.querySelectorAll('a[data-page]').forEach(function (a) {
      var parts = a.getAttribute('data-page').split('#');
      a.setAttribute('href', parts[0] + '?lang=' + lang + (parts[1] ? '#' + parts[1] : ''));
    });
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang')); }); });
  var asked = new URLSearchParams(location.search).get('lang');
  var browser = (navigator.language || 'de').toLowerCase().indexOf('de') === 0 ? 'de' : 'en';
  setLang(asked === 'de' || asked === 'en' ? asked : browser);

  var btn = document.querySelector('.menu-btn'), nav = document.querySelector('.nav');
  nav.addEventListener('click', function (e) {
    if (e.target.closest('a[href^="#"]')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
  });
  btn.addEventListener('click', function () { btn.setAttribute('aria-expanded', String(nav.classList.toggle('open'))); });
})();
