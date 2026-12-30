import re
import os
OUT=os.path.dirname(os.path.abspath(__file__))+'/'
V='../assets/videos/domaines/'
IDX='../version-portrait/index.html'

PAGES={
 'contentieux-civil': dict(
   title='Contentieux civil', design=1,
   catch="Vous êtes une société ou un particulier impliqué dans un litige civil et souhaitez faire valoir vos droits.",
   video='civil-livre-ouvert', filigrane='--lumiere: 0.5', sombre=True,
   suivi=True,
   suite="Et bien d'autres situations",
   cards=[
     ("Responsabilité civile", "Toute personne qui cause un dommage à autrui par sa faute est tenue de le réparer. La responsabilité civile permet d'obtenir l'indemnisation d'un préjudice corporel, matériel ou moral, que le dommage résulte d'un accident, d'une négligence ou du fait d'une chose ou d'une personne dont on doit répondre.", ""),
     ("Vices cachés et malfaçons", "Un bien, mobilier ou immobilier, présente un défaut caché qui le rend impropre à son usage, ou des travaux sont affectés de malfaçons. La garantie des vices cachés permet d'obtenir la restitution du prix ou sa réduction, à condition d'agir dans les deux ans suivant la découverte du vice ; pour les travaux, les garanties de parfait achèvement, biennale et décennale, ou la responsabilité de l'entreprise, peuvent être mobilisées.", ""),
     ("Assurances", "Refus de garantie, indemnisation insuffisante, retard de paiement : face à un assureur, tout part de ce que prévoit le contrat d'assurance. Les actions qui en découlent se prescrivent en principe par deux ans, d'où l'intérêt d'agir sans attendre.", ""),
     ("Cautionnement", "Vous vous êtes porté caution personnelle pour un proche ou pour une société, et l'on vous réclame aujourd'hui une dette qui n'est pas la vôtre ? Je vous assiste pour examiner votre engagement et défendre vos intérêts face au créancier.", ""),
   ]),
 'contentieux-commercial': dict(
   title='Contentieux commercial', design=1,
   catch="Vous faites face à un différend dans le cadre de vos relations d'affaires.",
   video='commercial-echecs-nb', filigrane='--force: 0.5; --flou: 0px', cadre='cote',
   suivi=True,
   cards=[
     ("Responsabilité contractuelle", "Elle couvre les litiges nés de l'exécution d'un contrat : marchandise non livrée ou non conforme, prestation mal exécutée, retard, engagement non tenu. Selon les cas, il est possible de demander l'exécution forcée, une réduction du prix, la résolution du contrat ou des dommages et intérêts.", ""),
     ("Rupture brutale de relations commerciales", "La loi sanctionne le fait de mettre fin, même partiellement, à une relation commerciale établie sans préavis écrit suffisant, compte tenu notamment de sa durée. Elle sanctionne aussi le fait d'obtenir, sous la menace d'une rupture, des conditions manifestement abusives.", ""),
     ("Recouvrement de créances", "Une facture reste impayée malgré les relances. Un courrier d'avocat suffit parfois à débloquer la situation ; à défaut, plusieurs voies s'offrent au créancier : injonction de payer, référé-provision ou action au fond. À l'inverse, une somme réclamée peut être contestée si elle n'est pas due.", ""),
     ("Contentieux de la concurrence", "Ce contentieux regroupe les litiges nés des relations avec vos concurrents et vos partenaires sur le marché. La concurrence est libre, mais encadrée : concurrence déloyale (dénigrement, confusion, désorganisation d'une entreprise), parasitisme, ou encore pratiques restrictives de concurrence, comme le fait d'imposer à un partenaire un déséquilibre significatif dans les obligations des parties.", ""),
     ("Contentieux <span class=\"nb\">post-acquisition</span> de société", "Après le rachat d'une société, des dettes ou des risques non révélés peuvent apparaître : la garantie d'actif et de passif permet alors, dans les conditions prévues par l'acte de cession, d'en obtenir la prise en charge par le cédant. Le calcul du prix définitif peut aussi donner lieu à contestation.", ""),
     ("Associés et dirigeants", "J'interviens également dans les litiges qui touchent à la vie de la société : conflits entre associés ou mise en cause de la responsabilité d'un dirigeant.", ""),
     ("Contrefaçon", "Reproduire ou imiter une marque, une œuvre protégée ou un dessin et modèle sans l'autorisation de son titulaire constitue une contrefaçon. Différentes procédures permettent d'en faire constater les actes, notamment par une saisie-contrefaçon, d'en obtenir la cessation et d'être indemnisé.", ""),
   ]),
 'conseil-juridique': dict(
   title='Conseil', design=1, suivi=True,
   catch="Vous souhaitez sécuriser vos relations d'affaires, protéger vos créations ou bénéficier d'un appui juridique régulier.",
   video='conseil-signature', filigrane='--force: 0.32',
   cards=[
     ("Rédaction contractuelle", "Un contrat bien rédigé prévient la plupart des litiges. Je rédige, relis et négocie vos contrats pour qu'ils traduisent fidèlement vos engagements : conditions générales de vente, contrats commerciaux, de prestation de services ou fournisseurs, accords de consortium, protocoles transactionnels, etc.", ""),
     ("Anticiper un litige", "Une relation se tend, un litige se dessine. Avant que la situation ne s'envenime, je vous aide à évaluer les forces et les faiblesses de votre position, à adopter la bonne posture et à explorer les pistes de résolution amiable.", ""),
     ("Service juridique externalisé", "Vous dirigez une TPE ou une PME sans juriste salarié. Je vous apporte un appui ponctuel ou régulier sur les questions juridiques du quotidien, le développement de la société ou la faisabilité d'un projet.", ""),
     ("Recouvrement externalisé", "Vous faites face régulièrement à des impayés, par exemple dans une activité de location de box. Je prends en charge les relances par courrier d'avocat et, si nécessaire, les procédures de recouvrement.", ""),
     ("Formations juridiques", "Des formations sur mesure pour vos équipes, adaptées à votre activité.", ""),
     ("Créations et marques", "Dépôt de marque, protection par le droit d'auteur, dessins et modèles : je vous aide à choisir les moyens de protéger vos créations et vos projets, et à vérifier au préalable l'existence de marques antérieures. Je me forme régulièrement en propriété intellectuelle.", "Propriété intellectuelle"),
     ("Licences et cessions de droits", "Céder ou concéder des droits d'auteur, une marque ou un logiciel suppose un contrat précis : étendue des droits, territoire, durée, rémunération. En droit d'auteur, chaque droit cédé doit être mentionné distinctement et son domaine d'exploitation délimité.", ""),
     ("Secret des affaires", "Avant de partager des informations stratégiques avec un partenaire, un prestataire ou un investisseur, un accord de confidentialité et des clauses adaptées permettent de les protéger.", ""),
   ]),
}
ORDER=['contentieux-civil','contentieux-commercial','conseil-juridique']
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
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Familjen+Grotesk:ital,wght@0,500;1,500&family=Albert+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
    *, *::before, *::after {{ margin: 0; padding: 0; box-sizing: border-box; }}
    :root {{
        /* Même palette que la page principale */
        --vert: #5f6650; --vert-dark: #4d5341; --beige: #e6dccb; --noir: #2b211c; --blanc: #f8f3ec; --brun: #4a3329; --texte-2: #6b5c51;
        --fond-1: #e8dfd1; --fond-2: #f2ece3; --nacre: var(--fond-1);
        /* --titre pour les titres de page et de section, --sans pour tout le reste, --nom pour le logo seulement */
        --titre: 'Familjen Grotesk', 'Albert Sans', sans-serif; --nom: 'Cormorant Garamond', Georgia, serif; --sans: 'Albert Sans', system-ui, sans-serif;
        --ease: cubic-bezier(0.22, 1, 0.36, 1);
    }}
    body {{ font-family: var(--sans); font-size: 1.0625rem; line-height: 1.7; background: var(--fond-2); color: var(--noir); -webkit-font-smoothing: antialiased; }}
    a {{ color: inherit; text-decoration: none; }}

    .nav {{ position: fixed; top: 0; left: 0; right: 0; z-index: 100; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 22px 5vw; transition: background-color 0.6s, padding 0.4s; }}
    .nav.scrolled {{ background: transparent; padding: 14px 5vw; }}
    .logo {{ font-family: var(--nom); line-height: 1.2; font-size: 1.6rem; font-weight: 600; letter-spacing: -0.04em; }}
    .logo em {{ font-style: normal; font-weight: 600; color: var(--vert); }}
    .nav.sur-fonce .logo, .nav.sur-fonce .logo em {{ color: var(--blanc); }}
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
    h1, .t2 {{ font-family: var(--titre); font-weight: 500; letter-spacing: -0.015em; word-spacing: 0; text-wrap: balance; }}
    h1 {{ font-size: clamp(2.52rem, 5.208vw, 4.704rem); line-height: 1.21; }}
    .t2 {{ font-size: clamp(1.68rem, 2.856vw, 2.52rem); line-height: 1.33; }}
    .t3 {{ font-family: var(--sans); font-weight: 600; letter-spacing: -0.01em; font-size: 1.1875rem; line-height: 1.35; }}
    .catch {{ font-size: clamp(1.125rem, 1.5vw, 1.3125rem); line-height: 1.6; }}
    .btn {{ display: inline-flex; align-items: center; gap: 14px; padding: 16px 28px; border-radius: 100px; background: var(--vert); color: var(--blanc); font-size: 0.875rem; letter-spacing: 0.01em; transition: background 0.3s; }}
    .btn:hover {{ background: var(--vert-dark); }}
    .btn svg {{ transition: transform 0.4s var(--ease); }}
    .btn:hover svg {{ transform: translateX(4px); }}
    .reveal {{ opacity: 0; transform: translateY(24px); transition: opacity 1s var(--ease), transform 1s var(--ease); transition-delay: var(--d, 0ms); }}
    .reveal.in {{ opacity: 1; transform: none; }}
    .rise {{ display: block; overflow: hidden; padding-bottom: 0.1em; }}
    .rise > span {{ display: inline-block; animation: up 1.3s var(--ease) both; animation-delay: var(--d, 100ms); }}
    @keyframes up {{ from {{ transform: translateY(105%); }} to {{ transform: none; }} }}
    video, .vposter {{ display: block; width: 100%; height: 100%; object-fit: cover; }}

    /* Bloc d'appel au rendez-vous et autres domaines (communs) */
    .callout {{ background: var(--noir); color: var(--blanc); padding: 110px 5vw; text-align: center; }}
    .callout .big {{ font-family: var(--titre); font-weight: 500; letter-spacing: -0.015em; word-spacing: 0; font-size: clamp(1.68rem, 3.36vw, 2.688rem); line-height: 1.31; margin-bottom: 28px; }}
    .callout .big em {{ font-style: italic; color: var(--beige); }}
    .callout-link {{ display: inline-flex; align-items: center; gap: 12px; padding-bottom: 4px; border-bottom: 1px solid rgba(230, 220, 203, 0.5); color: var(--beige); font-size: 0.95rem; transition: border-color 0.3s, color 0.3s; }}
    .callout-link:hover {{ color: var(--blanc); border-color: var(--blanc); }}
    .callout-link:focus-visible {{ outline: 2px solid var(--beige); outline-offset: 4px; }}
    @media (min-width: 768px) {{ .callout .big {{ white-space: nowrap; }} }}
    .footer {{ background: var(--noir); color: rgba(248, 243, 236, 0.7); border-top: 1px solid rgba(248, 243, 236, 0.1); padding: 34px 5vw; display: flex; justify-content: space-between; gap: 20px; flex-wrap: wrap; align-items: baseline; font-size: 0.875rem; line-height: 1.5; }}
    .footer .logo {{ color: var(--blanc); font-size: 1.3rem; }}
{css}
    @media (max-width: 900px) {{
        .tabs {{ display: none; }}
        .cta-nav {{ grid-column: 3; }}
        .nav .logo {{ transition: opacity 0.3s; }} .nav.scrolled .logo {{ opacity: 0; pointer-events: none; }}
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
        <a href="../publications/index.html" class="{on_pub}">Publications</a>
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
def tail(key, fin=True):
    debut = f'''
<section class="callout" data-fonce>
    <h2 class="big reveal">Votre situation appelle <em>une stratégie sur mesure</em>.</h2>
    <a href="{IDX}#contact" class="callout-link reveal" style="--d:120ms">Prendre rendez-vous {ARROW}</a>
</section>
''' if fin else ''
    return debut + f'''
<footer class="footer" data-fonce><a href="{IDX}" class="logo">S<em>M</em></a><span>Sarah Mostfa, avocate au Barreau de Lyon, 14 rue de la Charité, 69002 Lyon</span></footer>

<script>
(function () {{
    var nav = document.getElementById('nav');
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var fonces = [].slice.call(document.querySelectorAll('[data-fonce]'));
    function onScroll() {{
        nav.classList.toggle('scrolled', window.scrollY > 40);
        nav.classList.toggle('sur-fonce', fonces.some(function (f) {{ var b = f.getBoundingClientRect(); return b.top < 36 && b.bottom > 36; }}));
    }}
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
CSS1='''    /* En-tête commun */
    .d-head { background: var(--noir); color: var(--blanc); }
    .d-head-in { max-width: 1300px; margin: 0 auto; padding: clamp(150px, 24vh, 220px) 7vw clamp(60px, 9vh, 90px); }
    .d-head .catch { margin-top: 26px; max-width: 36em; color: #e9dfd2; }
    /* Cartes (Honoraires) */
    .body1 { padding: clamp(80px, 12vh, 120px) 7vw; max-width: 1300px; margin: 0 auto; }
    .part-title { margin-bottom: 34px; }
    .cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 5vw; }
    .card { padding: 28px 0 36px; border-top: 1px solid rgba(43, 33, 28, 0.3); }
    .card h3 { margin-bottom: 10px; }
    .card p { color: var(--texte-2); }
    .note-box { margin-top: 20px; padding: 24px 28px; background: var(--fond-1); }
    /* Articles */
    .a-head { padding: 160px 7vw 70px; background: var(--fond-1); }
    .a-head-in { max-width: 1100px; margin: 0 auto; }
    .a-meta { display: flex; flex-wrap: wrap; gap: 10px; margin: 22px 0 22px; }
    .a-tag { padding: 6px 14px; border-radius: 100px; background: rgba(43, 33, 28, 0.08); font-size: 0.8125rem; font-weight: 500; }
    .a-tag.type { background: var(--vert); color: var(--blanc); }
    .a-head h1 { font-size: clamp(2.016rem, 4.032vw, 3.528rem); line-height: 1.26; max-width: 18em; }
    .a-chapo { margin-top: 24px; max-width: 40em; font-size: clamp(1.125rem, 1.5vw, 1.3125rem); line-height: 1.6; }
    .a-wrap { max-width: 1100px; margin: 0 auto; padding: 80px 7vw 100px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 3fr); gap: 5vw; align-items: start; }
    .a-toc { position: sticky; top: 110px; }
    .a-toc p { font-size: 0.8125rem; font-weight: 600; margin-bottom: 12px; }
    .a-toc ol { list-style: none; border-left: 1px solid rgba(43, 33, 28, 0.18); }
    .a-toc a { display: block; padding: 7px 0 7px 16px; font-size: 0.875rem; line-height: 1.35; color: var(--texte-2); transition: color 0.3s; }
    .a-toc a:hover { color: var(--noir); }
    .a-body { max-width: 68ch; }
    .a-part + .a-part { margin-top: 56px; }
    .a-body h2 { font-family: var(--titre); font-weight: 500; letter-spacing: -0.015em; word-spacing: 0; font-size: clamp(1.512rem, 2.352vw, 2.016rem); line-height: 1.33; margin-bottom: 18px; scroll-margin-top: 100px; }
    .a-body h3 { font-weight: 600; letter-spacing: -0.01em; font-size: 1.1875rem; line-height: 1.35; margin: 30px 0 10px; }
    .a-body p, .a-body li { font-size: 1.0625rem; line-height: 1.7; color: #3d322b; }
    .a-body p + p { margin-top: 12px; }
    .a-body ul { margin: 6px 0 0; padding-left: 0; list-style: none; }
    .a-body li { position: relative; padding: 6px 0 6px 22px; }
    .a-body li::before { content: ''; position: absolute; left: 0; top: 19px; width: 10px; height: 1px; background: var(--brun); }
    .a-body strong { font-weight: 600; color: var(--noir); }
    .a-nb { margin-top: 14px; padding-left: 16px; border-left: 2px solid var(--vert); font-style: italic; }
    .a-encadre { padding: 34px 36px 30px; border-radius: 20px; background: var(--fond-1); }
    .a-encadre h2 { margin-bottom: 10px; }
    .a-cta { margin-top: 56px; padding: 34px 36px; border-radius: 20px; background: var(--noir); color: var(--blanc); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px; }
    .a-cta p { font-weight: 500; font-size: 1.1875rem; line-height: 1.35; color: var(--blanc) !important; max-width: 22em; }
    .a-cta-btn { padding: 14px 24px; border-radius: 100px; background: var(--fond-1); color: var(--noir); font-size: 0.875rem; font-weight: 500; white-space: nowrap; transition: background 0.3s; }
    .a-cta-btn:hover { background: var(--blanc); }
    .a-avert { margin-top: 28px; font-size: 0.875rem !important; font-style: italic; color: var(--texte-2) !important; }
    .a-refs { margin-top: 36px; border-top: 1px solid rgba(43, 33, 28, 0.18); padding-top: 18px; }
    .a-refs summary { cursor: pointer; font-weight: 600; font-size: 1rem; }
    .a-refs li { font-size: 0.875rem !important; line-height: 1.6 !important; }
    .a-refs a { color: var(--vert-dark); text-decoration: underline; text-underline-offset: 3px; }
    .pub-liste { max-width: 1300px; margin: 0 auto; padding: 70px 7vw 100px; display: grid; gap: 18px; }
    .pub-item { display: block; padding: 32px 36px; background: var(--fond-1); transition: background 0.3s; }
    .pub-item:hover { background: #e2d7c6; }
    .pub-item h2 { font-family: var(--titre); font-weight: 500; letter-spacing: -0.015em; word-spacing: 0; font-size: clamp(1.428rem, 2.184vw, 1.932rem); line-height: 1.33; margin: 14px 0 10px; }
    .pub-item.venir { background: none; border: 1px solid rgba(43, 33, 28, 0.2); } .pub-item.venir:hover { background: none; }
    .pub-item p { color: var(--texte-2); line-height: 1.7; max-width: 60ch; }
    /* Thèmes : la liste suit la lecture, l'image de la page reste en filigrane */
    .m-suivi { position: relative; background: var(--fond-1); }
    .filigrane { position: absolute; inset: 0; }
    .filigrane-vue { position: sticky; top: 0; height: 100vh; max-height: 100%; overflow: hidden; }
    .filigrane-img { position: absolute; inset: -12px; background-size: cover; background-position: center; filter: blur(var(--flou, 3px)) sepia(0.35) brightness(var(--lumiere, 1)) contrast(var(--contraste, 1)); opacity: var(--force, 0.4); }
    .filigrane-vue::after { content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(232, 223, 209, 0.75), rgba(232, 223, 209, 0.35) 45%, rgba(232, 223, 209, 0.55)); opacity: var(--voile, 1); }
    /* Vidéo verticale : posée à droite et fondue vers la gauche, pour voir les pièces en entier */
    .cote .filigrane-img, .cote .filigrane-img video { background-position: 50% 44%; object-position: 50% 44%; }
    @media (min-width: 901px) { .cote .filigrane-img { left: 32%; -webkit-mask-image: linear-gradient(90deg, transparent, #000 45%); mask-image: linear-gradient(90deg, transparent, #000 45%); } }
    .suivi { position: relative; max-width: 1300px; margin: 0 auto; padding: 0 7vw; display: grid; grid-template-columns: minmax(0, 6fr) 1px minmax(0, 7fr); gap: 3.6vw; }
    .s-titres, .s-filet { position: sticky; top: 19vh; height: 62vh; align-self: start; margin: 5vh 0; }
    .s-titres ul { list-style: none; position: relative; transition: transform 0.9s var(--ease); }
    .s-titres a { display: block; width: fit-content; padding: min(6px, 0.65vh) 0; font-weight: 500; letter-spacing: -0.02em; line-height: 1.15; font-size: min(clamp(1.45rem, 2.3vw, 2.1rem), 3.5vh); text-wrap: balance; color: #6f6257; transform: scale(0.76); transform-origin: left center; transition: color 0.5s, transform 0.9s var(--ease); }
    .s-titres a.pres, .s-titres a:hover { color: #544840; }
    .s-titres a.on { color: var(--noir); transform: none; }
    .s-groupe { margin-top: 1.6vh; font-size: 0.875rem; line-height: 1.5; color: var(--vert-dark); }
    .s-filet { background: rgba(43, 33, 28, 0.25); }
    .s-filet i { position: absolute; left: -1px; top: 0; width: 3px; height: 100%; background: var(--brun); transform-origin: top; transform: scaleY(0); }
    .s-textes { padding: 5vh 0; }
    .s-textes article { min-height: 62vh; display: flex; flex-direction: column; justify-content: center; }
    .s-textes h2 { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
    .s-textes p { font-size: clamp(1.0625rem, 1.35vw, 1.25rem); line-height: 1.7; color: var(--noir); }
    /* « Et bien d'autres situations » : détaché de la liste, en italique */
    .s-suite { font-style: italic; font-weight: 400; letter-spacing: -0.02em; line-height: 1.15; }
    .s-titres .s-suite { font-size: calc(min(clamp(1.45rem, 2.3vw, 2.1rem), 3.5vh) * 0.76); margin-top: 1.4rem; color: #6f6257; }
    .sombre .s-titres .s-suite { color: #cfc4b7; }
    .s-textes .s-suite { display: none; }
    .s-textes p + p { margin-top: 0.75em; }
    .nb { white-space: nowrap; }
    @media (min-width: 901px) {
        /* Les textes restent tous au même endroit, face au titre : seul le contenu change */
        .anime .s-textes { height: calc(var(--n) * 52vh + 72vh); }
        .anime .s-scene { position: sticky; top: 19vh; height: 62vh; display: grid; align-items: center; }
        .anime .s-scene article { grid-area: 1 / 1; min-height: 0; display: block; opacity: 0; pointer-events: none; transition: opacity 0.3s; }
        .anime .s-scene article.on { opacity: 1; pointer-events: auto; transition: opacity 0.7s 0.2s; }
    }
    /* Contentieux civil : texte clair posé sur l'image assombrie */
    .sombre { background: #211c18; color: var(--blanc); }
    .sombre .filigrane-img { inset: 0; opacity: 1; filter: brightness(var(--lumiere, 0.5)) sepia(0.25); }
    .sombre .filigrane-vue::after { display: none; }
    .sombre .s-titres a { color: #cfc4b7; }
    .sombre .s-titres a.pres, .sombre .s-titres a:hover { color: #e2d9cd; }
    .sombre .s-titres a.on { color: #fff; }
    .sombre .s-filet { background: rgba(248, 243, 236, 0.28); }
    .sombre .s-filet i { background: var(--blanc); }
    .sombre .s-textes p { color: var(--blanc); }
    .d-head.clair { background: var(--fond-1); color: var(--noir); }
    .d-head.clair .catch { color: var(--noir); }
    /* Déroulement en quatre étapes */
    .methode { max-width: 1300px; margin: 0 auto; padding: clamp(110px, 17vh, 170px) 7vw clamp(90px, 14vh, 140px); }
    .methode .t2 { margin-bottom: 64px; }
    .m-steps { list-style: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; }
    .m-steps li { position: relative; padding-top: 34px; border-top: 1px solid rgba(74, 51, 41, 0.45); }
    .m-num { position: absolute; top: -17px; left: 0; display: grid; place-items: center; width: 34px; height: 34px; border-radius: 50%; background: var(--brun); color: var(--blanc); font-size: 0.875rem; line-height: 1; font-weight: 600; }
    .m-steps li:not(:last-child)::after { content: ''; position: absolute; top: -5px; right: -20px; width: 9px; height: 9px; border-top: 1px solid var(--brun); border-right: 1px solid var(--brun); transform: rotate(45deg); }
    .m-steps .t3 { margin: 4px 0 10px; }
    .m-steps p { font-size: 1rem; line-height: 1.6; color: var(--texte-2); }
'''
CSS1M='''        .d-head-in { padding: 130px 20px 54px; }
        .body1 { padding: 64px 20px; }
        .cards { grid-template-columns: 1fr; }
        .suivi { display: block; padding: 20px 20px 30px; }
        .s-titres, .s-filet { display: none; }
        .s-textes { padding: 0; }
        .s-textes article { min-height: 0; padding: 30px 0; border-bottom: 1px solid rgba(43, 33, 28, 0.25); }
        .sombre .s-textes article { border-color: rgba(248, 243, 236, 0.28); }
        .s-textes article:last-child { border-bottom: 0; }
        .s-textes .s-suite { display: block; padding: 30px 0; border-top: 1px solid rgba(43, 33, 28, 0.25); font-size: 1.5rem; line-height: 1.25; }
        .sombre .s-textes .s-suite { border-color: rgba(248, 243, 236, 0.28); }
        .s-textes h2 { position: static; width: auto; height: auto; clip-path: none; margin-bottom: 10px; font-weight: 600; letter-spacing: -0.015em; line-height: 1.25; font-size: 1.5rem; }
        .a-head { padding: 130px 20px 50px; }
        .a-wrap { grid-template-columns: 1fr; padding: 50px 20px 80px; }
        .a-toc { position: static; }
        .a-encadre, .a-cta { padding: 26px 22px; }
        .pub-liste { padding: 50px 20px 80px; }
        .methode { padding: 84px 20px; }
        .m-steps { grid-template-columns: 1fr; gap: 48px; }
        .m-steps li:not(:last-child)::after { display: none; }
'''
METHODE=[("Analyse du dossier","Contrats, échanges, pièces : nous faisons le point sur vos forces, vos faiblesses et vos options."),
         ("Recherche d'une solution amiable","Lorsque c'est opportun : courrier d'avocat, mise en demeure, négociation, en vue d'un accord."),
         ("Procédure judiciaire","Mesures conservatoires (saisie conservatoire, saisie-contrefaçon…), action au fond ou en référé devant le tribunal compétent."),
         ("Exécution des décisions","Faire exécuter la décision obtenue, avec un commissaire de justice si nécessaire.")]
METHODE_CONSEIL=[("Échange sur votre besoin","Vous m'exposez votre activité, votre projet et vos contraintes."),
         ("Convention d'honoraires","Le contenu de la mission et ses modalités sont fixés par écrit avant de commencer."),
         ("Rédaction ou avis","Je prépare le contrat, la consultation ou les démarches, puis nous les revoyons ensemble."),
         ("Suivi","Je reste disponible pour adapter les documents et répondre à vos questions.")]
def methode_html(conseil=False):
    titre='Comment se déroule une mission de conseil' if conseil else 'Comment se déroule un dossier contentieux'
    etapes=''.join(f'<li class="reveal" style="--d:{i*110}ms"><span class="m-num" aria-hidden="true">{i+1}</span><h3 class="t3">{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(METHODE_CONSEIL if conseil else METHODE))
    return f'''<section class="methode">
    <h2 class="t2 reveal">{titre}</h2>
    <ol class="m-steps">{etapes}</ol>
</section>'''
def cartes_html(cards):
    return '<div class="cards">'+''.join(f'<article class="card reveal" style="--d:{(i%2)*100}ms"><h3 class="t3">{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(cards))+'</div>'
# Titres qui suivent la lecture : le thème lu reste au centre, les autres restent visibles en plus clair
SUIVI_JS="""<script>
(function () {
    var bloc = document.querySelector('.suivi'), liste = bloc.querySelector('ul');
    var liens = [].slice.call(liste.querySelectorAll('a')), textes = [].slice.call(bloc.querySelectorAll('article'));
    var reduit = matchMedia('(prefers-reduced-motion: reduce)'), actif = -1, attente = false;
    var zone = bloc.querySelector('.s-textes'), jauge = bloc.querySelector('.s-filet i');
    bloc.classList.add('anime');
    function centrer() {
        var li = liens[actif].parentNode;
        var y = liste.parentNode.clientHeight / 2 - li.offsetTop - li.offsetHeight / 2;
        liste.style.transform = 'translateY(' + Math.max(y, 66 - innerHeight * 0.24) + 'px)';
    }
    function suivre() {
        attente = false;
        var z = zone.getBoundingClientRect(), c = innerHeight / 2 - z.top, vh = innerHeight / 100;
        var choix = Math.max(0, Math.min(textes.length - 1, Math.floor((c - 36 * vh) / (52 * vh))));
        jauge.style.transform = 'scaleY(' + Math.max(0, Math.min(1, (c - 36 * vh) / (textes.length * 52 * vh))) + ')';
        if (choix === actif) return;
        actif = choix;
        textes.forEach(function (t, i) { t.classList.toggle('on', i === choix); });
        liens.forEach(function (l, i) { l.classList.toggle('on', i === choix); l.classList.toggle('pres', Math.abs(i - choix) === 1); if (i === choix) l.setAttribute('aria-current', 'true'); else l.removeAttribute('aria-current'); });
        centrer();
    }
    function aller(i, doux) {
        if (!matchMedia('(min-width: 901px)').matches) { textes[i].scrollIntoView(); return; }
        var y = zone.getBoundingClientRect().top + scrollY + innerHeight * (0.36 + 0.52 * (i + 0.5)) - innerHeight / 2;
        scrollTo({ top: y, behavior: doux && !reduit.matches ? 'smooth' : 'instant' });
    }
    liens.forEach(function (l, i) { l.addEventListener('click', function (e) { e.preventDefault(); aller(i, true); }); });
    var vise = textes.indexOf(document.getElementById(location.hash.slice(1)));
    if (vise > 0) addEventListener('load', function () { aller(vise, false); });
    addEventListener('scroll', function () { if (!attente) { attente = true; requestAnimationFrame(suivre); } }, { passive: true });
    addEventListener('resize', function () { suivre(); centrer(); });
    if (document.fonts) document.fonts.ready.then(centrer);
    suivre();
})();
</script>"""
def phrases(d):
    # retour à la ligne à chaque nouvelle phrase
    return ''.join(f'<p>{x}</p>' for x in re.split(r'(?<=[.?!]) (?=[A-ZÀÂÉÈÊÎÔÇŒ«])',d))
def corps1(key):
    p=PAGES[key]
    if 'parts' in p:
        parts=''.join(f'<section class="part"><h2 class="t2 part-title reveal">{t}</h2>{cartes_html(c)}</section>' for t,c in p['parts'])
        return f'''<main class="body1">
    {parts}
    <p class="note-box reveal">{p["note"]}</p>
</main>'''
    # troisième valeur d'un thème : intitulé de groupe affiché au-dessus (facultatif)
    themes=p['cards']
    suite=p.get('suite')  # ligne qui clôt la liste, sans texte associé
    on=lambda i: ' class="on"' if i==0 else ''
    titres=''.join((f'<li class="s-groupe">{g}</li>' if g else '')+f'<li><a href="#theme-{i+1}"{on(i)}>{t}</a></li>' for i,(t,d,g) in enumerate(themes))+(f'<li class="s-suite">{suite}</li>' if suite else '')
    textes=''.join(f'<article id="theme-{i+1}"{on(i)}><h2>{t}</h2>{phrases(d)}</article>' for i,(t,d,g) in enumerate(themes))
    italique='<link href="https://fonts.googleapis.com/css2?family=Albert+Sans:ital,wght@1,400&display=swap" rel="stylesheet">\n' if suite else ''
    return italique+f'''<main class="m-suivi{' sombre" data-fonce' if p.get('sombre') else '"'}>
    <div class="filigrane {p.get("cadre","")}" aria-hidden="true"{f' style="{p["filigrane"]}"' if p.get('filigrane') else ''}><div class="filigrane-vue"><div class="filigrane-img" style="background-image:url({V}{p["video"]}.jpg)">{video(p["video"])}</div></div></div>
    <div class="suivi">
        <nav class="s-titres" aria-label="Thèmes"><ul>{titres}</ul></nav>
        <div class="s-filet" aria-hidden="true"><i></i></div>
        <div class="s-textes" style="--n: {len(themes)}"><div class="s-scene">{textes}</div>{f'<p class="s-suite">{suite}</p>' if suite else ''}</div>
    </div>
</main>
{SUIVI_JS}
{methode_html(key=='conseil-juridique')}'''
def page1(key):
    p=PAGES[key]
    return f'''<header class="d-head{' clair"' if p.get('sombre') else '" data-fonce'}><div class="d-head-in">
    <h1><span class="rise"><span>{p["title"]}</span></span></h1>
    <p class="catch reveal" style="--d:300ms">{p["catch"]}</p>
</div></header>
{corps1(key)}'''

GEN={1:(CSS1,CSS1M,page1)}
def dd_links(courant):
    return ''.join(f'<a role="menuitem" href="../domaines/{k}.html"'+(' class="cur"' if k==courant else '')+f'>{PAGES[k]["title"]}</a>' for k in ORDER)
def ecrire(chemin, key, p, on_dom='on', on_hon=''):
    css,cssm,fn=GEN[p['design']]
    PAGES.setdefault(key, p)
    html=HEAD.format(title=p['title'],catch=p['catch'],css=css,css_m=cssm,idx=IDX,ddlinks=dd_links(key),on_dom=on_dom,on_hon=on_hon,on_pub='')+fn(key)+tail(key)
    open(chemin,'w',encoding='utf-8').write(html.replace('{extra_js}',''))
    print(os.path.relpath(chemin, OUT+'..'), len(html))
for key in ORDER:
    ecrire(OUT+key+'.html', key, PAGES[key])
ecrire(OUT+'../version-portrait/honoraires.html', '_honoraires', HONORAIRES, on_dom='', on_hon='on')
del PAGES['_honoraires']
# L'ancienne page Propriété intellectuelle renvoie vers la page Conseil, qui la remplace
open(OUT+'propriete-intellectuelle.html','w',encoding='utf-8').write('''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><title>Propriété intellectuelle, Sarah Mostfa</title><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=conseil-juridique.html#theme-6"></head>
<body><p><a href="conseil-juridique.html#theme-6">La propriété intellectuelle se trouve désormais sur la page Conseil.</a></p></body></html>
''')

# ═════ Publications ═════
ARTICLES=[
 dict(slug='creance-impayee-entre-commercants', titre="Créance impayée entre commerçants : comment agir ?",
      type='Guide du dirigeant', domaine='Contentieux commercial', maj='Décembre 2026',
      chapo="Vous avez livré, facturé, relancé, et votre client ne paie toujours pas. Entre commerçants, vous disposez de plusieurs moyens d’action.",
      sommaire=[('sans-juge','Agir sans juge'),('devant-le-juge','Agir devant le juge'),('points-attention','Points d’attention'),('si-on-vous-reclame','Si l’on vous réclame une facture'),('consulter','Quand consulter un avocat'),('textes','Textes de référence')]),
]
A_VENIR=[("Droit civil","Le devoir de conseil du professionnel en matière contractuelle","Étendue et limites de l'obligation d'information et de conseil dans les rapports B2B et B2C."),
         ("Rédaction contractuelle","Clauses abusives : ce que change la réforme du droit des contrats","Impact pratique des nouvelles dispositions sur la rédaction et la négociation des contrats d'affaires.")]
PUB=OUT+'../publications/'
def tags(a):
    return f'<p class="a-meta"><span class="a-tag type">{a["type"]}</span><span class="a-tag">{a["domaine"]}</span><span class="a-tag">Mise à jour : {a["maj"]}</span></p>'
def page_article(a):
    corps=open(PUB+'_sources/'+a['slug']+'.html',encoding='utf-8').read()
    toc=''.join(f'<li><a href="#{i}">{l}</a></li>' for i,l in a['sommaire'])
    css,cssm,_=GEN[1]
    html=HEAD.format(title=a['titre'],catch=a['chapo'],css=css,css_m=cssm,idx=IDX,ddlinks=dd_links(''),on_dom='',on_hon='',on_pub='on')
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
    items+=''.join(f'''<div class="pub-item venir"><p class="a-meta"><span class="a-tag">{e}</span><span class="a-tag">À paraître</span></p><h2>{t}</h2><p>{d}</p></div>''' for e,t,d in A_VENIR)
    html=HEAD.format(title='Publications',catch="Analyses de jurisprudence et guides de Maître Sarah Mostfa, avocate au Barreau de Lyon.",css=css,css_m=cssm,idx=IDX,ddlinks=dd_links(''),on_dom='',on_hon='',on_pub='on')
    html+=f'''<header class="d-head" data-fonce><div class="d-head-in">
    <h1><span class="rise"><span>Analyses et décryptages</span></span></h1>
    <p class="catch reveal" style="--d:300ms">Des guides pour comprendre les notions et les procédures, et des analyses de jurisprudence.</p>
</div></header>
<main class="pub-liste">{items}</main>'''+tail('_publications', fin=False)
    open(PUB+'index.html','w',encoding='utf-8').write(html.replace('{extra_js}',''))
    print('publications/index.html', len(html))
for a in ARTICLES: page_article(a)
page_publications()
