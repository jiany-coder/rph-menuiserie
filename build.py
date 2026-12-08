#!/usr/bin/env python3
# Generateur du site Renov'Pro Habitat (maquette Next Business). Sortie: /home/claude/rph/site
import os, json, html, shutil, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "dist")
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + "/assets")
BASE = "https://www.renovprohabitat.com"  # domaine cible (a confirmer au moment de la mise en ligne)
CDN = "https://le-de.cdn-website.com/780d4b5b5ef24e46a6423ca6a24e5089/dms3rep/multi/opt/"
IMG = {
    "hero": CDN + "240109-lef-visuelsite-2399x1380--1920w.jpg",
    "fenetre": CDN + "ambiance+fene-tres+pvc+fullsun+bouvet-835w.jpg",
    "volets": CDN + "pexels-photo-17373417-835w.jpeg",
    "porte": CDN + "alamo-securite-ambiance-decayeux-556w.jpg",
    "garage": CDN + "balise-image-lef-portes-garage-enroulables-556w.jpg",
    "portail": CDN + "apjs-ricateau-portail-alu-gypass-moteur-somfy-556w.jpg",
    "store": CDN + "balise-image-lef-villeneuve-loubet-store-banne.jpg-835w.JPG",
    "logo": CDN + "t%C3%A9l%C3%A9chargement-238w.png",
}
TEL, TELH = "02 35 52 01 00", "+33235520100"
ADDR = "177 route de Paris, 76920 Amfreville-la-Mi-Voie"
NAME = "Renov'Pro Habitat"
DESC1 = ("Renov'Pro Habitat est une entreprise de menuiserie installee a Amfreville-la-Mi-Voie, pres de Rouen, "
         "depuis 30 ans. Elle fabrique et pose fenetres, volets, portes d'entree, portes de garage, portails, stores et pergolas.")
DESC1 = DESC1.replace("installee", "installée").replace("a Amfreville", "à Amfreville").replace("pres de", "près de").replace("fenetres", "fenêtres").replace("fabrique et pose", "fabrique et pose")

SERVICES = [
 ("fenetres", "Fenêtres alu, bois et PVC", "Remplacement et pose de fenêtres à Rouen | Renov'Pro", "fenetre",
  "Pose et remplacement de fenêtres alu, bois et PVC sur mesure près de Rouen, en rénovation comme en neuf.",
  "Quel type de fenêtre choisir pour sa maison ?",
  "Le PVC, l'alu et le bois répondent à des besoins différents : isolation et budget pour le PVC, finesse des profils et durabilité pour l'alu, caractère et chaleur pour le bois. Un conseiller vous aide à choisir lors de la visite, avec un devis gratuit sous 48 h.",
  [("PVC", "Bon rapport isolation et budget, entretien réduit"), ("Alu", "Profils fins, grandes surfaces vitrées, longue durée de vie"), ("Bois", "Aspect chaleureux, adapté aux maisons de caractère")],
  [("Faut-il remplacer toutes les fenêtres en même temps ?", "Pas obligatoirement. On peut avancer pièce par pièce ou façade par façade. Lors de la visite, nous proposons un ordre de travaux logique et un devis détaillé."),
   ("Combien de temps pour obtenir un devis ?", "Le devis est gratuit et remis sous 48 h après la visite."),
   ("Fabriquez-vous sur mesure ?", "Oui, les fenêtres sont fabriquées sur mesure, en matériaux français, et posées par nos poseurs qualifiés."),
   ("Intervenez-vous en rénovation et en neuf ?", "Oui, dans les deux cas, dans un rayon d'environ 20 km autour de Rouen.")]),
 ("pose-fenetres", "Pose de fenêtres", "Pose de fenêtres à Rouen par des poseurs qualifiés", "fenetre",
  "Pose de fenêtres soignée par des poseurs qualifiés, du premier rendez-vous aux finitions.",
  "Pourquoi confier la pose à un professionnel ?",
  "Une bonne fenêtre mal posée perd ses performances. Nos 6 menuisiers vous accompagnent de la prise de mesures jusqu'aux finitions, pour une pose propre et durable.",
  [("Mesures", "Relevé précis sur place"), ("Pose", "Menuisiers qualifiés"), ("Finitions", "Joints, habillages, nettoyage du chantier")],
  [("Qui pose les fenêtres ?", "Nos propres poseurs qualifiés, présents du premier rendez-vous jusqu'aux finitions."),
   ("Y a-t-il un service après-vente ?", "Oui, un service après-vente réactif est assuré après la pose.")]),
 ("baies-vitrees", "Baies vitrées et portes-fenêtres", "Baies vitrées et portes-fenêtres sur mesure à Rouen", "fenetre",
  "Baies vitrées, portes-fenêtres et coulissants sur mesure pour apporter plus de lumière à votre intérieur.",
  "Comment bien choisir sa baie vitrée ?",
  "Dimensions, ouverture (coulissante ou à la française), matériau et vitrage dépendent de la pièce et de l'exposition. Nous prenons les mesures chez vous et vous remettons un devis gratuit.",
  [("Coulissante", "Gain de place, grande ouverture"), ("À la française", "Étanchéité et ouverture classique"), ("Sur mesure", "Dimensions adaptées à votre ouverture")],
  [("Une baie vitrée convient-elle en rénovation ?", "Oui, à condition que la structure le permette. Nous vérifions cela lors de la visite."),
   ("Quels matériaux proposez-vous ?", "Alu, bois et PVC selon votre projet.")]),
 ("verriere", "Verrières", "Verrières intérieures et cloisons vitrées à Rouen", "fenetre",
  "Verrières et cloisons vitrées pour structurer les pièces tout en laissant passer la lumière.",
  "À quoi sert une verrière intérieure ?",
  "Une verrière sépare deux espaces sans les couper de la lumière : cuisine ouverte, bureau, entrée. Nous la fabriquons sur mesure et la posons.",
  [("Cuisine / salon", "Sépare sans fermer"), ("Bureau", "Isole du bruit, garde la lumière"), ("Entrée", "Éclaire un couloir sombre")],
  [("Les verrières sont-elles sur mesure ?", "Oui, dimensions et finitions sont définies avec vous."),
   ("Peut-on choisir la couleur des profils ?", "Oui, plusieurs coloris sont possibles.")]),
 ("volets", "Volets battants et roulants", "Volets battants et roulants à Rouen | Pose et dépannage", "volets",
  "Volets battants et roulants sur mesure, pose et dépannage de volets près de Rouen.",
  "Volet battant ou volet roulant ?",
  "Le volet battant donne du cachet à la façade, le volet roulant simplifie le quotidien et renforce la sécurité. Nous posons les deux et dépannons les volets existants.",
  [("Battants", "Cachet, persiennes, tradition"), ("Roulants", "Confort, manœuvre simple, sécurité"), ("Dépannage", "Réparation de volets roulants")],
  [("Dépannez-vous des volets roulants ?", "Oui, nous intervenons pour le dépannage de volets. Appelez-nous au " + TEL + "."),
   ("Peut-on motoriser un volet existant ?", "À étudier sur place selon votre coffre. Appelez-nous ou demandez un devis gratuit.")]),
 ("portes-entree", "Portes d'entrée", "Portes d'entrée alu, bois, PVC à Rouen | Renov'Pro", "porte",
  "Portes d'entrée alu, bois ou PVC sur mesure, y compris portes blindées, fabriquées en France.",
  "Quelle porte d'entrée pour sécuriser et isoler ?",
  "Matériau, serrure et vitrage font la différence. Nous vous conseillons entre alu, bois et PVC, et proposons aussi des portes blindées.",
  [("Alu", "Design épuré, robuste"), ("Bois", "Chaleur et caractère"), ("PVC", "Budget maîtrisé, bonne isolation"), ("Blindée", "Sécurité renforcée")],
  [("Proposez-vous des portes blindées ?", "Oui, une page dédiée présente nos portes blindées."),
   ("La porte est-elle fabriquée en France ?", "Nos menuiseries sont fabriquées en France.")]),
 ("porte-garage", "Portes de garage", "Portes de garage enroulables et sectionnelles à Rouen", "garage",
  "Portes de garage enroulables et sur mesure, pose par des professionnels près de Rouen.",
  "Quelle porte de garage choisir ?",
  "Enroulable, sectionnelle, motorisée ou manuelle : le bon choix dépend de la place disponible et de l'usage. Nous établissons un devis gratuit sous 48 h.",
  [("Enroulable", "Gain de place à l'intérieur"), ("Sectionnelle", "Isolation et confort"), ("Motorisée", "Ouverture à distance")],
  [("Posez-vous aussi la motorisation ?", "Oui, nous posons les portes de garage et leur motorisation selon votre projet.")]),
 ("portails", "Portails, clôtures et portillons", "Portails alu, clôtures et portillons à Rouen | Renov'Pro", "portail",
  "Portails alu, bois ou PVC, clôtures et portillons sur mesure, avec motorisation possible.",
  "Portail coulissant ou battant ?",
  "Le coulissant se prête aux entrées étroites ou en pente, le battant au style classique. Nous fournissons et posons portails, clôtures et portillons assortis.",
  [("Coulissant", "Pas de débattement, motorisation facile"), ("Battant", "Aspect traditionnel"), ("Clôture / portillon", "Ensemble assorti")],
  [("Les portails peuvent-ils être motorisés ?", "Oui, avec moteur selon votre usage."),
   ("Posez-vous clôtures et portillons assortis ?", "Oui, pour un ensemble cohérent.")]),
 ("garde-corps", "Garde-corps", "Garde-corps sur mesure à Rouen | Renov'Pro Habitat", "fenetre",
  "Garde-corps sur mesure pour terrasses, balcons et escaliers.",
  "À quoi faire attention pour un garde-corps ?",
  "Hauteur, résistance et esthétique doivent respecter les règles en vigueur. Nous vous conseillons lors de la visite.",
  [("Terrasse", "Sécurité et vue dégagée"), ("Balcon", "Garde-corps sur mesure"), ("Escalier", "Rampe adaptée")],
  [("Les garde-corps sont-ils sur mesure ?", "Oui, adaptés à vos dimensions.")]),
 ("stores", "Stores et moustiquaires", "Stores bannes et moustiquaires à Rouen | Renov'Pro", "store",
  "Stores bannes, stores intérieurs et moustiquaires, posés par nos équipes près de Rouen.",
  "Quel store pour sa terrasse ?",
  "Le store banne protège du soleil sur la terrasse, la moustiquaire garde les fenêtres ouvertes sans insectes. Nous posons les deux.",
  [("Store banne", "Ombre sur la terrasse"), ("Moustiquaire", "Aération sans insectes")],
  [("Posez-vous les stores bannes ?", "Oui, fourniture et pose.")]),
 ("pergolas", "Pergolas et carports", "Pergolas et carports sur mesure à Rouen | Renov'Pro", "store",
  "Pergolas et carports sur mesure pour prolonger la maison et abriter la voiture.",
  "Pergola ou carport : que choisir ?",
  "La pergola prolonge la vie à l'extérieur, le carport abrite le véhicule. Les deux se dimensionnent sur mesure selon votre terrain.",
  [("Pergola", "Terrasse protégée"), ("Carport", "Abri voiture")],
  [("Les pergolas sont-elles sur mesure ?", "Oui, dimensionnées selon votre terrain et vos envies.")]),
]
COMMUNES = ["Bois-Guillaume", "Louviers", "Mont-Saint-Aignan", "Franqueville-Saint-Pierre", "Bonsecours", "Isneauville", "Le Mesnil-Esnard"]
def slug(s): return s.lower().replace("'", "").replace(" ", "-").replace("é", "e").replace("è", "e")
CS = {c: slug(c) for c in COMMUNES}
ROUEN_ZONES = ["Rouen"] + COMMUNES
e = html.escape

def nav(active=""):
    s = "".join(f'<a href="/{u}.html">{e(t)}</a>' for u, t, *_ in SERVICES[:0])
    items = [("/#services", "Services"), ("/zones.html", "Zones"), ("/#avis", "Avis"), ("/actualite.html", "Conseils"), ("/a-propos.html", "À propos"), ("/contact.html", "Contact")]
    return "".join(f'<a href="{u}">{t}</a>' for u, t in items)

NOIDX = '<meta name="robots" content="noindex,nofollow">' if os.environ.get("NOINDEX") else ""
def head(title, desc, path, schema=""):
    assert len(title) <= 62, (len(title), title)
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path}"><meta name="theme-color" content="#12324a">{NOIDX}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="{IMG['hero']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">{schema}</head><body>'''

def header():
    return f'''<div class="topbar"><div class="wrap"><span>{e(ADDR)}</span><span>Lun-Jeu 8h-12h / 14h-18h · Ven 8h-12h / 14h-17h</span><a href="tel:{TELH}">{TEL}</a></div></div>
<header class="hd"><div class="wrap hd-in"><a class="brand" href="/"><img src="{IMG['logo']}" alt="Logo {NAME}" width="120" height="40"></a>
<nav id="nav" class="nav">{nav()}<a class="btn btn-sm" href="/contact.html#devis">Devis gratuit</a></nav>
<button class="burger" aria-label="Menu" aria-expanded="false" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)"><span></span><span></span><span></span></button></div></header>'''

def quick_form(idp="q"):
    return f'''<form class="qf" action="/send.php" method="post"><h2>Devis gratuit en 1 minute</h2>
<input name="nom" placeholder="Nom" required autocomplete="name"><input name="tel" type="tel" placeholder="Téléphone" required autocomplete="tel">
<input name="email" type="email" placeholder="E-mail" autocomplete="email"><select name="projet" aria-label="Projet"><option>Fenêtres</option><option>Volets</option><option>Porte d'entrée</option><option>Porte de garage</option><option>Portail / clôture</option><option>Store / pergola</option><option>Autre</option></select>
<input class="hp" name="site" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn" type="submit">Demander mon devis gratuit</button>
<small>Réponse sous 48 h. Ou appelez le <a href="tel:{TELH}">{TEL}</a>.</small></form>'''

def faq_block(faqs):
    return '<section class="faq"><div class="wrap"><h2>Questions fréquentes</h2>' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</div></section>"

def footer():
    zl = "".join(f'<a href="/{CS[c]}.html">Menuiserie à {e(c)}</a>' for c in COMMUNES)
    sl = "".join(f'<a href="/{u}.html">{e(t)}</a>' for u, t, *_ in SERVICES)
    return f'''<footer class="ft"><div class="wrap grid4"><div><strong>{NAME}</strong><p>{e(ADDR)}</p><p><a href="tel:{TELH}">{TEL}</a></p><p>Lun-Jeu 8h-12h / 14h-18h<br>Ven 8h-12h / 14h-17h<br>Sam-Dim fermé</p></div>
<div><strong>Nos menuiseries</strong>{sl}</div><div><strong>Zone d'intervention</strong>{zl}</div><div><strong>L'entreprise</strong><a href="/a-propos.html">À propos</a><a href="/contact.html">Contact</a><a href="/avis.html">Avis clients</a><a href="/actualite.html">Conseils</a><a href="/mentions-legales.html">Mentions légales</a></div></div>
<div class="wrap copy">© {datetime.date.today().year} {NAME} · Membre du réseau L'Expert Fenêtre · Maquette de refonte Next Business</div></footer>
<div class="sticky"><a class="s-call" href="tel:{TELH}">Appeler</a><a class="s-dev" href="/contact.html#devis">Devis gratuit</a></div>
<script src="/assets/app.js" defer></script></body></html>'''

LB = {"@context": "https://schema.org", "@type": ["HomeAndConstructionBusiness", "LocalBusiness"], "@id": BASE + "/#entreprise",
      "name": NAME, "url": BASE, "telephone": "+33 2 35 52 01 00", "image": IMG["hero"], "logo": IMG["logo"],
      "description": DESC1, "foundingDate": "1996",
      "address": {"@type": "PostalAddress", "streetAddress": "177 route de Paris", "addressLocality": "Amfreville-la-Mi-Voie", "postalCode": "76920", "addressRegion": "Seine-Maritime", "addressCountry": "FR"},
      "geo": {"@type": "GeoCoordinates", "latitude": 49.422258, "longitude": 1.115094},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "18:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "17:00"}],
      "areaServed": [{"@type": "City", "name": c} for c in ROUEN_ZONES],
      "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "Qualibat RGE"}],
      "memberOf": {"@type": "Organization", "name": "L'Expert Fenêtre"},
      "sameAs": []}
def ld(*objs): return "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in objs)
def faq_ld(faqs): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
def bc_ld(items): return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

REVIEW = '<div class="rv"><div class="stars">★★★★★</div><p>« Satisfaite du produit et de l\'installation faite avec sérieusement et efficacement. »</p><b>Betty G.</b> <span>Avis Google · 5/5</span></div>'
GMAPS = "https://www.google.com/maps/search/?api=1&query=Renov%27Pro+Habitat+Amfreville-la-Mi-Voie"
def reviews_block():
    return f'''<section id="avis" class="sec alt"><div class="wrap"><h2>Ce que disent nos clients</h2><div class="rvs">{REVIEW}</div>
<p class="center"><a class="btn btn-o" href="{GMAPS}" rel="noopener" target="_blank">Voir tous les avis Google</a></p></div></section>'''
STEPS = [("1. Premier contact", "Vous nous appelez ou remplissez le formulaire."), ("2. Visite et mesures", "Nous venons chez vous relever les mesures et vous conseiller."), ("3. Devis gratuit sous 48 h", "Un devis clair, sans engagement."), ("4. Fabrication et pose", "Menuiseries fabriquées en France, posées par nos poseurs qualifiés."), ("5. Finitions et SAV", "Finitions soignées et service après-vente réactif.")]
def steps_block():
    return '<section class="sec"><div class="wrap"><h2>Comment ça se passe</h2><ol class="steps">' + "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in STEPS) + "</ol></div></section>"
def trust_bar():
    return '<div class="trust"><div class="wrap"><span>30 ans d\'expérience</span><span>6 menuisiers</span><span>Qualibat RGE</span><span>Fabrication française</span><span>Devis sous 48 h</span></div></div>'
def cards(items):
    return '<div class="cards">' + "".join(f'<a class="card" href="/{u}.html"><img loading="lazy" src="{IMG[im]}" alt="{e(t)} à Rouen" width="560" height="373"><h3>{e(t)}</h3><span>Découvrir</span></a>' for u, t, _, im, *_ in items) + "</div>"
def write(path, content):
    p = OUT + path
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

HOME_FAQ = [("Où se trouve Renov'Pro Habitat ?", f"{ADDR}, près de Rouen. Nous intervenons dans un rayon d'environ 20 km autour de Rouen."),
            ("Quels travaux de menuiserie réalisez-vous ?", "Fenêtres, baies vitrées, verrières, volets, portes d'entrée, portes de garage, portails, clôtures, garde-corps, stores, moustiquaires, pergolas et carports."),
            ("Le devis est-il gratuit ?", "Oui, le devis est gratuit et remis sous 48 h."),
            ("Êtes-vous certifiés RGE ?", "Oui, Renov'Pro Habitat est certifiée Qualibat RGE et membre du réseau L'Expert Fenêtre."),
            ("Dépannez-vous les volets roulants ?", f"Oui, nous dépannons les volets. Appelez le {TEL}.")]

# ---------- Accueil
t = "Menuisier à Rouen : fenêtres, volets, portes | Renov'Pro"
body = head(t, "Menuisier à Rouen depuis 30 ans : fenêtres, volets, portes, portails sur mesure, pose par nos poseurs. Devis gratuit sous 48 h.", "/", ld(LB, faq_ld(HOME_FAQ))) + header()
body += f'''<section class="hero" style="background-image:linear-gradient(90deg,rgba(18,50,74,.92),rgba(18,50,74,.55)),url({IMG['hero']})"><div class="wrap hero-in"><div><p class="eyebrow">Amfreville-la-Mi-Voie · Rouen et alentours</p>
<h1>Menuisier à Rouen : fenêtres, volets et portes sur mesure</h1><p class="lead">Une entreprise installée depuis 30 ans. Fabrication française, pose par nos poseurs qualifiés, devis gratuit sous 48 h.</p>
<div class="badges"><span>Qualibat RGE</span><span>L'Expert Fenêtre</span><span>5/5 Avis Google</span></div>
<p><a class="btn" href="/contact.html#devis">Demander un devis gratuit</a> <a class="btn btn-o" href="tel:{TELH}">Appeler {TEL}</a></p></div>{quick_form()}</div></section>'''
body += trust_bar()
body += f'<section id="services" class="sec"><div class="wrap"><h2>Nos menuiseries et fermetures</h2><p class="sub">Fenêtres, volets, portes, portails, stores et pergolas, fabriqués en France et posés par nos équipes.</p>{cards(SERVICES)}</div></section>'
body += f'<section class="cta"><div class="wrap"><h2>Un projet de menuiserie ?</h2><p>Parlez-nous de votre projet, nous revenons vers vous sous 48 h avec un devis gratuit.</p><a class="btn" href="/contact.html#devis">Demander un devis gratuit</a> <a class="btn btn-o light" href="tel:{TELH}">Appeler maintenant</a></div></section>'
body += f'''<section class="sec"><div class="wrap two"><div><h2>Une entreprise de menuiserie installée depuis 30 ans</h2><p>{e(DESC1)}</p><p>L'équipe compte 6 menuisiers présents du premier rendez-vous jusqu'aux finitions. L'entreprise est certifiée Qualibat RGE et membre du réseau L'Expert Fenêtre.</p>
<ul class="chk"><li>Fabrication française</li><li>Pose par des poseurs qualifiés</li><li>Devis gratuit sous 48 h</li><li>Service après-vente réactif</li></ul></div><img loading="lazy" src="{IMG['fenetre']}" alt="Fenêtre PVC posée dans un salon" width="840" height="560"></div></section>'''
body += reviews_block() + steps_block()
body += '<section class="sec alt"><div class="wrap"><h2>Zone d\'intervention autour de Rouen</h2><div class="chips">' + "".join(f'<a href="/{CS[c]}.html">{e(c)}</a>' for c in COMMUNES) + '<span>Rouen</span></div></div></section>'
body += faq_block(HOME_FAQ) + footer()
write("/index.html", body)

# ---------- Services
for u, tt, title, im, d, q, ans, opts, faqs in SERVICES:
    path = f"/{u}.html"
    b = head(title, d, path, ld(LB, faq_ld(faqs), bc_ld([("Accueil", "/"), (tt, path)]))) + header()
    b += f'<section class="phero"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › {e(tt)}</nav><h1>{e(tt)} à Rouen</h1><p class="lead">{e(d)}</p><a class="btn" href="/contact.html#devis">Devis gratuit</a> <a class="btn btn-o" href="tel:{TELH}">{TEL}</a></div></section>'
    b += f'<section class="sec"><div class="wrap two"><div><h2>{e(q)}</h2><p><strong>{e(ans)}</strong></p>'
    b += '<table class="tb"><tr><th>Option</th><th>À retenir</th></tr>' + "".join(f"<tr><td>{e(a)}</td><td>{e(c)}</td></tr>" for a, c in opts) + "</table></div>"
    b += f'<img loading="lazy" src="{IMG[im]}" alt="{e(tt)} posé(e) par Renov\'Pro Habitat près de Rouen" width="840" height="560"></div></section>'
    b += trust_bar() + steps_block() + reviews_block()
    b += '<section class="sec"><div class="wrap"><h2>Où intervenons-nous ?</h2><div class="chips">' + "".join(f'<a href="/{CS[c]}.html">{e(tt)} à {e(c)}</a>' for c in COMMUNES[:4]) + "</div></div></section>"
    b += faq_block(faqs) + footer()
    write(path, b)

# ---------- Communes
COM_FAQ = lambda c: [(f"Intervenez-vous à {c} ?", f"Oui. Notre atelier est à Amfreville-la-Mi-Voie et nous intervenons à {c} et dans un rayon d'environ 20 km autour de Rouen."),
                      (f"Le devis est-il gratuit à {c} ?", "Oui, la visite et le devis sont gratuits, remis sous 48 h."),
                      (f"Quelles menuiseries posez-vous à {c} ?", "Fenêtres, volets, portes d'entrée, portes de garage, portails, stores et pergolas.")]
for c in COMMUNES:
    path = f"/{CS[c]}.html"
    title = f"Menuisier à {c} : fenêtres, volets, portes | Renov'Pro"
    if len(title) > 62: title = f"Menuisier à {c} : fenêtres et volets | Renov'Pro"
    if len(title) > 62: title = f"Menuisier à {c} | Renov'Pro Habitat"
    f = COM_FAQ(c)
    b = head(title, f"Menuisier à {c}, entreprise installée près de Rouen depuis 30 ans. Fenêtres, volets, portes sur mesure. Devis gratuit sous 48 h.", path, ld(LB, faq_ld(f), bc_ld([("Accueil", "/"), ("Zones", "/zones.html"), (c, path)]))) + header()
    b += f'<section class="phero"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › <a href="/zones.html">Zones</a> › {e(c)}</nav><h1>Menuisier à {e(c)}</h1><p class="lead">Renov\'Pro Habitat fabrique et pose vos menuiseries à {e(c)} : fenêtres, volets, portes d\'entrée, portes de garage, portails.</p><a class="btn" href="/contact.html#devis">Devis gratuit</a> <a class="btn btn-o" href="tel:{TELH}">{TEL}</a></div></section>'
    b += f'<section class="sec"><div class="wrap two"><div><h2>Votre menuisier près de {e(c)}</h2><p><strong>Renov\'Pro Habitat intervient à {e(c)} depuis son atelier d\'Amfreville-la-Mi-Voie, avec 30 ans d\'expérience.</strong></p><table class="tb"><tr><th>Repère</th><th>Information</th></tr><tr><td>Zone</td><td>{e(c)} et environ 20 km autour de Rouen</td></tr><tr><td>Devis</td><td>Gratuit, sous 48 h</td></tr><tr><td>Fabrication</td><td>Française</td></tr><tr><td>Label</td><td>Qualibat RGE</td></tr></table></div><img loading="lazy" src="{IMG['volets']}" alt="Volets battants posés près de {e(c)}" width="840" height="560"></div></section>'
    b += f'<section class="sec alt"><div class="wrap"><h2>Nos menuiseries à {e(c)}</h2>{cards(SERVICES[:6])}</div></section>' + reviews_block() + faq_block(f) + footer()
    write(path, b)

# ---------- Pages utilitaires
def simple(path, title, desc, h1, inner, extra=""):
    b = head(title, desc, path, ld(LB, extra) if extra else ld(LB)) + header() + f'<section class="phero"><div class="wrap"><h1>{h1}</h1></div></section><section class="sec"><div class="wrap">{inner}</div></section>' + footer()
    write(path, b)
simple("/contact.html", "Contact et devis gratuit | Renov'Pro Habitat Rouen", "Contactez Renov'Pro Habitat à Amfreville-la-Mi-Voie : devis gratuit sous 48 h pour vos fenêtres, volets et portes.", "Contact et devis gratuit",
       f'<div class="two"><div id="devis">{quick_form()}</div><div><h2>Nous trouver</h2><p>{e(ADDR)}</p><p><a class="btn" href="tel:{TELH}">{TEL}</a></p><p>Lun-Jeu 8h-12h / 14h-18h<br>Ven 8h-12h / 14h-17h<br>Sam-Dim fermé</p></div></div>')
simple("/a-propos.html", "À propos : menuisier à Rouen depuis 30 ans | Renov'Pro", "Entreprise de menuiserie familiale installée depuis 30 ans à Amfreville-la-Mi-Voie, 6 menuisiers, Qualibat RGE.", "Menuisier à Rouen depuis 30 ans",
       "<p>Entreprise familiale de menuiserie, active depuis 30 ans à Amfreville-la-Mi-Voie, près de Rouen. 6 menuisiers vous accompagnent du premier rendez-vous jusqu'aux finitions.</p><p>Certification Qualibat RGE. Membre du réseau L'Expert Fenêtre. Menuiseries fabriquées en France. [À COMPLÉTER : nom du gérant, SIRET, photo de l'équipe]</p>")
simple("/avis.html", "Avis clients Renov'Pro Habitat | Menuisier Rouen", "Avis des clients de Renov'Pro Habitat après la pose de leurs menuiseries.", "Avis de nos clients", f'<div class="rvs">{REVIEW}</div><p class="center"><a class="btn" href="{GMAPS}" target="_blank" rel="noopener">Voir tous les avis Google</a></p>')
simple("/zones.html", "Zones d'intervention autour de Rouen | Renov'Pro Habitat", "Menuiserie à Rouen, Bois-Guillaume, Mont-Saint-Aignan, Louviers, Bonsecours, Isneauville, Franqueville et Le Mesnil-Esnard.", "Zones d'intervention", '<div class="chips big">' + "".join(f'<a href="/{CS[c]}.html">Menuiserie à {e(c)}</a>' for c in COMMUNES) + "</div>")
simple("/actualite.html", "Conseils menuiserie à Rouen | Renov'Pro Habitat", "Conseils et actualités menuiserie : fenêtres, volets, portes. Articles à venir.", "Conseils menuiserie", "<p>Articles à venir : choisir ses fenêtres, volet battant ou roulant, aides à la rénovation. [Contenu à rédiger, voir le calendrier éditorial du rapport]</p>")
simple("/mentions-legales.html", "Mentions légales | Renov'Pro Habitat", "Mentions légales du site Renov'Pro Habitat.", "Mentions légales", f"<p>{NAME}, {e(ADDR)}. [À COMPLÉTER : forme juridique, SIRET, directeur de la publication, hébergeur]</p>")

# ---------- assets
css = open(os.path.join(HERE, "styles.css"), encoding="utf-8").read()
write("/assets/styles.css", css)
write("/assets/app.js", open(os.path.join(HERE, "app.js"), encoding="utf-8").read())
urls = ["/"] + [f"/{u}.html" for u, *_ in SERVICES] + [f"/{CS[c]}.html" for c in COMMUNES] + ["/contact.html", "/a-propos.html", "/avis.html", "/zones.html", "/actualite.html"]
today = datetime.date.today().isoformat()
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>")
write("/robots.txt", ("User-agent: *\nDisallow: /\n" if os.environ.get("NOINDEX") else "User-agent: *\nAllow: /\n") + f"\nSitemap: {BASE}/sitemap.xml\n")
write("/llms.txt", f"# {NAME}\n> Entreprise de menuiserie à Amfreville-la-Mi-Voie, près de Rouen, depuis 30 ans. Fenêtres, volets, portes d'entrée, portes de garage, portails, stores, pergolas. Qualibat RGE, réseau L'Expert Fenêtre.\n\nAdresse : {ADDR}\nTéléphone : {TEL}\nHoraires : lun-jeu 8h-12h / 14h-18h, ven 8h-12h / 14h-17h\n\n## Pages\n" + "\n".join(f"- {BASE}{u}" for u in urls) + "\n")
write("/send.php", '<?php\n// Formulaire de devis. A COMPLETER : adresse de reception du client.\n$to = "A-COMPLETER@exemple.fr";\nif ($_SERVER["REQUEST_METHOD"] !== "POST" || !empty($_POST["site"])) { http_response_code(204); exit; }\n$f = fn($k) => trim(strip_tags($_POST[$k] ?? ""));\n$body = "Nom: ".$f("nom")."\\nTel: ".$f("tel")."\\nEmail: ".$f("email")."\\nProjet: ".$f("projet");\n$ok = mail($to, "Demande de devis (site)", $body, "From: no-reply@renovprohabitat.com");\nheader("Location: /contact.html?" . ($ok ? "merci=1" : "erreur=1"));\n')
print(len(urls), "pages")
