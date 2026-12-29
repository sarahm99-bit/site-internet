import re
import os
import os
OUT=os.path.dirname(os.path.abspath(__file__))+'/'
V='../assets/videos/domaines/'
IDX='../version-portrait/index.html'

PAGES={
 'contentieux-civil': dict(
   num='01', title='Contentieux civil', design=1, h2='Faire valoir vos droits.',
   catch="Vous êtes une société ou un particulier impliqué dans un litige civil et souhaitez faire valoir vos droits.",
   intro="Un différend avec un bailleur, une assurance, un professionnel ou un voisin peut vite devenir lourd à porter. J'analyse votre situation, je recherche une issue amiable lorsqu'elle est possible et, à défaut, je défends vos intérêts devant les juridictions civiles.",
   video='civil-livre-ouvert',
   suivi=True,
   etc=("Et bien d'autres situations", "<strong>Prêt entre particuliers</strong> non remboursé, contrat mal exécuté, <strong>annulation d'une vente</strong>, somme versée à tort, <strong>trouble anormal de voisinage</strong>, etc."),
   cards=[
     ("Responsabilité civile", "Toute personne qui cause un dommage à autrui par sa faute est tenue de le réparer. La <strong>responsabilité civile</strong> permet d'obtenir l'<strong>indemnisation d'un préjudice</strong> corporel, matériel ou moral, que le dommage résulte d'un accident, d'une négligence ou du fait d'une chose ou d'une personne dont on doit répondre.", ""),
     ("Vices cachés et malfaçons", "Un bien, mobilier ou immobilier, présente un <strong>défaut caché</strong> qui le rend impropre à son usage, ou des travaux sont affectés de <strong>malfaçons</strong>. La garantie des vices cachés permet d'obtenir la restitution du prix ou sa réduction, à condition d'agir <strong>dans les deux ans</strong> suivant la découverte du vice ; pour les travaux, les garanties de <strong>parfait achèvement</strong>, <strong>biennale</strong> et <strong>décennale</strong>, ou la responsabilité de l'entreprise, peuvent être mobilisées.", ""),
     ("Assurances", "Refus de garantie, indemnisation insuffisante, retard de paiement : face à un assureur, tout part de ce que prévoit le <strong>contrat d'assurance</strong>. Les actions qui en découlent se prescrivent en principe <strong>par deux ans</strong>, d'où l'intérêt d'agir sans attendre.", ""),
     ("Cautionnement", "Vous vous êtes porté <strong>caution personnelle</strong> pour un proche ou pour une société, et l'on vous réclame aujourd'hui une dette qui n'est pas la vôtre ? Je vous assiste pour examiner votre engagement et défendre vos intérêts face au créancier.", ""),
   ],
   items=["Actions en responsabilité civile","Cautionnements","Baux d'habitation et loyers impayés","Indemnisation par les assurances","Contentieux de la consommation","Litiges de la construction et malfaçons"]),
 'contentieux-commercial': dict(
   num='02', title='Contentieux commercial', design=1, h2='Défendre votre activité.',
   catch="Vous faites face à un différend dans le cadre de vos relations d'affaires.",
   intro="Un litige avec un partenaire, un concurrent ou un associé peut fragiliser votre activité. J'évalue les enjeux et les risques avec vous, puis je défends vos intérêts, par la négociation comme devant les juridictions commerciales.",
   video='civil-echecs-noir-blanc',
   suivi=True,
   fonds=['#f2ece3','#ebe2d5','#e9e4d5','#eee2d7','#e6ddcf','#f2ece3'],
   cards=[
     ("Responsabilité contractuelle", "Elle couvre les litiges nés de <strong>l'exécution d'un contrat</strong> : marchandise non livrée ou non conforme, prestation mal exécutée, retard, engagement non tenu. Selon les cas, il est possible de demander l'<strong>exécution forcée</strong>, une réduction du prix, la <strong>résolution du contrat</strong> ou des <strong>dommages et intérêts</strong>.", ""),
     ("Rupture brutale de relations commerciales", "La loi sanctionne le fait de mettre fin, même partiellement, à une <strong>relation commerciale établie</strong> sans <strong>préavis écrit suffisant</strong>, compte tenu notamment de sa durée. Elle sanctionne aussi le fait d'obtenir, <strong>sous la menace d'une rupture</strong>, des conditions manifestement abusives.", "brun"),
     ("Recouvrement de créances", "Une facture reste impayée malgré les relances. Un <strong>courrier d'avocat</strong> suffit parfois à débloquer la situation ; à défaut, plusieurs voies s'offrent au créancier : <strong>injonction de payer</strong>, <strong>référé-provision</strong> ou <strong>action au fond</strong>. À l'inverse, une somme réclamée peut être contestée si elle n'est pas due.", ""),
     ("Contentieux de la concurrence", "Ce contentieux regroupe les litiges nés des relations avec vos concurrents et vos partenaires sur le marché. La concurrence est libre, mais encadrée : <strong>concurrence déloyale</strong> (dénigrement, confusion, désorganisation d'une entreprise), <strong>parasitisme</strong>, ou encore <strong>pratiques restrictives de concurrence</strong>, comme le fait d'imposer à un partenaire un déséquilibre significatif dans les obligations des parties.", ""),
     ("Contentieux <span class=\"nb\">post-acquisition</span> de société", "Après le rachat d'une société, des dettes ou des risques non révélés peuvent apparaître : la <strong>garantie d'actif et de passif</strong> permet alors, dans les conditions prévues par l'acte de cession, d'en obtenir la prise en charge par le cédant. Le calcul du <strong>prix définitif</strong> peut aussi donner lieu à contestation.", "vert"),
     ("Associés et dirigeants", "J'interviens également dans les litiges qui touchent à la vie de la société : <strong>conflits entre associés</strong> ou mise en cause de la <strong>responsabilité d'un dirigeant</strong>.", ""),
   ],
   items=["Inexécution, retard ou mauvaise exécution contractuelle","Responsabilité civile délictuelle","Concurrence déloyale et parasitisme","Rupture brutale de relations commerciales","Conflits entre associés","Contrefaçon","Recouvrement de créances"]),
 'conseil-juridique': dict(
   num='03', title='Conseil juridique', design=1, h2='Anticiper plutôt que subir.',
   catch="Vous souhaitez sécuriser vos relations d'affaires, protéger vos créations ou bénéficier d'un appui juridique régulier.",
   intro="Bien rédiger un contrat, protéger une création, disposer d'un appui juridique au quotidien : le conseil permet d'anticiper les difficultés plutôt que de les subir, et de prendre vos décisions en connaissance de cause.",
   video='conseil-echecs',
   pi_note="Je me forme régulièrement en propriété intellectuelle : droit des marques, droit d'auteur, procédures de saisie-contrefaçon.",
   groups=[("Rédaction contractuelle",["Négociation et renégociation de contrats","CGV","Contrats commerciaux","Contrats de prestations de service","Contrats fournisseurs","Accords de consortium","Protocoles d'accords transactionnels"]),
           ("Propriété intellectuelle",["Contrats de licence","Cessions de droits d'auteur","Accords de confidentialité et secret des affaires","Consultations sur les moyens de protection de vos créations et projets","Recherches d'antériorité de marques"]),
           ("Support juridique des entreprises",["Service juridique externalisé","Formations juridiques sur mesure pour vos équipes"])]),
}
PAGES['propriete-intellectuelle']=dict(
   num='04', title='Propriété intellectuelle', design=1, video=None,
   catch="Protéger vos créations, vos marques et vos savoir-faire, et les défendre en cas d'atteinte.",
   parts=[
     ("Conseil", [
       ("Contrats de licence et cessions de droits", "Céder ou concéder des droits d'auteur, une marque ou un logiciel suppose un contrat précis : étendue des droits, territoire, durée, rémunération. En droit d'auteur, chaque droit cédé doit être mentionné distinctement et son domaine d'exploitation délimité."),
       ("Protection de vos créations et de vos marques", "Dépôt de marque, protection par le droit d'auteur, dessins et modèles : je vous aide à choisir les moyens de protéger vos créations et vos projets, et à vérifier au préalable l'existence de marques antérieures."),
       ("Confidentialité et secret des affaires", "Avant de partager des informations stratégiques avec un partenaire, un prestataire ou un investisseur, un accord de confidentialité et des clauses adaptées permettent de les protéger."),
     ]),
     ("Contentieux", [
       ("Contrefaçon", "Reproduire ou imiter une marque, une œuvre protégée ou un dessin et modèle sans l'autorisation de son titulaire constitue une contrefaçon. Différentes procédures permettent d'en faire constater les actes, notamment par une saisie-contrefaçon, d'en obtenir la cessation et d'être indemnisé."),
     ]),
   ],
   note="Je me forme régulièrement en propriété intellectuelle : droit des marques, droit d'auteur, procédures de saisie-contrefaçon.")
ORDER=['contentieux-civil','contentieux-commercial','conseil-juridique','propriete-intellectuelle']
HONORAIRES=dict(
   num='', title='Honoraires', design=1, video=None, crumb_simple=True,
   catch="Des honoraires adaptés à votre situation, convenus avec vous avant toute intervention.",
   parts=[
     ("Les modes de rémunération", [
       ("Au temps passé", "Le temps consacré à votre dossier est facturé selon un taux horaire adapté à votre situation, que vous soyez un particulier ou une entreprise. La convention indique une estimation du temps nécessaire et un budget prévisionnel."),
       ("Au forfait", "Pour une mission bien délimitée, un montant global est fixé à l'avance. La convention précise ce qu'il comprend et les éventuels frais en sus."),
       ("Par abonnement", "Pour un accompagnement régulier, un abonnement définit le contenu des prestations, leur durée et leurs modalités."),
       ("Honoraire de résultat", "En complément d'un honoraire fixe, un honoraire de résultat peut être convenu, versé en cas de succès. Les honoraires ne peuvent en revanche pas dépendre uniquement du résultat."),
     ]),
   ],
   note="Dans tous les cas, une convention d'honoraires écrite est établie avec vous avant toute intervention.")

HEAD='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}, Sarah Mostfa, avocate au Barreau de Lyon</title>
<meta name="description" content="{catch}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,600&family=Albert+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
    *, *::before, *::after {{ margin: 0; padding: 0; box-sizing: border-box; }}
    :root {{
        /* Même palette que la page principale */
        --vert: #5f6650; --vert-dark: #4d5341; --beige: #e6dccb; --noir: #2b211c; --blanc: #f8f3ec; --brun: #4a3329; --texte-2: #6b5c51;
        --fond-1: #e8dfd1; --fond-2: #f2ece3; --nacre: var(--fond-1);
        --serif: 'Cormorant Garamond', Georgia, serif; --display: 'Cormorant Garamond', Georgia, serif; --sans: 'Albert Sans', system-ui, sans-serif;
        --ease: cubic-bezier(0.22, 1, 0.36, 1);
    }}
    body {{ font-family: var(--sans); background: var(--fond-2); color: var(--noir); -webkit-font-smoothing: antialiased; }}
    a {{ color: inherit; text-decoration: none; }}

    .nav {{ position: fixed; top: 0; left: 0; right: 0; z-index: 100; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 22px 5vw; transition: background-color 0.6s, padding 0.4s; }}
    .nav.scrolled {{ background: transparent; padding: 14px 5vw; }}
    .logo {{ font-family: var(--serif); font-size: 1.6rem; font-weight: 600; letter-spacing: -0.04em; }}
    .logo em {{ font-style: normal; font-weight: 600; color: var(--vert); }}
    .tabs {{ display: flex; padding: 4px; background: rgba(232, 223, 209, 0.92); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-radius: 100px; }}
    .tabs a {{ padding: 10px 22px; border-radius: 100px; font-size: 0.875rem; letter-spacing: 0.01em; transition: background 0.3s, color 0.3s; }}
    .tabs a:hover, .tabs a.on {{ background: var(--noir); color: var(--blanc); }}
    .dd {{ position: relative; display: flex; }}
    .chev {{ display: inline-block; width: 6px; height: 6px; margin-left: 8px; border-right: 1px solid currentColor; border-bottom: 1px solid currentColor; transform: translateY(-2px) rotate(45deg); transition: transform 0.4s var(--ease); }}
    .dd.open .chev {{ transform: translateY(1px) rotate(-135deg); }}
    .dd-panel {{ position: absolute; top: calc(100% + 10px); left: 50%; translate: -50% 0; min-width: 270px; padding: 6px; background: var(--fond-1); box-shadow: 0 10px 30px -12px rgba(43, 33, 28, 0.25); border-radius: 22px; display: grid; gap: 2px; opacity: 0; transform: translateY(-8px); pointer-events: none; transition: opacity 0.35s var(--ease), transform 0.45s var(--ease); }}
    .dd-panel::before {{ content: ''; position: absolute; left: 0; right: 0; top: -12px; height: 12px; }}
    .dd.open .dd-panel {{ opacity: 1; transform: none; pointer-events: auto; }}
    .tabs .dd-panel a {{ display: flex; justify-content: space-between; align-items: center; padding: 12px 18px; border-radius: 100px; font-size: 0.875rem; letter-spacing: 0.01em; background: none; color: var(--noir); }}
    .tabs .dd-panel a small {{ font-size: 0.62rem; color: var(--vert-dark); }}
    .tabs .dd-panel a:hover, .tabs .dd-panel a.cur {{ background: var(--noir); color: var(--blanc); }}
    .tabs .dd-panel a:hover small, .tabs .dd-panel a.cur small {{ color: var(--beige); }}
    .cta-nav {{ justify-self: end; padding: 13px 24px; border-radius: 100px; background: var(--vert); color: var(--blanc); font-size: 0.875rem; letter-spacing: 0.01em; transition: background 0.3s; }}
    .cta-nav:hover {{ background: var(--vert-dark); }}

    .crumb {{ font-size: 0.8125rem; letter-spacing: 0.01em; color: var(--texte-2); display: flex; gap: 10px; flex-wrap: wrap; }}
    .crumb a:hover {{ color: var(--noir); }}
    .crumb span {{ opacity: 0.5; }}
    h1 {{ font-family: var(--display); font-weight: 600; line-height: 1; letter-spacing: -0.028em; word-spacing: -0.06em; }}
    .catch {{ font-family: var(--serif); font-weight: 500; font-size: clamp(1.3rem, 1.8vw, 1.6rem); line-height: 1.4; letter-spacing: -0.012em; }}
    .intro {{ font-size: 1rem; line-height: 1.9; color: var(--texte-2); max-width: 34em; }}
    .tag {{ font-size: 0.8125rem; color: var(--vert-dark); }}
    .btn {{ display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 100px; background: var(--vert); color: var(--blanc); font-size: 0.875rem; letter-spacing: 0.01em; transition: background 0.3s; }}
    .btn:hover {{ background: var(--vert-dark); }}
    .btn svg {{ transition: transform 0.4s var(--ease); }}
    .btn:hover svg {{ transform: translateX(4px); }}
    .list {{ list-style: none; }}
    .list li {{ position: relative; padding: 11px 0 11px 22px; font-size: 0.95rem; line-height: 1.55; color: var(--texte-2); }}
    .list li::before {{ content: ''; position: absolute; left: 0; top: 22px; width: 10px; height: 1px; background: var(--vert); }}

    .reveal {{ opacity: 0; transform: translateY(24px); transition: opacity 1s var(--ease), transform 1s var(--ease); transition-delay: var(--d, 0ms); }}
    .reveal.in {{ opacity: 1; transform: none; }}
    .rise {{ display: block; overflow: hidden; padding-bottom: 0.1em; }}
    .rise > span {{ display: inline-block; animation: up 1.3s var(--ease) both; animation-delay: var(--d, 100ms); }}
    @keyframes up {{ from {{ transform: translateY(105%); }} to {{ transform: none; }} }}
    video, .vposter {{ display: block; width: 100%; height: 100%; object-fit: cover; }}

    /* Bloc d'appel au rendez-vous et autres domaines (communs) */
    .callout {{ background: var(--noir); color: var(--blanc); padding: 110px 5vw; text-align: center; }}
    .callout p.big {{ font-family: var(--display); font-weight: 600; letter-spacing: -0.028em; word-spacing: -0.06em; font-size: clamp(2rem, 4vw, 3.2rem); line-height: 1.1; margin-bottom: 28px; }}
    .callout p.big em {{ font-style: italic; color: var(--beige); }}
    .callout-link {{ display: inline-flex; align-items: center; gap: 12px; padding-bottom: 4px; border-bottom: 1px solid rgba(230, 220, 203, 0.5); color: var(--beige); font-size: 0.95rem; transition: border-color 0.3s, color 0.3s; }}
    .callout-link:hover {{ color: var(--blanc); border-color: var(--blanc); }}
    .callout-link:focus-visible {{ outline: 2px solid var(--beige); outline-offset: 4px; }}
    .others {{ padding: 90px 5vw 100px; max-width: 1200px; margin: 0 auto; }}
    .others h2 {{ font-size: 0.875rem; color: var(--texte-2); font-weight: 500; margin-bottom: 26px; }}
    .others-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 0 4vw; }}
    .others-grid.deux {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    .others a {{ display: flex; justify-content: space-between; align-items: baseline; gap: 20px; padding: 26px 0; border-top: 1px solid rgba(43, 33, 28, 0.14); font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; font-size: clamp(1.6rem, 2.6vw, 2.2rem); transition: color 0.3s, padding 0.5s var(--ease); }}
    .others a:hover {{ color: var(--vert-dark); padding-left: 10px; }}
    .others a small {{ font-family: var(--sans); font-size: 1rem; color: var(--vert); }}
    .footer {{ background: var(--noir); color: rgba(248, 243, 236, 0.7); border-top: 1px solid rgba(248, 243, 236, 0.1); padding: 34px 5vw; display: flex; justify-content: space-between; gap: 20px; flex-wrap: wrap; font-size: 0.75rem; }}
    .footer .logo {{ color: var(--blanc); font-size: 1.3rem; }}
{css}
    @media (max-width: 900px) {{
        .tabs {{ display: none; }}
        .cta-nav {{ grid-column: 3; }}
        .others-grid, .others-grid.deux {{ grid-template-columns: 1fr; }}
{css_m}
    }}
    @media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }} }}
</style>
</head>
<body>
<nav class="nav" id="nav">
    <a href="{idx}" class="logo">S<em>M</em></a>
    <div class="tabs">
        <a href="{idx}#presentation">Présentation</a>
        <div class="dd"><a href="{idx}#domaines" class="{on_dom}" aria-haspopup="true" aria-expanded="false">Domaines<i class="chev"></i></a>
            <div class="dd-panel" role="menu">{ddlinks}</div></div>
        <a href="../version-portrait/honoraires.html" class="{on_hon}">Honoraires</a>
        <a href="{idx}#publications">Publications</a>
        <a href="{idx}#contact">Contact</a>
    </div>
    <a href="{idx}#contact" class="cta-nav">Rendez-vous</a>
</nav>
'''
ARROW='<svg width="16" height="10" viewBox="0 0 16 10" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M0 5h15M11 1l4 4-4 4"/></svg>'
def video(v):
    return f'''<video muted loop playsinline autoplay preload="auto" poster="{V}{v}.jpg" aria-hidden="true">
            <source src="{V}{v}.mp4" type="video/mp4">
            <source src="{V}{v}.webm" type="video/webm">
        </video>'''
def crumb(p):
    if p.get('crumb_simple'): return f'<p class="crumb"><a href="{IDX}">Accueil</a><span>/</span>{p["title"]}</p>'
    return f'<p class="crumb"><a href="{IDX}">Accueil</a><span>/</span><a href="{IDX}#domaines">Domaines</a><span>/</span>{p["title"]}</p>'
def items_html(p):
    if 'groups' in p:
        note=lambda g: f'<p class="note">{p["pi_note"]}</p><a class="pi-link" href="propriete-intellectuelle.html">La page Propriété intellectuelle {ARROW}</a>' if g=='Propriété intellectuelle' and p.get('pi_note') else ''
        return '<div class="groups">'+''.join(f'<div class="group reveal" style="--d:{i*120}ms"><h3>{g}</h3><ul class="list">'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'+note(g)+'</div>' for i,(g,xs) in enumerate(p['groups']))+'</div>'
    return '<ul class="list cols reveal">'+''.join(f'<li>{x}</li>' for x in p['items'])+'</ul>'
def tail(key, fin=True):
    others=''.join(f'<a href="../domaines/{k}.html">{PAGES[k]["title"]}<small aria-hidden="true">→</small></a>' for k in ORDER if k!=key)
    debut = f'''
<section class="others">
    <h2>{'Autres domaines' if key in ORDER else 'Domaines'} d'intervention</h2>
    <div class="others-grid{' deux' if key not in ORDER else ''}">{others}</div>
</section>
<section class="callout">
    <p class="big reveal">Votre situation appelle <em>une stratégie sur mesure</em>.</p>
    <a href="{IDX}#contact" class="callout-link reveal" style="--d:120ms">Prendre rendez-vous {ARROW}</a>
</section>
''' if fin else ''
    return debut + f'''
<footer class="footer"><a href="{IDX}" class="logo">S<em>M</em></a><span>Sarah Mostfa, avocate au Barreau de Lyon, 14 rue de la Charité, 69002 Lyon</span></footer>

<script>
(function () {{
    var nav = document.getElementById('nav');
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function onScroll() {{ nav.classList.toggle('scrolled', window.scrollY > 40); }}
    window.addEventListener('scroll', onScroll, {{ passive: true }}); onScroll();
    document.querySelectorAll('.dd').forEach(function (dd) {{
        var a = dd.querySelector('a'), t;
        function set(on) {{ dd.classList.toggle('open', on); a.setAttribute('aria-expanded', on); }}
        dd.addEventListener('mouseenter', function () {{ clearTimeout(t); set(true); }});
        dd.addEventListener('mouseleave', function () {{ t = setTimeout(function () {{ set(false); }}, 220); }});
        dd.addEventListener('focusin', function () {{ set(true); }});
        dd.addEventListener('focusout', function (e) {{ if (!dd.contains(e.relatedTarget)) set(false); }});
        dd.addEventListener('keydown', function (e) {{ if (e.key === 'Escape') {{ set(false); a.focus(); }} }});
    }});
    var io = new IntersectionObserver(function (en) {{ en.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}); }}, {{ threshold: 0.15 }});
    document.querySelectorAll('.reveal').forEach(function (el) {{ io.observe(el); }});
    (function () {{
        var t = document.querySelectorAll('.mosaique .tuile');
        t.forEach(function (x) {{
            function ouvrir() {{ t.forEach(function (y) {{ y.classList.toggle('ouvert', y === x); }}); }}
            x.addEventListener('mouseenter', ouvrir); x.addEventListener('focus', ouvrir); x.addEventListener('click', ouvrir);
        }});
    }})();
    document.querySelectorAll('video').forEach(function (v) {{
        if (reduce) {{ v.removeAttribute('autoplay'); v.pause(); return; }}
        var pr = v.play(); if (pr && pr.catch) pr.catch(function () {{
            var go = function () {{ v.play(); window.removeEventListener('pointerdown', go); window.removeEventListener('scroll', go); }};
            window.addEventListener('pointerdown', go); window.addEventListener('scroll', go, {{ passive: true }});
        }});
    }});

}})();
</script>
</body>
</html>
'''

# ═════ Design 1 — Partage (vidéo verticale à droite) ═════
CSS1='''    .h1wrap { display: grid; grid-template-columns: 1fr 1fr; height: 100vh; height: 100svh; min-height: 620px; background: var(--fond-1); }
    .h1-media video, .h1-media .vposter { position: absolute; inset: 0; }
    .h1-text { display: flex; flex-direction: column; justify-content: center; gap: 28px; padding: 140px 6vw 80px 7vw; }
    .h1-text h1 { font-size: clamp(3.4rem, 6.4vw, 6.2rem); }
    .h1-text .num { font-family: var(--serif); font-size: 1.4rem; color: var(--vert); }
    .h1-media { position: relative; overflow: hidden; }
    .h1-media::after { content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(232, 223, 209, 0.25), transparent 30%); pointer-events: none; }
    .body1 { padding: 120px 7vw 110px; max-width: 1300px; margin: 0 auto; }
    .chapo { max-width: 40em; margin-bottom: 64px; font-family: var(--serif); font-weight: 500; font-size: clamp(1.35rem, 2vw, 1.75rem); line-height: 1.38; letter-spacing: -0.012em; }
    .cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
    .card { padding: 34px 36px 36px; border-radius: 18px; background: var(--fond-1); }
    .card h3 { font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; font-size: clamp(1.45rem, 2vw, 1.75rem); line-height: 1.12; margin-bottom: 14px; }
    .card p { font-size: 0.95rem; line-height: 1.7; color: var(--texte-2); }
    .cards .card:last-child:nth-child(odd) { grid-column: 1 / -1; }
    /* Articles */
    .a-head { padding: 160px 7vw 70px; background: var(--fond-1); }
    .a-head-in { max-width: 1100px; margin: 0 auto; }
    .a-meta { display: flex; flex-wrap: wrap; gap: 10px; margin: 22px 0 22px; }
    .a-tag { padding: 6px 14px; border-radius: 100px; background: rgba(43, 33, 28, 0.08); font-size: 0.8125rem; font-weight: 500; }
    .a-tag.type { background: var(--vert); color: var(--blanc); }
    .a-head h1 { font-size: clamp(2.4rem, 4.6vw, 4rem); max-width: 18em; }
    .a-chapo { margin-top: 24px; max-width: 40em; font-family: var(--serif); font-weight: 500; font-size: clamp(1.3rem, 1.9vw, 1.6rem); line-height: 1.4; letter-spacing: -0.012em; }
    .a-wrap { max-width: 1100px; margin: 0 auto; padding: 80px 7vw 100px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 3fr); gap: 5vw; align-items: start; }
    .a-toc { position: sticky; top: 110px; }
    .a-toc p { font-size: 0.8125rem; font-weight: 600; margin-bottom: 12px; }
    .a-toc ol { list-style: none; border-left: 1px solid rgba(43, 33, 28, 0.18); }
    .a-toc a { display: block; padding: 7px 0 7px 16px; font-size: 0.9rem; line-height: 1.35; color: var(--texte-2); transition: color 0.3s; }
    .a-toc a:hover { color: var(--noir); }
    .a-body { max-width: 68ch; }
    .a-part + .a-part { margin-top: 56px; }
    .a-body h2 { font-family: var(--display); font-weight: 600; letter-spacing: -0.025em; word-spacing: -0.05em; font-size: clamp(1.8rem, 2.8vw, 2.3rem); line-height: 1.12; margin-bottom: 18px; scroll-margin-top: 100px; }
    .a-body h3 { font-family: var(--display); font-weight: 600; letter-spacing: -0.015em; font-size: 1.4rem; line-height: 1.2; margin: 30px 0 10px; }
    .a-body p, .a-body li { font-size: 1.02rem; line-height: 1.8; color: #3d322b; }
    .a-body p + p { margin-top: 12px; }
    .a-body ul { margin: 6px 0 0; padding-left: 0; list-style: none; }
    .a-body li { position: relative; padding: 6px 0 6px 22px; }
    .a-body li::before { content: ''; position: absolute; left: 0; top: 19px; width: 10px; height: 1px; background: var(--brun); }
    .a-body strong { font-weight: 600; color: var(--noir); }
    .a-nb { margin-top: 14px; padding-left: 16px; border-left: 2px solid var(--vert); font-style: italic; }
    .a-encadre { padding: 34px 36px 30px; border-radius: 20px; background: var(--fond-1); }
    .a-encadre h2 { margin-bottom: 10px; }
    .a-cta { margin-top: 56px; padding: 34px 36px; border-radius: 20px; background: var(--noir); color: var(--blanc); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px; }
    .a-cta p { font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; font-size: 1.45rem; line-height: 1.2; color: var(--blanc) !important; max-width: 22em; }
    .a-cta-btn { padding: 14px 24px; border-radius: 100px; background: var(--fond-1); color: var(--noir); font-size: 0.9rem; font-weight: 500; white-space: nowrap; transition: background 0.3s; }
    .a-cta-btn:hover { background: var(--blanc); }
    .a-avert { margin-top: 28px; font-size: 0.875rem !important; font-style: italic; color: var(--texte-2) !important; }
    .a-refs { margin-top: 36px; border-top: 1px solid rgba(43, 33, 28, 0.18); padding-top: 18px; }
    .a-refs summary { cursor: pointer; font-weight: 600; font-size: 0.95rem; }
    .a-refs li { font-size: 0.875rem !important; line-height: 1.6 !important; }
    .a-refs a { color: var(--vert-dark); text-decoration: underline; text-underline-offset: 3px; }
    .pub-liste { max-width: 1100px; margin: 0 auto; padding: 70px 7vw 100px; display: grid; gap: 18px; }
    .pub-item { display: block; padding: 32px 36px; border-radius: 20px; background: var(--fond-1); transition: background 0.3s; }
    .pub-item:hover { background: #e2d7c6; }
    .pub-item h2 { font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; font-size: clamp(1.6rem, 2.4vw, 2.1rem); line-height: 1.15; margin: 14px 0 10px; }
    .pub-item p { color: var(--texte-2); line-height: 1.7; max-width: 60ch; }
    /* Titres qui suivent la lecture */
    .nb { white-space: nowrap; }
    .m-suivi { background: var(--fond-theme, transparent); box-shadow: 0 0 0 100vmax var(--fond-theme, transparent); clip-path: inset(0 -100vmax); transition: background-color 1.1s, box-shadow 1.1s; }
    .suivi { display: grid; grid-template-columns: minmax(0, 6fr) 1px minmax(0, 7fr); gap: 3.2vw; }
    .s-titres, .s-filet { position: sticky; top: 19vh; height: 62vh; align-self: start; }
    .s-titres ul { list-style: none; position: relative; transition: transform 0.9s cubic-bezier(0.22, 1, 0.36, 1); }
    .s-titres a { display: block; width: fit-content; padding: min(9px, 0.95vh) 0; font-family: var(--display); font-weight: 600; letter-spacing: -0.028em; word-spacing: -0.04em; line-height: 1.04; font-size: min(clamp(1.7rem, 2.5vw, 2.3rem), 3.9vh); text-wrap: balance; color: #7a6f64; transform: scale(0.82); transform-origin: left center; transition: color 0.5s, transform 0.9s cubic-bezier(0.22, 1, 0.36, 1); }
    .s-titres a.suite { font-size: min(clamp(1.5rem, 2.2vw, 2rem), 3.5vh); }
    .s-titres a.pres, .s-titres a:hover { color: #5d5047; }
    .s-titres a.on { color: var(--noir); transform: none; }
    .s-filet { background: rgba(43, 33, 28, 0.15); }
    .s-filet i { position: absolute; left: -0.5px; top: 0; width: 2px; height: 100%; background: var(--brun); transform-origin: top; transform: scaleY(0); }
    .s-textes article { min-height: 62vh; display: flex; flex-direction: column; justify-content: center; }
    .s-textes h2 { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
    .s-textes p { max-width: 31rem; margin: 0 auto; color: var(--texte-2); }
    .s-textes .acc { display: block; font-size: 1.1875rem; line-height: 1.6; color: var(--noir); }
    .s-textes .reste { display: block; margin-top: 16px; font-size: 1rem; line-height: 1.7; }
    .s-textes strong { font-weight: 600; color: var(--noir); }
    @media (min-width: 901px) {
        .anime .s-textes .acc, .anime .s-textes .reste { opacity: 0; transform: translateY(26px); transition: opacity 0.35s, transform 0.35s; }
        .anime .s-textes .on .acc, .anime .s-textes .on .reste { opacity: 1; transform: none; transition: opacity 0.9s, transform 1.1s cubic-bezier(0.22, 1, 0.36, 1); transition-delay: 0.12s; }
        .anime .s-textes .on .reste { transition-delay: 0.32s; }
    }
    /* Lignes éditoriales : titre à gauche, texte à droite, filets fins */
    .lignes { border-top: 1px solid rgba(43, 33, 28, 0.18); }
    .ligne { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 5vw; padding: 36px 0; border-bottom: 1px solid rgba(43, 33, 28, 0.18); }
    .ligne h3 { font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; line-height: 1.12; font-size: clamp(1.6rem, 2.4vw, 2.1rem); }
    .ligne p { font-size: 1rem; line-height: 1.75; color: var(--texte-2); }
    .ligne strong { font-weight: 600; color: var(--noir); }
    .etc { margin-top: 28px; font-family: var(--serif); font-style: italic; font-weight: 500; font-size: 1.25rem; color: var(--texte-2); }
    /* Mosaïque : rangées de deux encadrés en verre dépoli sur l'image de la page ; l'un s'ouvre en poussant l'autre */
    .mosaique { display: grid; grid-template-columns: minmax(0, 1fr); gap: 18px; }
    .m-rang { display: flex; gap: 18px; min-width: 0; min-height: 300px; }
    .tuile { flex: 1 1 0; min-width: 0; overflow: hidden; padding: 30px 32px; border-radius: 20px; background: rgba(232, 223, 209, 0.7); border: 1px solid rgba(255, 255, 255, 0.55); color: var(--noir); cursor: pointer; outline: none; transition: flex-grow 0.7s var(--ease), background-color 0.4s; }
    .tuile.ouvert { flex-grow: 2.3; cursor: default; }
    .tuile.brun { background: rgba(110, 84, 70, 0.72); border-color: rgba(255, 255, 255, 0.22); color: var(--blanc); }
    .tuile.vert { background: rgba(185, 188, 163, 0.62); }
    .t-tete { display: flex; justify-content: space-between; align-items: flex-start; gap: 18px; }
    .tuile h3 { font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; line-height: 1.12; font-size: 1.6rem; }
    .t-plus { position: relative; flex-shrink: 0; width: 32px; height: 32px; border-radius: 50%; border: 1px solid currentColor; opacity: 0.5; transition: transform 0.5s var(--ease), opacity 0.3s; }
    .t-plus::before, .t-plus::after { content: ''; position: absolute; left: 50%; top: 50%; width: 11px; height: 1px; background: currentColor; translate: -50% -50%; }
    .t-plus::after { rotate: 90deg; }
    .tuile.ouvert .t-plus { transform: rotate(45deg); opacity: 0.25; }
    .t-corps p { width: min(560px, 52vw); padding-top: 16px; font-size: 0.95rem; line-height: 1.7; opacity: 0.88; transition: opacity 0.45s var(--ease) 0.15s; }
    .tuile:not(.ouvert) .t-corps p { opacity: 0; transition-delay: 0s; }
    .t-corps strong { font-weight: 600; }
    .tuile:focus-visible { outline: 2px solid var(--vert); outline-offset: 3px; }
    @media (prefers-reduced-motion: reduce) { .tuile, .t-corps p, .t-plus { transition: none; } }
    .pi-link { display: inline-flex; align-items: center; gap: 10px; margin-top: 18px; color: var(--vert-dark); font-size: 0.9rem; font-weight: 500; border-bottom: 1px solid rgba(95, 102, 80, 0.4); padding-bottom: 3px; }
    .pi-link:hover { color: var(--noir); border-color: var(--noir); }
    .h1wrap.solo { grid-template-columns: 1fr; height: auto; min-height: 0; }
    .h1wrap.solo .h1-text { padding: 170px 7vw 90px; max-width: 1300px; margin: 0 auto; width: 100%; }
    .part + .part { margin-top: 72px; }
    .part-title { font-family: var(--display); font-weight: 600; letter-spacing: -0.028em; word-spacing: -0.06em; font-size: clamp(1.9rem, 3vw, 2.5rem); line-height: 1.1; margin-bottom: 28px; }
    .note-box { margin-top: 40px; padding: 22px 26px; border-radius: 18px; border: 1px solid rgba(95, 102, 80, 0.35); font-size: 0.95rem; line-height: 1.65; }
    .methode { max-width: 1300px; margin: 0 auto; padding: 20px 7vw 110px; }
    .methode h2 { font-family: var(--display); font-weight: 600; letter-spacing: -0.028em; word-spacing: -0.06em; font-size: clamp(1.9rem, 3vw, 2.5rem); line-height: 1.1; margin-bottom: 44px; }
    .m-steps { list-style: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px; }
    .m-steps li { position: relative; padding-top: 26px; border-top: 1px solid rgba(74, 51, 41, 0.35); }
    .m-num { position: absolute; top: -15px; left: 0; display: grid; place-items: center; width: 30px; height: 30px; border-radius: 50%; background: var(--brun); color: var(--blanc); font-size: 0.85rem; font-weight: 600; }
    .m-steps li:not(:last-child)::after { content: ''; position: absolute; top: -5px; right: -18px; width: 9px; height: 9px; border-top: 1px solid var(--brun); border-right: 1px solid var(--brun); transform: rotate(45deg); }
    .m-steps h3 { font-family: var(--display); font-weight: 600; letter-spacing: -0.015em; font-size: 1.35rem; line-height: 1.15; margin: 6px 0 10px; }
    .m-steps p { font-size: 0.92rem; line-height: 1.65; color: var(--texte-2); }
    .body1 .lead { display: grid; grid-template-columns: 1fr 1.4fr; gap: 6vw; margin-bottom: 80px; align-items: start; }
    .body1 .lead h2 { font-family: var(--display); font-weight: 600; letter-spacing: -0.028em; word-spacing: -0.06em; font-size: clamp(2rem, 3.4vw, 2.8rem); line-height: 1.1; }
    .groups { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4vw; }
    .body1 .list.cols { columns: 2; column-gap: 5vw; border-top: 1px solid rgba(95, 102, 80, 0.3); padding-top: 14px; }
    .body1 .list.cols li { break-inside: avoid; }
    .group h3 { font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; font-size: 1.7rem; padding-bottom: 16px; margin-bottom: 6px; border-bottom: 1px solid rgba(95, 102, 80, 0.3); }
    .group .note { margin-top: 18px; padding: 16px 18px; border-radius: 14px; background: var(--fond-1); font-size: 0.9rem; line-height: 1.6; color: var(--noir); }
'''
CSS1M='''        .h1wrap { grid-template-columns: 1fr; height: auto; }
        .h1-media { height: 60vh; order: -1; }
        .h1-text { padding: 50px 20px; }
        .body1 { padding: 80px 20px; }
        .body1 .lead, .groups, .cards { grid-template-columns: 1fr; }
        .suivi { display: block; border-top: 1px solid rgba(43, 33, 28, 0.18); }
        .s-titres, .s-filet { display: none; }
        .m-suivi { background: none; box-shadow: none; }
        .s-textes article { min-height: 0; padding: 26px 0; border-bottom: 1px solid rgba(43, 33, 28, 0.18); }
        .s-textes h2 { position: static; width: auto; height: auto; clip-path: none; margin-bottom: 10px; font-family: var(--display); font-weight: 600; letter-spacing: -0.02em; line-height: 1.12; font-size: 1.7rem; }
        .s-textes .suite h2 { font-size: 1.5rem; }
        .s-textes p { max-width: none; }
        .s-textes .acc { font-size: 1.0625rem; }
        .s-textes .reste { margin-top: 10px; }
        .ligne { grid-template-columns: 1fr; gap: 10px; padding: 26px 0; }
        .a-head { padding: 130px 20px 50px; }
        .a-wrap { grid-template-columns: 1fr; padding: 50px 20px 80px; }
        .a-toc { position: static; }
        .a-encadre, .a-cta { padding: 26px 22px; }
        .pub-liste { padding: 50px 20px 80px; }
        .mosaique { gap: 14px; }
        .m-rang { flex-direction: column; min-height: 0; gap: 14px; }
        .tuile { flex: none; padding: 24px 22px 26px; cursor: default; }
        .tuile .t-corps p, .tuile:not(.ouvert) .t-corps p { width: auto; opacity: 0.88; }
        .t-plus { display: none; }
        .card { padding: 26px 24px 28px; }
        .methode { padding: 10px 20px 80px; }
        .m-steps { grid-template-columns: 1fr; gap: 40px; }
        .m-steps li:not(:last-child)::after { display: none; }
        .body1 .list.cols { columns: 1; }
'''
METHODE=[("Analyse du dossier","Contrats, échanges, pièces : nous faisons le point sur vos forces, vos faiblesses et vos options."),
         ("Recherche d'une solution amiable","Lorsque c'est opportun : courrier d'avocat, mise en demeure, négociation, en vue d'un accord."),
         ("Procédure judiciaire","Mesures conservatoires (saisie conservatoire, saisie-contrefaçon…), action au fond ou en référé devant le tribunal compétent."),
         ("Exécution des décisions","Faire exécuter la décision obtenue, avec un commissaire de justice si nécessaire.")]
def methode_html():
    etapes=''.join(f'<li class="reveal" style="--d:{i*110}ms"><span class="m-num" aria-hidden="true">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(METHODE))
    return f'''<section class="methode">
    <h2 class="reveal">Comment se déroule un dossier contentieux</h2>
    <ol class="m-steps">{etapes}</ol>
</section>'''
def cartes_html(cards):
    return '<div class="cards">'+''.join(f'<article class="card reveal" style="--d:{(i%2)*100}ms"><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(cards))+'</div>'
# Titres qui suivent la lecture : le thème lu reste au centre, les autres restent visibles en plus clair
SUIVI_JS="""<script>
(function () {
    var bloc = document.querySelector('.suivi'), liste = bloc.querySelector('ul');
    var liens = [].slice.call(liste.querySelectorAll('a')), textes = [].slice.call(bloc.querySelectorAll('article'));
    var reduit = matchMedia('(prefers-reduced-motion: reduce)'), actif = -1, attente = false;
    var main = bloc.parentNode, zone = bloc.querySelector('.s-textes'), jauge = bloc.querySelector('.s-filet i'), fonds = (bloc.dataset.fonds || '').split(',');
    bloc.classList.add('anime');
    function centrer() {
        var li = liens[actif].parentNode;
        var y = liste.parentNode.clientHeight / 2 - li.offsetTop - li.offsetHeight / 2;
        liste.style.transform = 'translateY(' + Math.max(y, 72 - innerHeight * 0.19) + 'px)';
    }
    function suivre() {
        attente = false;
        var c = innerHeight / 2, choix = 0, min = Infinity;
        textes.forEach(function (t, i) { var b = t.getBoundingClientRect(), e = Math.abs((b.top + b.bottom) / 2 - c); if (e < min) { min = e; choix = i; } });
        var z = zone.getBoundingClientRect();
        jauge.style.transform = 'scaleY(' + Math.max(0, Math.min(1, (c - z.top) / z.height)) + ')';
        if (choix === actif) return;
        actif = choix;
        if (fonds[choix]) main.style.setProperty('--fond-theme', fonds[choix]);
        textes.forEach(function (t, i) { t.classList.toggle('on', i === choix); });
        liens.forEach(function (l, i) { l.classList.toggle('on', i === choix); l.classList.toggle('pres', Math.abs(i - choix) === 1); if (i === choix) l.setAttribute('aria-current', 'true'); else l.removeAttribute('aria-current'); });
        centrer();
    }
    liens.forEach(function (l, i) {
        l.addEventListener('click', function (e) { e.preventDefault(); textes[i].scrollIntoView({ block: 'center', behavior: reduit.matches ? 'auto' : 'smooth' }); });
    });
    addEventListener('scroll', function () { if (!attente) { attente = true; requestAnimationFrame(suivre); } }, { passive: true });
    addEventListener('resize', function () { suivre(); centrer(); });
    if (document.fonts) document.fonts.ready.then(centrer);
    suivre();
})();
</script>"""
def deux_temps(d):
    # première phrase (l'essentiel), puis le détail
    m=re.search(r'[.?] (?=[A-ZÀ-Ý])',d)
    return f'<span class="acc">{d[:m.start()+1]}</span> <span class="reste">{d[m.end():]}</span>' if m else f'<span class="acc">{d}</span>'
def corps1(p):
    if 'parts' in p:
        parts=''.join(f'<section class="part"><h2 class="part-title reveal">{t}</h2>{cartes_html(c)}</section>' for t,c in p['parts'])
        note=f'<p class="note-box reveal">{p["note"]}</p>' if p.get('note') else ''
        return f'''<main class="body1">
    {parts}
    {note}
</main>'''
    if p.get('suivi'):
        themes=[(t,d,'') for t,d,c in p['cards']]+([(*p['etc'],'suite')] if p.get('etc') else [])
        cl=lambda i,x: f' class="{" ".join(filter(None,["on" if i==0 else "",x]))}"' if i==0 or x else ''
        titres=''.join(f'<li><a href="#theme-{i+1}"{cl(i,c)}>{t}</a></li>' for i,(t,d,c) in enumerate(themes))
        textes=''.join(f'<article id="theme-{i+1}"{cl(i,c)}><h2>{t}</h2><p>{deux_temps(d)}</p></article>' for i,(t,d,c) in enumerate(themes))
        fonds=f' data-fonds="{",".join(p["fonds"])}"' if p.get('fonds') else ''
        return f'''<main class="body1 m-suivi">
    <div class="suivi"{fonds}>
        <nav class="s-titres" aria-label="Thèmes"><ul>{titres}</ul></nav>
        <div class="s-filet" aria-hidden="true"><i></i></div>
        <div class="s-textes">{textes}</div>
    </div>
</main>
{SUIVI_JS}
{methode_html()}'''
    if p.get('lignes'):
        lignes=''.join(f'<article class="ligne reveal"><h3>{t}</h3><p>{d}</p></article>' for t,d,c in p['cards'])
        etc=f'<p class="etc reveal">{p["etc"]}</p>' if p.get('etc') else ''
        return f'''<main class="body1">
    <div class="lignes">{lignes}</div>
    {etc}
</main>
{methode_html()}'''
    if p.get('mosaique'):
        tuile=lambda t,d,c,o: f'''<article class="tuile {c}{' ouvert' if o else ''}" tabindex="0"><div class="t-tete"><h3>{t}</h3><span class="t-plus" aria-hidden="true"></span></div><div class="t-corps"><p>{d}</p></div></article>'''
        cs=p['cards']
        tuiles=''.join('<div class="m-rang">'+tuile(*cs[i],i==0)+(tuile(*cs[i+1],False) if i+1<len(cs) else '')+'</div>' for i in range(0,len(cs),2))
        return f'''<main class="body1">
    <div class="mosaique">{tuiles}</div>
</main>
{methode_html()}'''
    if 'cards' in p:
        cartes=''.join(f'<article class="card reveal" style="--d:{(i%2)*100}ms"><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(p['cards']))
        return f'''<main class="body1">
    <div class="cards">{cartes}</div>
</main>
{methode_html()}'''
    return f'''<main class="body1">
    <div class="lead">
        <h2 class="reveal">{p["h2"]}</h2>
        <p class="intro reveal" style="--d:120ms">{p["intro"]}</p>
    </div>
    {items_html(p)}
</main>'''
def page1(key):
    p=PAGES[key]
    return f'''<header class="h1wrap{'' if p.get('video') else ' solo'}">
    <div class="h1-text">
        {crumb(p)}
        <h1><span class="rise"><span>{p["title"]}</span></span></h1>
        <p class="catch reveal" style="--d:300ms">{p["catch"]}</p>
    </div>
    {f'<div class="h1-media">{video(p["video"])}</div>' if p.get("video") else ''}
</header>
{corps1(p)}'''

# ═════ Design 2 — Bandeau (vidéo pleine largeur) ═════
CSS2='''    .h2wrap { position: relative; height: 82vh; min-height: 560px; overflow: hidden; }
    .h2wrap .media { position: absolute; inset: 0; }
    .h2wrap .veil { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(240, 235, 226, 0.15) 0%, rgba(240, 235, 226, 0.45) 55%, rgba(240, 235, 226, 0.92) 100%); }
    .h2-text { position: absolute; left: 6vw; right: 6vw; bottom: 8vh; display: flex; flex-direction: column; gap: 22px; }
    .h2-text h1 { font-size: clamp(3.6rem, 8vw, 7.6rem); }
    .h2-text .catch { max-width: 30em; text-shadow: 0 0 24px rgba(240, 235, 226, 0.9); }
    .body2 { display: grid; grid-template-columns: 1fr 1.25fr; gap: 7vw; padding: 110px 6vw 120px; max-width: 1300px; margin: 0 auto; align-items: start; }
    .side2 { position: sticky; top: 120px; display: flex; flex-direction: column; gap: 30px; }
    .rows2 { list-style: none; border-top: 1px solid rgba(26, 26, 26, 0.14); }
    .rows2 li { display: flex; justify-content: space-between; align-items: baseline; gap: 20px; padding: 26px 0; border-bottom: 1px solid rgba(26, 26, 26, 0.14); font-family: var(--display); font-size: clamp(1.45rem, 2.2vw, 1.9rem); line-height: 1.2; transition: color 0.3s, padding 0.5s var(--ease); }
    .rows2 li:hover { color: var(--vert-dark); padding-left: 8px; }
    .rows2 li small { font-family: var(--sans); font-size: 0.66rem; letter-spacing: 0.15em; color: var(--vert); flex-shrink: 0; font-variant-numeric: tabular-nums; }
'''
CSS2M='''        .body2 { grid-template-columns: 1fr; padding: 70px 20px; }
        .side2 { position: relative; top: 0; }
        .h2-text { left: 20px; right: 20px; }
'''
def page2(key):
    p=PAGES[key]
    rows=''.join(f'<li class="reveal" style="--d:{i*70}ms">{x}<small>{i+1:02d}</small></li>' for i,x in enumerate(p['items']))
    return f'''<header class="h2wrap">
    <div class="media">{video(p["video"])}</div>
    <div class="veil"></div>
    <div class="h2-text">
        {crumb(p)}
        <h1><span class="rise"><span>{p["title"]}</span></span></h1>
        <p class="catch reveal" style="--d:300ms">{p["catch"]}</p>
    </div>
</header>
<main class="body2">
    <aside class="side2">
        <p class="tag reveal">Domaine {p["num"]}</p>
        <p class="intro reveal" style="--d:120ms">{p["intro"]}</p>
        <div class="reveal" style="--d:240ms"><a href="{IDX}#contact" class="btn"><span>Prendre rendez-vous</span>{ARROW}</a></div>
    </aside>
    <ul class="rows2">{rows}</ul>
</main>'''

# ═════ Design 3 — Fenêtre (vidéo encadrée en portrait) ═════
CSS3='''    .h3wrap { background: var(--nacre); padding: 150px 6vw 110px; }
    .h3-grid { max-width: 1300px; margin: 0 auto; display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 6vw; align-items: center; }
    .h3-text { display: flex; flex-direction: column; gap: 28px; }
    .h3-text h1 { font-size: clamp(3.4rem, 6.8vw, 6.4rem); }
    .window { position: relative; aspect-ratio: 4 / 5; max-width: 100%; }
    .window .frame { position: absolute; inset: 0; overflow: hidden; }
    .window::before { content: ''; position: absolute; inset: -14px 14px 14px -14px; border: 1px solid rgba(114, 120, 95, 0.45); pointer-events: none; }
    .window figcaption { position: absolute; left: 0; bottom: -34px; font-size: 0.6rem; letter-spacing: 0.22em; text-transform: uppercase; color: var(--vert-dark); }
    .body3 { padding: 120px 6vw 110px; max-width: 1300px; margin: 0 auto; }
    .body3 .tag { margin-bottom: 30px; display: block; }
    .grid3 { list-style: none; display: grid; grid-template-columns: repeat(3, 1fr); gap: 0 4vw; }
    .grid3 li { border-top: 1px solid rgba(26, 26, 26, 0.14); padding: 24px 0 34px; }
    .grid3 li small { display: block; font-size: 0.64rem; letter-spacing: 0.16em; color: var(--vert); margin-bottom: 12px; font-variant-numeric: tabular-nums; }
    .grid3 li span { font-family: var(--display); font-size: 1.5rem; line-height: 1.2; }
'''
CSS3M='''        .h3-grid { grid-template-columns: 1fr; }
        .h3wrap { padding: 120px 20px 80px; }
        .body3 { padding: 80px 20px; }
        .grid3 { grid-template-columns: 1fr; }
'''
def page3(key):
    p=PAGES[key]
    cells=''.join(f'<li class="reveal" style="--d:{(i%3)*100}ms"><small>{i+1:02d}</small><span>{x}</span></li>' for i,x in enumerate(p['items']))
    return f'''<header class="h3wrap">
    <div class="h3-grid">
        <div class="h3-text">
            {crumb(p)}
            <h1><span class="rise"><span>{p["title"]}</span></span></h1>
            <p class="catch reveal" style="--d:300ms">{p["catch"]}</p>
            <p class="intro reveal" style="--d:420ms">{p["intro"]}</p>
            <div class="reveal" style="--d:540ms"><a href="{IDX}#contact" class="btn"><span>Prendre rendez-vous</span>{ARROW}</a></div>
        </div>
        <figure class="window reveal" style="--d:200ms">
            <div class="frame">{video(p["video"])}</div>
            <figcaption>Domaine {p["num"]}</figcaption>
        </figure>
    </div>
</header>
<main class="body3">
    <span class="tag reveal">Thématiques</span>
    <ul class="grid3">{cells}</ul>
</main>'''

GEN={1:(CSS1,CSS1M,page1),2:(CSS2,CSS2M,page2),3:(CSS3,CSS3M,page3)}
def dd_links(courant):
    return ''.join(f'<a role="menuitem" href="../domaines/{k}.html"'+(' class="cur"' if k==courant else '')+f'>{PAGES[k]["title"]}</a>' for k in ORDER)
def ecrire(chemin, key, p, on_dom='on', on_hon=''):
    css,cssm,fn=GEN[p['design']]
    PAGES.setdefault(key, p)
    html=HEAD.format(title=p['title'],catch=p['catch'],css=css,css_m=cssm,idx=IDX,ddlinks=dd_links(key),on_dom=on_dom,on_hon=on_hon)+fn(key)+tail(key)
    open(chemin,'w',encoding='utf-8').write(html.replace('{extra_js}',''))
    print(os.path.relpath(chemin, OUT+'..'), len(html))
for key in ORDER:
    ecrire(OUT+key+'.html', key, PAGES[key])
ecrire(OUT+'../version-portrait/honoraires.html', '_honoraires', HONORAIRES, on_dom='', on_hon='on')
del PAGES['_honoraires']

# ═════ Publications ═════
ARTICLES=[
 dict(slug='creance-impayee-entre-commercants', titre="Créance impayée entre commerçants : comment agir ?",
      type='Guide du dirigeant', domaine='Contentieux commercial', maj='Décembre 2026',
      chapo="Vous avez livré, facturé, relancé, et votre client ne paie toujours pas. Entre commerçants, vous disposez de plusieurs moyens d’action.",
      sommaire=[('sans-juge','Agir sans juge'),('devant-le-juge','Agir devant le juge'),('points-attention','Points d’attention'),('si-on-vous-reclame','Si l’on vous réclame une facture'),('consulter','Quand consulter un avocat'),('textes','Textes de référence')]),
]
PUB=OUT+'../publications/'
def tags(a):
    return f'<p class="a-meta"><span class="a-tag type">{a["type"]}</span><span class="a-tag">{a["domaine"]}</span><span class="a-tag">Mise à jour : {a["maj"]}</span></p>'
def page_article(a):
    corps=open(PUB+'_sources/'+a['slug']+'.html',encoding='utf-8').read()
    toc=''.join(f'<li><a href="#{i}">{l}</a></li>' for i,l in a['sommaire'])
    css,cssm,_=GEN[1]
    html=HEAD.format(title=a['titre'],catch=a['chapo'],css=css,css_m=cssm,idx=IDX,ddlinks=dd_links(''),on_dom='',on_hon='')
    html+=f'''<header class="a-head"><div class="a-head-in">
    <p class="crumb"><a href="{IDX}">Accueil</a><span>/</span><a href="index.html">Publications</a><span>/</span>{a["type"]}</p>
    {tags(a)}
    <h1>{a["titre"]}</h1>
    <p class="a-chapo">{a["chapo"]}</p>
</div></header>
<div class="a-wrap">
    <nav class="a-toc" aria-label="Sommaire"><p>Sommaire</p><ol>{toc}</ol></nav>
    <article class="a-body">
{corps}
    </article>
</div>'''+tail('_article', fin=False)
    open(PUB+a['slug']+'.html','w',encoding='utf-8').write(html.replace('{extra_js}',''))
    print('publications/'+a['slug']+'.html', len(html))
def page_publications():
    css,cssm,_=GEN[1]
    items=''.join(f'''<a class="pub-item" href="{a['slug']}.html">{tags(a)}<h2>{a['titre']}</h2><p>{a['chapo']}</p></a>''' for a in ARTICLES)
    html=HEAD.format(title='Publications',catch="Analyses de jurisprudence et fiches pratiques de Maître Sarah Mostfa, avocate au Barreau de Lyon.",css=css,css_m=cssm,idx=IDX,ddlinks=dd_links(''),on_dom='',on_hon='')
    html+=f'''<header class="a-head"><div class="a-head-in">
    <p class="crumb"><a href="{IDX}">Accueil</a><span>/</span>Publications</p>
    <h1 style="margin-top:22px">Analyses et décryptages</h1>
    <p class="a-chapo">Des fiches pratiques pour comprendre les notions et les procédures, et des analyses de jurisprudence.</p>
</div></header>
<main class="pub-liste">{items}</main>'''+tail('_publications', fin=False)
    open(PUB+'index.html','w',encoding='utf-8').write(html.replace('{extra_js}',''))
    print('publications/index.html', len(html))
for a in ARTICLES: page_article(a)
page_publications()
