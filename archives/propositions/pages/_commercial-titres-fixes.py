# Essai : les titres qui suivent la lecture sur le Contentieux commercial, avec des effets à activer un par un
import os, re
ICI = os.path.dirname(os.path.abspath(__file__))
DOM = os.path.join(ICI, '..', '..', 'domaines')
src = open(os.path.join(ICI, 'contentieux-commercial-mosaique.html'), encoding='utf-8').read()
civil = open(os.path.join(DOM, 'contentieux-civil.html'), encoding='utf-8').read()
suivi_js = re.search(r'</main>\s*(<script>.*?</script>)', civil, re.S).group(1)
T = re.findall(r'<article class="tuile[^>]*>.*?<h3>(.*?)</h3>.*?<div class="t-corps"><p>(.*?)</p></div></article>', src, re.S)
assert len(T) == 6, len(T)
def couper(d):
    i = d.index('. ') + 1
    return f'<span class="acc">{d[:i]}</span> <span class="reste">{d[i:].strip()}</span>' 
def corps(d):
    return couper(d) if '. ' in d else f'<span class="acc">{d}</span>'
T = [(t.replace('post-acquisition', '<span style="white-space:nowrap">post-acquisition</span>'), d) for t, d in T]
on = lambda i: ' class="on"' if i == 0 else ''
titres = ''.join(f'<li><a href="#theme-{i+1}"{on(i)}>{t}</a></li>' for i, (t, d) in enumerate(T))
textes = ''.join(f'<article id="theme-{i+1}"{on(i)}><h2>{t}</h2><p>{corps(d)}</p></article>' for i, (t, d) in enumerate(T))
main = f'''<main class="body1 essai">
    <div class="suivi">
        <nav class="s-titres" aria-label="Thèmes"><ul>{titres}</ul></nav>
        <div class="s-filet" aria-hidden="true"><i></i></div>
        <div class="s-textes">{textes}</div>
    </div>
</main>
{suivi_js}'''
CSS = '''<style>
    .essai { transition: background-color 1.1s, box-shadow 1.1s; clip-path: inset(0 -100vmax); }
    .essai .s-titres a { font-size: clamp(1.7rem, 2.6vw, 2.35rem); padding: 10px 0; text-wrap: balance; }
    .s-filet { display: none; }
    @media (min-width: 901px) {
        .f-filet .suivi { grid-template-columns: minmax(0, 6fr) 1px minmax(0, 7fr); gap: 3.2vw; }
        .f-filet .s-filet { display: block; position: sticky; top: 19vh; height: 62vh; background: rgba(43, 33, 28, 0.15); }
        .s-filet i { position: absolute; left: -0.5px; top: 0; width: 2px; height: 100%; background: var(--brun); transform-origin: top; transform: scaleY(0); }
        .f-degrade .s-titres a { color: #857a6f; }
        .f-degrade .s-titres a.pres { color: #6b5c51; }
        .f-degrade .s-titres a.on { color: var(--noir); }
        .f-devoile .suivi.anime .s-textes article { opacity: 1; }
        .f-devoile .s-textes .acc, .f-devoile .s-textes .reste { opacity: 0; transform: translateY(26px); transition: opacity 0.35s, transform 0.35s; }
        .f-devoile .s-textes .on .acc, .f-devoile .s-textes .on .reste { opacity: 1; transform: none; transition: opacity 0.9s, transform 1.1s cubic-bezier(0.22, 1, 0.36, 1); transition-delay: 0.12s; }
        .f-devoile .s-textes .on .reste { transition-delay: 0.32s; }
        .f-devoile .s-textes .acc, .f-devoile .s-textes .reste { display: block; }
    }
    .f-accroche .s-textes .acc { display: block; font-family: var(--serif); font-weight: 500; font-size: clamp(1.35rem, 1.95vw, 1.75rem); line-height: 1.36; letter-spacing: -0.012em; color: var(--noir); }
    .f-accroche .s-textes .acc strong { font-weight: 600; }
    .f-accroche .s-textes .reste { display: block; margin-top: 20px; font-size: 1rem; line-height: 1.75; }
    .reglages { position: fixed; z-index: 90; right: 24px; bottom: 24px; width: 236px; padding: 16px 18px 14px; border-radius: 16px; background: var(--noir); color: var(--blanc); font-size: 0.875rem; }
    .reglages p { font-weight: 600; margin-bottom: 8px; }
    .reglages label { display: flex; align-items: center; gap: 10px; padding: 5px 0; cursor: pointer; }
    .reglages input { width: 16px; height: 16px; accent-color: #b9bca3; }
    @media (max-width: 900px) { .reglages { display: none; } }
    @media (prefers-reduced-motion: reduce) { .essai, .essai * { transition: none !important; } }
</style>'''
PANNEAU = '''<form class="reglages" aria-label="Effets de l'essai"><p>Effets à comparer</p>
    <label><input type="checkbox" value="accroche" checked>Première phrase en grand</label>
    <label><input type="checkbox" value="filet" checked>Filet de lecture</label>
    <label><input type="checkbox" value="devoile" checked>Texte qui se dévoile</label>
    <label><input type="checkbox" value="degrade" checked>Titres en dégradé</label>
    <label><input type="checkbox" value="fond" checked>Fond qui change</label>
</form>
<script>
(function () {
    var main = document.querySelector('.essai'), liens = [].slice.call(main.querySelectorAll('.s-titres a')), zone = main.querySelector('.s-textes'), jauge = main.querySelector('.s-filet i');
    var fonds = ['#f2ece3', '#ebe2d5', '#e9e4d5', '#eee2d7', '#e6ddcf', '#f2ece3'], cases = [].slice.call(document.querySelectorAll('.reglages input'));
    function maj() {
        var n = liens.findIndex(function (l) { return l.classList.contains('on'); }), z = zone.getBoundingClientRect(), f = main.classList.contains('f-fond') && innerWidth > 900 ? fonds[n] : '';
        liens.forEach(function (l, i) { l.classList.toggle('pres', Math.abs(i - n) === 1); });
        jauge.style.transform = 'scaleY(' + Math.max(0, Math.min(1, (innerHeight / 2 - z.top) / z.height)) + ')';
        main.style.backgroundColor = f; main.style.boxShadow = f ? '0 0 0 100vmax ' + f : '';
    }
    function regler() { cases.forEach(function (c) { main.classList.toggle('f-' + c.value, c.checked); }); dispatchEvent(new Event('resize')); maj(); }
    cases.forEach(function (c) { c.checked = true; c.addEventListener('change', regler); });
    addEventListener('scroll', function () { requestAnimationFrame(function () { requestAnimationFrame(maj); }); }, { passive: true });
    addEventListener('resize', maj); regler();
})();
</script>'''
html = re.sub(r'<main class="body1">.*?</main>', lambda m: main, src, count=1, flags=re.S)
html = html.replace('</head>', CSS + '\n</head>', 1).replace('</body>', PANNEAU + '\n</body>', 1)
# la page est deux dossiers plus loin que domaines/ : on corrige les adresses
html = re.sub(r'((?:href|src|poster)=")(?!https?:|#|mailto:|tel:|data:)([^"]+)"', lambda m: m[1] + (('../../' + m[2][3:]) if m[2].startswith('../') else '../../domaines/' + m[2]) + '"', html)
html = html.replace('<title>', '<title>Essai : ', 1)
open(os.path.join(ICI, 'commercial-titres-fixes.html'), 'w', encoding='utf-8').write(html)
print('ok', len(html))
