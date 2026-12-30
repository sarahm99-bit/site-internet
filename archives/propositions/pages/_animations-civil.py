# Génère animations-civil.html à partir des vrais textes de la page civile du 29 décembre (copie contentieux-civil-avant-titres-fixes.html)
import os, re
ICI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ICI, 'contentieux-civil-avant-titres-fixes.html'), encoding='utf-8').read()
T = re.findall(r'<article class="ligne[^"]*"><h3>(.*?)</h3><p>(.*?)</p></article>', src)
assert T, 'aucun thème trouvé'
N = len(T)
ETC = '<p class="etc">Et bien d’autres situations.</p>'

lignes = ''.join(f'<article class="obs"><h3><span>{t}</span></h3><p>{d}</p></article>' for t, d in T)
index = ''.join(f'<article class="{"on" if i == 0 else ""}"><h3><button type="button" aria-expanded="{"true" if i == 0 else "false"}">{t}</button></h3><div class="x"><div><p>{d}</p></div></div></article>' for i, (t, d) in enumerate(T))
ep_t = ''.join(f'<span class="{"on" if i == 0 else ""}">{t}</span>' for i, (t, d) in enumerate(T))
ep_p = ''.join(f'<article class="{"on" if i == 0 else ""}"><h3>{t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(T))
gauche = lambda i: f'<div class="pg g"><h3>{T[i][0]}</h3></div>'
droite = lambda i: f'<div class="pg d"><p>{T[i][1]}</p></div>'
feuilles = ''.join(f'<div class="feuille" style="z-index:{N - i}"><div class="face av">{droite(i)}</div><div class="face ar">{gauche(i + 1)}</div></div>' for i in range(N - 1))
signets = ''.join(f'<button type="button" class="{"on" if i == 0 else ""}">{t}</button>' for i, (t, d) in enumerate(T))
livre_mobile = ''.join(f'<article><h3>{t}</h3><p>{d}</p></article>' for t, d in T)
surl = ''.join(f'<article class="obs"><h3>{t}</h3><p>{d}</p></article>' for t, d in T)

def prop(n, titre, desc, contenu, rejouer=False):
    b = '<button type="button" class="rejouer">Rejouer</button>' if rejouer else ''
    return f'<section class="prop" id="p{n}"><header class="ph"><div><h2>{n}. {titre}</h2><p>{desc}</p></div>{b}</header>{contenu}</section>'

corps = ''.join([
    prop(1, 'Les filets qui se tracent', 'La mise en page actuelle, animée : au défilement, chaque filet se trace de gauche à droite, le titre monte derrière lui, puis le texte apparaît. Le plus sobre.', f'<div class="p1">{lignes}</div>{ETC}', True),
    prop(2, 'Le grand index', 'Les catégories en très grand, comme un sommaire de revue. Celle qu’on survole (ou qu’on touche) reste nette et s’ouvre, les autres s’estompent.', f'<div class="p2">{index}</div>{ETC}'),
    prop(3, 'Le titre qui reste', 'La catégorie reste fixe à gauche pendant que les textes défilent à droite ; elle change quand on passe au sujet suivant. Fais défiler la page pour voir l’effet.', f'<div class="p3"><div class="fixe"><div class="titres" aria-hidden="true">{ep_t}</div><div class="jauge" aria-hidden="true"><i></i></div></div><div class="textes">{ep_p}</div></div>{ETC}'),
    prop(4, 'Le livre', 'En écho à la vidéo du livre ouvert : la catégorie sur la page de gauche, l’explication à droite, et la page se tourne d’un sujet à l’autre.', f'<div class="p4"><div class="livre"><div class="base g">{gauche(0)}</div><div class="base d">{droite(N - 1)}</div>{feuilles}</div><div class="signets" role="group" aria-label="Catégories">{signets}</div><div class="simple">{livre_mobile}</div></div>{ETC}'),
    prop(5, 'Le surligneur', 'Comme un code annoté : le texte est posé en plus grand, et un trait de surligneur vert passe sur les mots importants quand on arrive dessus.', f'<div class="p5">{surl}</div>{ETC}', True),
])

CSS = open(os.path.join(ICI, '_animations-civil.css'), encoding='utf-8').read()
JS = open(os.path.join(ICI, '_animations-civil.js'), encoding='utf-8').read()
html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Contentieux civil : propositions d’animations</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Albert+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js');</script>
<style>
{CSS}</style>
</head>
<body>
<header class="intro">
    <h1>Contentieux civil : annoncer les catégories</h1>
    <p>Cinq animations sur les mêmes textes. Survole, clique et fais défiler pour les voir vivre.</p>
    <nav aria-label="Propositions"><a href="#p1">1. Filets</a><a href="#p2">2. Grand index</a><a href="#p3">3. Titre qui reste</a><a href="#p4">4. Livre</a><a href="#p5">5. Surligneur</a></nav>
</header>
{corps}
<script>
{JS}</script>
</body>
</html>
'''
open(os.path.join(ICI, 'animations-civil.html'), 'w', encoding='utf-8').write(html)
print('ok', N, len(html))
