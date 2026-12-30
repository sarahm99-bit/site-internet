# Trois propositions pour donner du relief aux pages de contentieux (textes repris de la page civile)
import os, re
ICI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ICI, '..', '..', '..', 'domaines', 'contentieux-civil.html'), encoding='utf-8').read()
T = re.findall(r'<article id="theme-\d+"[^>]*><h2>(.*?)</h2><p>(.*?)</p></article>', src)
assert len(T) == 5, len(T)
N = len(T)
NOMS = ['Les dossiers', 'Les deux pans', 'Les feuillets']
liens = ''.join(f'<li><a href="#t{i+1}">{t}</a></li>' for i, (t, d) in enumerate(T))
arts = ''.join(f'<article id="t{i+1}" style="--i:{i}"><h2>{t}</h2><p>{d}</p></article>' for i, (t, d) in enumerate(T))
MAIN = {
 1: f'<main class="rel r1"><nav class="fantomes" aria-label="Thèmes"><ul>{liens}</ul></nav>' + ''.join(f'<article id="t{i+1}" style="--i:{i}"><span class="onglet" aria-hidden="true">{t}</span><div class="corps"><h2>{t}</h2><p>{d}</p></div></article>' for i, (t, d) in enumerate(T)) + '</main>',
 2: f'<main class="rel r2"><nav class="pan" aria-label="Thèmes"><div class="encoche" aria-hidden="true"></div><ul>{liens}</ul></nav><div class="textes">{arts}</div></main>',
 3: f'<main class="rel r3"><div class="scene"><video src="assets/videos/domaines/civil-livre-ouvert.mp4" poster="assets/videos/domaines/civil-livre-ouvert.jpg" muted loop playsinline autoplay aria-hidden="true"></video><nav aria-label="Thèmes"><ul>{liens}</ul></nav></div><div class="pile">{arts}</div></main>',
}
CSS = '''<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;600&display=swap" rel="stylesheet">
<style>
    :root { --t: var(--sans); --tw: 600; --tl: -0.035em; }
    [data-police=familjen] { --t: 'Familjen Grotesk', sans-serif; --tl: -0.03em; }
    [data-police=cormorant] { --t: var(--display); --tl: -0.028em; }
    .rel h2, .rel nav a, .methode h2, .methode h3, .others-grid a { font-family: var(--t) !important; font-weight: var(--tw) !important; letter-spacing: var(--tl) !important; word-spacing: 0 !important; }
    .rel { position: relative; } .rel ul { list-style: none; } .rel strong { font-weight: 600; }
    .rel p { font-size: 1.125rem; line-height: 1.7; }
    .nav.sur-fonce .logo, .nav.sur-fonce .logo em { color: var(--blanc) !important; }
    .barre { position: fixed; z-index: 95; left: 20px; bottom: 20px; display: flex; align-items: center; gap: 18px; padding: 10px 16px; background: #fff; color: #2b211c; box-shadow: 0 10px 34px rgba(43, 33, 28, 0.28); font-size: 0.8125rem; }
    .barre a { padding: 6px 2px; border-bottom: 2px solid transparent; } .barre a.ici { border-color: #2b211c; font-weight: 600; }
    .barre select { font: inherit; padding: 6px; border: 1px solid #b9aea3; background: #fff; color: inherit; }
    @media (min-width: 901px) {
        /* 1. Dossiers à onglets qui s'empilent */
        .r1 { padding: 60px 4vw 90px; --h: calc(100vh - 88px); }
        .r1 article { position: sticky; top: 88px; height: var(--h); padding-top: 50px; pointer-events: none; }
        .r1 article > * { pointer-events: auto; }
        .r1 .onglet, .r1 .fantomes li { position: absolute; top: 0; height: 51px; width: calc(20% - 8px); left: calc(var(--i) * 20%); display: flex; align-items: center; padding: 0 18px; border-radius: 7px 7px 0 0; font-size: clamp(0.8rem, 1.05vw, 0.95rem); font-weight: 500; white-space: nowrap; }
        .r1 .corps { height: 100%; padding: 6vh 5vw 11vh; display: grid; grid-template-columns: 1fr 1fr; gap: 6vw; align-items: end; box-shadow: 0 -4px 16px rgba(43, 33, 28, 0.16); }
        .r1 h2 { align-self: start; font-size: clamp(2.6rem, 5.4vw, 5rem); line-height: 0.98; text-wrap: balance; }
        .r1 .onglet, .r1 .corps { background: var(--c); color: var(--e); } .r1 strong { color: inherit; }
        .r1 article { --c: #dccfb9; --e: #2b211c; }
        .r1 article:nth-of-type(2) { --c: #4a3329; --e: #f8f3ec; } .r1 article:nth-of-type(3) { --c: #b9bca3; }
        .r1 article:nth-of-type(4) { --c: #2b211c; --e: #f8f3ec; } .r1 article:nth-of-type(5) { --c: #f8f3ec; }
        .r1 .fantomes { position: sticky; top: 88px; height: 0; } .r1 .fantomes ul { position: relative; }
        .r1 .fantomes li { padding: 0; box-shadow: inset 0 0 0 1px rgba(43, 33, 28, 0.22); }
        .r1 .fantomes a { width: 100%; padding: 15px 18px; font-family: var(--sans) !important; font-weight: 500 !important; letter-spacing: 0 !important; color: var(--texte-2); }
        /* 2. Deux pans et une encoche */
        .r2 { display: grid; grid-template-columns: 46% 54%; }
        .r2 .pan { position: sticky; top: 0; height: 100vh; overflow: hidden; background: #2b211c; }
        .r2 .pan ul { position: absolute; left: 0; right: 0; top: 0; transition: transform 0.9s cubic-bezier(0.22, 1, 0.36, 1); }
        .r2 .pan a { display: block; padding: min(20px, 2vh) 2vw min(20px, 2vh) 7vw; font-size: clamp(1.6rem, 2.7vw, 2.5rem); line-height: 1.08; color: #a89a8d; transition: color 0.45s; }
        .r2 .pan a:hover { color: #f8f3ec; } .r2 .pan a.on { color: #2b211c; }
        .r2 .encoche { position: absolute; left: 4.6vw; right: 0; top: 50%; height: 96px; margin-top: -48px; background: #e8dfd1; transition: height 0.5s, margin 0.5s; }
        .r2 .textes { background: #e8dfd1; }
        .r2 article { min-height: 78vh; display: flex; align-items: center; padding: 0 7vw 0 5vw; }
        .r2 article:first-child { min-height: 100vh; } .r2 article:last-child { min-height: 100vh; }
        .r2 article h2, .r3 article h2 { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
        .r2 article p { max-width: 34rem; font-size: 1.25rem; line-height: 1.65; color: #2b211c; opacity: 0.22; transition: opacity 0.6s; } .r2 article.on p { opacity: 1; }
        /* 3. Feuillets posés sur l'image */
        .r3 { background: #2b211c; --h: 58vh; --g: 46vh; }
        .r3 .scene { position: sticky; top: 0; height: 100vh; overflow: hidden; }
        .r3 .scene video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: brightness(0.42) sepia(0.25); }
        .r3 .scene nav { position: absolute; left: 7vw; top: 50%; transform: translateY(-50%); }
        .r3 .scene a { display: block; padding: 1.1vh 0; font-size: clamp(1.5rem, 2.4vw, 2.2rem); line-height: 1.1; color: #c9bdb0; transition: color 0.4s, transform 0.7s cubic-bezier(0.22, 1, 0.36, 1); }
        .r3 .scene a.on { color: #fff; transform: translateX(22px); }
        .r3 .pile { position: relative; margin: -100vh 6vw 0 auto; width: 43vw; padding: 21vh 0 21vh; }
        .r3 article { position: sticky; top: calc(17vh + var(--i) * 14px); height: var(--h); margin-top: var(--g); display: flex; align-items: center; padding: 5vh 4vw; background: #fbf7f0; box-shadow: 0 -2px 0 rgba(43, 33, 28, 0.07), 0 24px 50px rgba(0, 0, 0, 0.42); transform: translateX(calc(var(--i) * 9px)); }
        .r3 article:first-child { margin-top: 0; }
        .r3 article p { color: #3d322b; font-size: clamp(1rem, 1.35vw, 1.2rem); } .r3 strong { color: #2b211c; }
    }
    @media (max-width: 900px) {
        .fantomes, .onglet, .r2 .pan, .r3 .scene { display: none; }
        .rel article { padding: 34px 20px; } .rel h2 { font-size: 1.8rem; line-height: 1.1; margin-bottom: 14px; } .rel p { font-size: 1.0625rem; }
        .rel article:nth-of-type(odd) { background: #e8dfd1; } .rel article:nth-of-type(even) { background: #2b211c; color: #f8f3ec; } .rel article:nth-of-type(even) strong { color: inherit; }
        .barre { left: 0; right: 0; bottom: 0; padding: 8px 12px; font-size: 0.75rem; justify-content: space-between; gap: 8px; } .barre label span { display: none; }
    }
    @media (prefers-reduced-motion: reduce) { .rel * { transition: none !important; } }
</style>'''
JS = '''<script>
(function () {
    var rel = document.querySelector('.rel'), v = +rel.className.slice(-1), nav = document.getElementById('nav');
    var liens = [].slice.call(rel.querySelectorAll('nav a')), arts = [].slice.call(rel.querySelectorAll('article')), actif = -1;
    var liste = rel.querySelector('.pan ul'), encoche = rel.querySelector('.encoche');
    if (v === 1) [].slice.call(rel.querySelectorAll('.fantomes li')).forEach(function (l, i) { l.style.setProperty('--i', i); });
    function placer() {
        if (v !== 2 || innerWidth <= 900) return;
        var a = liens[actif].parentNode, h = a.offsetHeight + 14;
        liste.style.transform = 'translateY(' + (innerHeight / 2 - a.offsetTop - a.offsetHeight / 2) + 'px)';
        encoche.style.height = h + 'px'; encoche.style.marginTop = -h / 2 + 'px';
    }
    function suivre() {
        var n = 0, z = rel.getBoundingClientRect();
        arts.forEach(function (a, i) { var r = a.getBoundingClientRect(); if (r.top < innerHeight * (v === 2 ? 0.5 : 0.55)) n = i; });
        nav.classList.toggle('sur-fonce', v > 1 && innerWidth > 900 && z.top < 40 && z.bottom > 40);
        if (n === actif) return; actif = n;
        arts.forEach(function (a, i) { a.classList.toggle('on', i === n); }); liens.forEach(function (l, i) { l.classList.toggle('on', i === n); }); placer();
    }
    function cible(i) {
        var h = rel.getBoundingClientRect().top + scrollY;
        if (v === 1) return h + 60 - 88 + i * arts[0].offsetHeight;
        if (v === 3) return h + innerHeight * 0.21 - innerHeight * 0.17 + i * (arts[0].offsetHeight + innerHeight * 0.46);
        var r = arts[i].getBoundingClientRect(); return r.top + scrollY + r.height / 2 - innerHeight / 2;
    }
    liens.forEach(function (l, i) { l.addEventListener('click', function (e) { e.preventDefault(); scrollTo({ top: cible(i), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }); });
    addEventListener('scroll', function () { requestAnimationFrame(suivre); }, { passive: true }); addEventListener('resize', function () { suivre(); placer(); });
    var s = document.querySelector('.barre select'), m; try { m = localStorage.getItem('police-relief'); } catch (e) {}
    function police(p) { document.documentElement.dataset.police = p; s.value = p; if (document.fonts) document.fonts.ready.then(placer); placer(); }
    suivre(); police(m || 'albert');
    s.addEventListener('change', function () { police(s.value); try { localStorage.setItem('police-relief', s.value); } catch (e) {} });
})();
</script>'''
for v in (1, 2, 3):
    m = MAIN[v].replace('assets/', '../assets/')
    h, k = re.subn(r'<main class="body1 m-suivi">.*?</main>\s*<script>.*?</script>', lambda _: m, src, count=1, flags=re.S)
    assert k == 1
    barre = '<div class="barre">' + ''.join(f'<a href="{i}.html"{" class=" + chr(34) + "ici" + chr(34) if i == v else ""}>{i}. {n}</a>' for i, n in enumerate(NOMS, 1)) + '<label><span>Titres : </span><select aria-label="Police des titres"><option value="albert">Albert Sans</option><option value="familjen">Familjen Grotesk</option><option value="cormorant">Cormorant (actuelle)</option></select></label></div>'
    h = h.replace('</head>', CSS + '\n</head>', 1).replace('</body>', barre + JS + '\n</body>', 1).replace('<title>', f'<title>Relief {v} : ', 1)
    h = re.sub(r'((?:href|src|poster)=")(?!https?:|#|mailto:|tel:|data:|\d\.html)([^"]+)"', lambda x: x[1] + ('../../../' + x[2][3:] if x[2].startswith('../') else '../../../domaines/' + x[2]) + '"', h)
    open(os.path.join(ICI, f'{v}.html'), 'w', encoding='utf-8').write(h)
print('ok')
