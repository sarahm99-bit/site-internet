(function () {
    var $ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

    // 1 et 5 : déclenchés à l'arrivée à l'écran, avec un bouton pour rejouer
    $('.p5 article').forEach(function (a) { $('strong', a).forEach(function (s, k) { s.style.setProperty('--k', k); }); });
    var io = new IntersectionObserver(function (en) {
        en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.35, rootMargin: '0px 0px -8% 0px' });
    $('.obs').forEach(function (el) { io.observe(el); });
    $('.rejouer').forEach(function (b) {
        b.addEventListener('click', function () {
            var els = $('.obs', b.closest('.prop'));
            els.forEach(function (el) { io.unobserve(el); el.classList.remove('in'); });
            setTimeout(function () { els.forEach(function (el) { io.observe(el); }); }, 450);
        });
    });

    // 2 : grand index
    var idx = $('.p2 article');
    idx.forEach(function (a) {
        function ouvrir() { idx.forEach(function (x) { var on = x === a; x.classList.toggle('on', on); x.querySelector('button').setAttribute('aria-expanded', on); }); }
        a.querySelector('button').addEventListener('mouseenter', ouvrir);
        a.querySelector('button').addEventListener('focus', ouvrir);
        a.querySelector('button').addEventListener('click', ouvrir);
    });

    // 3 : le titre suit le texte le plus proche du centre de l'écran
    var arts = $('.p3 article'), tits = $('.p3 .titres span'), jauge = document.querySelector('.p3 .jauge i'), zone = document.querySelector('.p3 .textes'), attente = false;
    function suivre() {
        attente = false;
        var c = innerHeight / 2, best = 0, d = Infinity;
        arts.forEach(function (a, i) { var r = a.getBoundingClientRect(), m = Math.abs((r.top + r.bottom) / 2 - c); if (m < d) { d = m; best = i; } });
        arts.forEach(function (a, i) { a.classList.toggle('on', i === best); });
        tits.forEach(function (t, i) { t.classList.toggle('on', i === best); t.classList.toggle('avant', i < best); });
        var z = zone.getBoundingClientRect();
        jauge.style.transform = 'scaleY(' + Math.max(0, Math.min(1, (c - z.top) / z.height)).toFixed(3) + ')';
    }
    addEventListener('scroll', function () { if (!attente) { attente = true; requestAnimationFrame(suivre); } }, { passive: true });
    addEventListener('resize', suivre); suivre();

    // 4 : le livre ; chaque signet tourne les pages jusqu'à son sujet
    var feuilles = $('.feuille'), signets = $('.signets button'), page = 0;
    function aller(n) {
        n = Math.max(0, Math.min(feuilles.length, n));
        var sens = n > page ? 1 : -1, reste = Math.abs(n - page);
        feuilles.forEach(function (f, i) {
            var t = i < n; if (f.classList.contains('tournee') === t) return;
            var rang = sens > 0 ? i - page : page - 1 - i;
            f.style.transitionDelay = (rang * 140) + 'ms';
            f.classList.toggle('tournee', t);
            setTimeout(function () { f.style.zIndex = t ? i + 1 : feuilles.length + 1 - i; }, rang * 140 + 550);
        });
        page = n;
        signets.forEach(function (b, i) { b.classList.toggle('on', i === n); });
        return reste;
    }
    signets.forEach(function (b, i) { b.addEventListener('click', function () { aller(i); }); });
    document.querySelector('.livre').addEventListener('click', function (e) {
        var r = this.getBoundingClientRect(); aller(page + (e.clientX > r.left + r.width / 2 ? 1 : -1));
    });
})();
