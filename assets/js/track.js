// Counts the clicks this site is for: "Let's chat", the resume and "Try it live".
// Custom events need Vercel's Pro plan, so each click is sent to Web Analytics as a
// pageview of a made-up path instead, e.g. /events/lets-chat/siri-reimagined.
// Filter the Pages list by "/events/" to see them. They add to total pageviews.
(function () {
  function slug(s) {
    return String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  }
  var here = slug(location.pathname.replace(/^\/(projects\/)?/, '').replace(/(^|\/)index\.html$|\.html$/, '')) || 'home';

  function send(name, label) {
    var path = '/events/' + name + '/' + (label || here);
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    window.va('pageview', { route: path, path: path });
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (a.hasAttribute('data-user') || href.indexOf('mailto:') === 0) {
      send('lets-chat');
    } else if (href.indexOf('chae-kim-resume.pdf') > -1) {
      send('resume');
    } else if (a.hasAttribute('data-live') || a.classList.contains('btn--live')) {
      var m = /^Try (.+) live$/.exec(a.getAttribute('aria-label') || '');
      send('try-live', slug(m ? m[1] : here));
    }
  }, true);
})();
