// Contrôle de non-régression du site.
//
//   node outils/verifier.mjs              compare chaque page à sa capture de référence
//   node outils/verifier.mjs --reference  (re)crée les captures de référence
//   node outils/verifier.mjs --page version-portrait   ne contrôle que les pages dont le chemin contient ce texte
//
// Pour chaque page, en ordinateur (1440 px) et en mobile (390 px) :
//   - erreurs JavaScript, fichiers locaux introuvables (images, vidéos, CSS, scripts) ;
//   - liens internes cassés et ancres (#section) qui ne mènent nulle part ;
//   - images qui ne s'affichent pas, débordement horizontal ;
//   - comparaison pixel par pixel avec la capture de référence, en indiquant
//     dans quelles sections quelque chose a bougé.
// Les vidéos, le mot qui change et le sélecteur de thèmes sont masqués (ils bougent tout seuls).
// Les polices Google ne se chargent pas dans l'environnement de contrôle : les captures utilisent
// les polices de secours, toujours les mêmes, ce qui suffit pour repérer ce qui a bougé.

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { PNG } from 'pngjs';
import pixelmatch from 'pixelmatch';

const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execSync('npm root -g').toString().trim(), 'playwright'));

const ICI = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.resolve(ICI, '..');
const REF = path.join(ICI, 'references');
const RES = path.join(ICI, 'resultats');

// Pages contrôlées : la version de référence, l'accueil et les pages domaines.
const PAGES = [
  'version-portrait/index.html',
  'version-portrait/essai.html',
  'index.html',
  'domaines/contentieux-civil.html',
  'domaines/contentieux-commercial.html',
  'domaines/conseil-juridique.html',
  'domaines/propriete-intellectuelle.html',
  'version-portrait/honoraires.html',
  'publications/index.html',
  'publications/creance-impayee-entre-commercants.html',
];
const ECRANS = [
  { nom: 'ordinateur', width: 1440, height: 900 },
  { nom: 'mobile', width: 390, height: 844, isMobile: true, hasTouch: true },
];
// Petits éléments qui bougent tout seuls : masqués. Les vidéos, elles, sont rendues invisibles
// (l'image fixe derrière reste visible) pour ne pas masquer le menu et le texte posés dessus.
const MASQUES = ['.rot', '.tsw', '.cue'];
const SEUIL_PIXELS = 150; // au-delà de 150 pixels différents (quelle que soit la taille de la page), on signale un changement

const args = process.argv.slice(2);
const modeReference = args.includes('--reference');
const filtre = args.includes('--page') ? args[args.indexOf('--page') + 1] : null;

const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.mp4': 'video/mp4', '.webm': 'video/webm', '.woff2': 'font/woff2' };

function serveur() {
  return new Promise((ok) => {
    const s = http.createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      if (p.endsWith('/')) p += 'index.html';
      const f = path.join(RACINE, p);
      if (!f.startsWith(RACINE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    });
    s.listen(0, '127.0.0.1', () => ok(s));
  });
}

const nomFichier = (page, ecran) => page.replace(/\.html$/, '').replace(/[\/ ]/g, '_') + '--' + ecran + '.png';

function comparer(refPath, nouv, sections) {
  const a = PNG.sync.read(fs.readFileSync(refPath));
  const b = PNG.sync.read(nouv);
  const w = Math.min(a.width, b.width), h = Math.min(a.height, b.height);
  const crop = (img) => { const o = new PNG({ width: w, height: h }); PNG.bitblt(img, o, 0, 0, w, h, 0, 0); return o; };
  const A = crop(a), B = crop(b), D = new PNG({ width: w, height: h });
  const n = pixelmatch(A.data, B.data, D.data, w, h, { threshold: 0.12 });
  // Lignes modifiées, regroupées en bandes, puis rattachées aux sections de la page
  const lignes = [];
  for (let y = 0; y < h; y++) {
    let c = 0;
    for (let x = 0; x < w; x++) { const i = (y * w + x) * 4; if (D.data[i] === 255 && D.data[i + 1] === 0 && D.data[i + 2] === 0) c++; }
    if (c > 2) lignes.push(y);
  }
  const bandes = [];
  for (const y of lignes) { const d = bandes[bandes.length - 1]; if (d && y - d[1] <= 40) d[1] = y; else bandes.push([y, y]); }
  const zones = new Set();
  for (const [y0, y1] of bandes) {
    const touchees = sections.filter((s) => s.bas > y0 && s.haut < y1).map((s) => s.nom);
    (touchees.length ? touchees : [`y ${y0} à ${y1}`]).forEach((z) => zones.add(z));
  }
  return { n, pct: (100 * n) / (w * h), hauteur: [a.height, b.height], zones: [...zones], diff: PNG.sync.write(D) };
}

async function controler(browser, base, page, ecran) {
  const ctx = await browser.newContext({ viewport: { width: ecran.width, height: ecran.height }, isMobile: !!ecran.isMobile, hasTouch: !!ecran.hasTouch, reducedMotion: 'reduce', deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const problemes = [];
  p.on('pageerror', (e) => problemes.push('Erreur JavaScript : ' + e.message));
  p.on('requestfailed', (r) => { if (r.url().startsWith(base)) problemes.push('Fichier introuvable : ' + r.url().slice(base.length)); });
  p.on('response', (r) => { if (r.url().startsWith(base) && r.status() >= 400) problemes.push(`Fichier introuvable (${r.status()}) : ` + decodeURIComponent(r.url().slice(base.length))); });
  await p.addInitScript(() => { try { sessionStorage.setItem('v3-intro', '1'); } catch (e) {} });
  await p.goto(base + '/' + page.split('/').map(encodeURIComponent).join('/'), { waitUntil: 'load' });
  await p.waitForTimeout(1200);

  // Liens internes et ancres
  const liens = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')));
  for (const href of new Set(liens)) {
    if (/^(https?:|mailto:|tel:|javascript:)/.test(href)) continue;
    if (href.startsWith('#')) {
      if (href.length > 1 && !(await p.evaluate((id) => !!document.getElementById(id), href.slice(1)))) problemes.push('Ancre introuvable : ' + href);
      continue;
    }
    const cible = path.resolve(RACINE, path.dirname(page), decodeURIComponent(href.split('#')[0].split('?')[0]));
    if (!fs.existsSync(cible)) problemes.push('Lien cassé : ' + href);
  }
  // Images, débordement horizontal
  const etat = await p.evaluate(() => ({
    images: [...document.images].filter((i) => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).map((i) => i.getAttribute('src').slice(0, 80)),
    deborde: document.documentElement.scrollWidth - window.innerWidth,
  }));
  etat.images.forEach((s) => problemes.push('Image qui ne s’affiche pas : ' + s));
  if (etat.deborde > 1) problemes.push(`La page déborde horizontalement de ${etat.deborde} px`);

  // Faire défiler toute la page pour déclencher les textes et images qui apparaissent au défilement
  await p.evaluate(async () => {
    for (let y = 0; y < document.documentElement.scrollHeight; y += Math.round(innerHeight * 0.6)) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 150)); }
  });
  await p.waitForTimeout(600);
  // Capture pleine page, éléments animés masqués
  await p.evaluate(() => { document.querySelectorAll('video').forEach((v) => { v.pause(); v.currentTime = 0; }); window.scrollTo(0, 0); });
  await p.evaluate(() => document.fonts && document.fonts.ready);
  await p.waitForTimeout(400);
  const sections = await p.evaluate(() => [...document.querySelectorAll('header, section[id], footer, nav')].map((e) => {
    const r = e.getBoundingClientRect();
    return { nom: e.id ? '#' + e.id : e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''), haut: r.top + scrollY, bas: r.bottom + scrollY };
  }));
  await p.addStyleTag({ content: 'video { visibility: hidden !important; }' });
  const masques = MASQUES.map((m) => p.locator(m));
  const png = await p.screenshot({ fullPage: true, mask: masques, maskColor: '#888888', animations: 'disabled' });
  await ctx.close();
  return { problemes: [...new Set(problemes)], png, sections };
}

const srv = await serveur();
const base = `http://127.0.0.1:${srv.address().port}`;
const browser = await chromium.launch();
fs.mkdirSync(REF, { recursive: true });
fs.rmSync(RES, { recursive: true, force: true });
fs.mkdirSync(RES, { recursive: true });

let echecs = 0, changements = 0;
for (const page of PAGES.filter((pg) => !filtre || pg.includes(filtre))) {
  for (const ecran of ECRANS) {
    const { problemes, png, sections } = await controler(browser, base, page, ecran.nom === 'mobile' ? ecran : ecran, page);
    const f = nomFichier(page, ecran.nom);
    const titre = `${page} (${ecran.nom})`;
    if (problemes.length) { echecs += problemes.length; console.log(`✗ ${titre}`); problemes.forEach((x) => console.log('    ' + x)); }
    if (modeReference) {
      fs.writeFileSync(path.join(REF, f), png);
      if (!problemes.length) console.log(`✓ ${titre} : référence enregistrée`);
      continue;
    }
    if (!fs.existsSync(path.join(REF, f))) { console.log(`? ${titre} : pas encore de référence (lancer avec --reference)`); continue; }
    const c = comparer(path.join(REF, f), png, sections);
    const bougeHauteur = Math.abs(c.hauteur[0] - c.hauteur[1]) > 2;
    if (c.n < SEUIL_PIXELS && !bougeHauteur) { if (!problemes.length) console.log(`✓ ${titre} : identique`); continue; }
    changements++;
    fs.writeFileSync(path.join(RES, f), png);
    fs.writeFileSync(path.join(RES, f.replace('.png', '--differences.png')), c.diff);
    console.log(`≠ ${titre} : ${c.n} pixels (${c.pct.toFixed(2)} %) ont changé` + (bougeHauteur ? `, hauteur ${c.hauteur[0]} → ${c.hauteur[1]} px` : ''));
    if (c.zones.length) console.log('    zones concernées : ' + c.zones.join(', '));
  }
}
await browser.close();
srv.close();
console.log(modeReference
  ? `\nRéférences enregistrées dans outils/references/.${echecs ? ` ${echecs} problème(s) à corriger.` : ''}`
  : `\n${echecs} problème(s), ${changements} capture(s) différente(s) de la référence.` + (changements ? ' Captures et différences (en rouge) dans outils/resultats/.' : ''));
process.exit(echecs ? 1 : 0);
