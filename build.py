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
    "hero": "/assets/showroom.jpg",
    "fenetre": CDN + "ambiance+fene-tres+pvc+fullsun+bouvet-835w.jpg",
    "volets": CDN + "pexels-photo-17373417-835w.jpeg",
    "porte": CDN + "alamo-securite-ambiance-decayeux-556w.jpg",
    "garage": CDN + "balise-image-lef-portes-garage-enroulables-556w.jpg",
    "portail": CDN + "apjs-ricateau-portail-alu-gypass-moteur-somfy-556w.jpg",
    "store": CDN + "balise-image-lef-villeneuve-loubet-store-banne.jpg-835w.JPG",
    "logo": CDN + "t%C3%A9l%C3%A9chargement-238w.png",
    "pergola": CDN + "AdobeStock_118001684-835w.jpeg",
    "vehicule": CDN + "vehicule-expert-fenetre-3x-842x708-492h.png",
    "equipe": CDN + "20230317_095330-960h.jpg",
    "fenetres2": CDN + "Ambiance+Somalu+alu+2-1166h.jpg",
    "catalogue": CDN + "1200x1200-page-d-accueil-421x421-e46e7f1b-397w.png",
    "volets2": CDN + "AdobeStock_377126946-960h.jpeg",
}
GALERIE = [("1-719w.jpg", "Véranda sur mesure près de Rouen"), ("35123463_672686686400832_6142524268094685184_o+%281%29-768w.jpg", "Pergola posée près de Rouen"), ("actipose-carport-alu-skylux-crehen-768w.jpg", "Carport aluminium"), ("actipose-garde-corps-inox-st-cast-le-guildo-768w.jpg", "Garde-corps inox"), ("actipose-portillon-alu-maine-clo-ture-beaussais-sur-mer-786w.jpg", "Portillon aluminium")]
PARTENAIRES = ["t%C3%A9l%C3%A9chargement-1b990a01-264w.png", "37ae6fb698f14bac9d9c4f178ec5cc01-1920w.jpg", "logo-Picard-Serrures-1920w.jpg", "images-1920w.png", "images+%286%29-1920w.png", "images+%285%29-1920w.png", "images+%284%29-1920w.png", "-+BSO+-+FLO-719w.jpg"]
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
    items = [("/fenetres.html", "Fenêtres"), ("/portes-entree.html", "Portes"), ("/volets.html", "Volets"), ("/portails.html", "Portails"), ("/pergolas.html", "Pergolas"), ("/#realisations", "Réalisations"), ("/a-propos.html", "À propos")]
    return "".join(f'<a href="{u}">{t}</a>' for u, t in items)

NOIDX = '<meta name="robots" content="noindex,nofollow">' if os.environ.get("NOINDEX") else ""
def head(title, desc, path, schema=""):
    assert len(title) <= 62, (len(title), title)
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path}"><meta name="theme-color" content="#123B63">{NOIDX}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}{IMG['hero']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">{schema}</head><body>'''

def header():
    return f'''<header class="hd"><div class="wrap hd-in"><a class="brand" href="/"><img src="{IMG['logo']}" alt="Logo {NAME}, l'Expert Fenêtre" width="125" height="76"></a>
<nav id="nav" class="nav" aria-label="Navigation principale">{nav()}<a class="tel" href="tel:{TELH}" data-ev="tel">{TEL}</a><a class="btn btn-sm" href="/contact.html#devis" data-ev="devis">Demander un devis</a></nav>
<button class="burger" aria-label="Menu" aria-expanded="false" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)"><span></span><span></span><span></span></button></div></header>'''

PRESTA = "".join(f"<option>{o}</option>" for o in ["Fenêtres", "Volets", "Porte d'entrée", "Porte de garage", "Portail / clôture", "Store / moustiquaire", "Pergola / carport", "Autre"])
def _fields(msg=False):
    return (f'<label>Prestation<select name="prestation" required>{PRESTA}</select></label>'
     '<div class="row"><label>Type de projet<select name="projet" required><option>Rénovation</option><option>Construction neuve</option></select></label><label>Code postal<input name="cp" inputmode="numeric" pattern="[0-9]{5}" maxlength="5" placeholder="76000" required autocomplete="postal-code"></label></div>'
     '<div class="row"><label>Nom<input name="nom" required autocomplete="name"></label><label>Téléphone<input name="tel" type="tel" pattern="[0-9 +().-]{9,}" required autocomplete="tel"></label></div>'
     '<label>E-mail (facultatif)<input name="email" type="email" autocomplete="email"></label>'
     + ('<label>Votre projet (facultatif)<textarea name="message" rows="3"></textarea></label>' if msg else ""))
def quick_form(idp="q"):
    return f'''<form class="qf" action="/send.php" method="post" data-ev="submit"><h2>Devis gratuit sous 48 h</h2>{_fields()}
<input class="hp" name="site" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn" type="submit">Être rappelé gratuitement</button>
<small>Ou appelez le <a href="tel:{TELH}">{TEL}</a></small></form>'''
def contact_form():
    return f'''<form class="qf flat" action="/send.php" method="post" data-ev="submit"><h2>Contactez-nous</h2>{_fields(True)}
<input class="hp" name="site" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn" type="submit">Envoyer ma demande</button>
<small>Réponse sous 48 h. Ou appelez le <a href="tel:{TELH}">{TEL}</a>.</small></form>'''

def faq_block(faqs):
    return '<section class="faq"><div class="wrap"><h2>Questions fréquentes</h2>' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</div></section>"

def footer():
    zl = "".join(f'<a href="/{slug2(c)}.html">Menuisier à {e(c)}</a>' for c in ["Bois-Guillaume", "Mont-Saint-Aignan", "Le Mesnil-Esnard", "Bonsecours", "Sotteville-lès-Rouen", "Le Grand-Quevilly", "Elbeuf", "Louviers", "Val-de-Reuil", "Les Andelys"]) + '<a href="/zones.html">Toutes nos zones</a>'
    sl = "".join(f'<a href="/{u}.html">{e(t)}</a>' for u, t, *_ in SERVICES) + '<a href="/reparation-volets-roulants.html">Dépannage volets</a>'
    return f'''<footer class="ft"><div class="wrap grid4"><div><span class="logo-chip"><img src="{IMG['logo']}" alt="{NAME}, l'Expert Fenêtre" width="140" height="85" loading="lazy"></span><p>{e(ADDR)}</p><p><a href="tel:{TELH}" data-ev="tel">{TEL}</a></p><p>Lun-Jeu 8h-12h / 14h-18h<br>Ven 8h-12h / 14h-17h<br>Sam-Dim fermé</p></div>
<div><strong>Nos menuiseries</strong>{sl}</div><div><strong>Zone d'intervention</strong>{zl}</div><div><strong>L'entreprise</strong><a href="/a-propos.html">À propos</a><a href="/contact.html">Contact</a><a href="/avis.html">Avis clients</a><a href="/actualite.html">Conseils</a><a href="/mentions-legales.html">Mentions légales</a></div></div>
<div class="wrap copy">© {datetime.date.today().year} {NAME} · Membre du réseau L'Expert Fenêtre · Maquette de refonte Next Business</div></footer>
<div class="sticky"><a class="s-call" href="tel:{TELH}" data-ev="tel">Appeler</a><a class="s-dev" href="/contact.html#devis" data-ev="devis">Devis gratuit</a></div>
<script src="/assets/app.js" defer></script></body></html>'''

LB = {"@context": "https://schema.org", "@type": ["HomeAndConstructionBusiness", "LocalBusiness"], "@id": BASE + "/#entreprise",
      "name": NAME, "url": BASE, "telephone": "+33 2 35 52 01 00", "image": BASE + IMG["hero"], "logo": IMG["logo"],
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

REVIEW = '<div class="rv"><div class="stars">★★★★★</div><p>« Entreprise très sérieuse. »</p><b>Axel G.</b> <span>Avis Google · 5/5 · décembre 2026</span></div><div class="rv"><div class="stars">★★★★★</div><p>« Satisfaite du produit et de l\'installation faite avec sérieusement et efficacement. »</p><b>Betty G.</b> <span>Avis Google · 5/5</span></div>'
GMAPS = "https://www.google.com/maps/search/?api=1&query=Renov%27Pro+Habitat+Amfreville-la-Mi-Voie"
def reviews_block():
    return f'''<section id="avis" class="sec alt"><div class="wrap"><h2>Ce que disent nos clients</h2><p class="center"><a class="rate dark" href="{GMAPS}" target="_blank" rel="noopener"><span class="stars">★★★★★</span> 4,2/5 sur 49 avis Google</a></p><div class="rvs">{REVIEW}</div>
<p class="center"><a class="btn btn-o" href="{GMAPS}" rel="noopener" target="_blank">Voir tous les avis Google</a></p></div></section>'''
STEPS = [("Premier contact", "Vous nous appelez ou remplissez le formulaire."), ("Visite et mesures", "Nous venons chez vous relever les mesures et vous conseiller."), ("Devis gratuit sous 48 h", "Un devis clair, sans engagement."), ("Fabrication et pose", "Menuiseries fabriquées en France, posées par nos poseurs qualifiés."), ("Finitions et SAV", "Finitions soignées et service après-vente réactif.")]
def steps_block():
    return '<section class="sec"><div class="wrap"><h2>Comment ça se passe</h2><ol class="steps">' + "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in STEPS) + "</ol></div></section>"
ICO = {'award': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="20" r="13"/><path d="M17 20l5 5 9-10"/><path d="M16 31l-3 13 11-6 11 6-3-13"/></svg>', 'users': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="14" r="6"/><circle cx="10" cy="20" r="5"/><circle cx="38" cy="20" r="5"/><path d="M13 42v-6a11 11 0 0 1 22 0v6M2 40v-4a8 8 0 0 1 8-8M46 40v-4a8 8 0 0 0-8-8"/></svg>', 'shield': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M24 4l16 6v12c0 10-7 17-16 22C15 39 8 32 8 22V10z"/><path d="M16 24l6 6 11-12"/></svg>', 'timer': '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="28" r="15"/><path d="M24 28V19M19 4h10M24 4v6"/></svg>'}
def trust_bar():
    its = [("award", "Depuis 30 ans", "à vos côtés"), ("users", "6 menuisiers", "du rendez-vous à la pose"), ("shield", "Qualibat RGE", "pour vos travaux"), ("timer", "Devis sous 48 h", "rapide et gratuit")]
    return '<section class="trust" aria-label="Nos engagements"><div class="wrap">' + "".join(f'<div class="it">{ICO[i]}<div><b>{a}</b><span>{b}</span></div></div>' for i, a, b in its) + '</div></section>'
def cards(items, bento=False):
    out = ""
    for k, (u, t, _, im, *_r) in enumerate(items):
        wide = " wide" if bento and k in (0, 7) else ""
        out += f'<a class="card{wide}" href="/{u}.html"><img loading="lazy" src="{IMG[im]}" alt="{e(t)} à Rouen" width="560" height="373"><div class="card-t"><h3>{e(t)}</h3><span class="arrow" aria-hidden="true">Découvrir</span></div></a>'
    return '<div class="cards' + (" bento" if bento else "") + '">' + out + "</div>"
def write(path, content):
    p = OUT + path
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

HOME_FAQ = [("Où se trouve Renov'Pro Habitat ?", f"{ADDR}, près de Rouen. Nous intervenons dans un rayon d'environ 20 km autour de Rouen."),
            ("Quels travaux de menuiserie réalisez-vous ?", "Fenêtres, baies vitrées, verrières, volets, portes d'entrée, portes de garage, portails, clôtures, garde-corps, stores, moustiquaires, pergolas et carports."),
            ("Le devis est-il gratuit ?", "Oui, le devis est gratuit et remis sous 48 h."),
            ("Êtes-vous certifiés RGE ?", "Oui, Renov'Pro Habitat est certifiée Qualibat RGE et membre du réseau L'Expert Fenêtre."),
            ("Dépannez-vous les volets roulants ?", f"Oui, nous dépannons les volets. Appelez le {TEL}.")]

exec(open(os.path.join(HERE, "local.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "extra.py"), encoding="utf-8").read())
# ---------- Accueil
t = "Menuisier à Rouen : fenêtres, volets, portes | Renov'Pro"
RATING = f'<a class="rate" href="{GMAPS}" target="_blank" rel="noopener"><span class="stars">★★★★★</span> 4,2/5 sur 49 avis Google</a>'
body = head(t, "Menuisier à Rouen depuis 30 ans : fenêtres, volets, portes, portails sur mesure, pose par nos poseurs. Devis gratuit sous 48 h.", "/", ld(LB, faq_ld(HOME_FAQ))) + header()
body += f'''<section class="hero"><div class="hero-img" style="background-image:url({IMG['hero']})" role="img" aria-label="Showroom Renov'Pro Habitat, l'Expert Fenêtre, à Amfreville-la-Mi-Voie"></div><div class="hero-chip c1"><b>4,2/5</b> 49 avis Google</div><div class="hero-chip c2"><b>Qualibat RGE</b> depuis 30 ans</div><div class="wrap hero-in"><div class="hero-tx">
<h1>Des menuiseries sur mesure. <em>Une pose qui fait la différence.</em></h1><p class="lead">Fenêtres, portes et fermetures autour de Rouen. Un accompagnement personnalisé de votre projet jusqu'à la pose.</p>
<p class="cta-row"><a class="btn" href="/contact.html#devis" data-ev="devis">Demander un devis gratuit</a> <a class="btn btn-o" href="#realisations">Découvrir nos réalisations</a> <a class="btn btn-o call-big" href="tel:{TELH}" data-ev="tel">Appeler le {TEL}</a></p>{RATING}
<div class="hero-form">{quick_form()}</div></div></div></section>'''
body += trust_bar()
CARDS7 = [("fenetres", "Fenêtres en bois, alu ou PVC", "fenetre"), ("volets", "Volets battants ou roulants", "volets"), ("portes-entree", "Portes d'entrée", "porte"), ("porte-garage", "Portes de garage", "garage"), ("portails", "Portails, clôtures et portillons", "portail"), ("stores", "Stores et moustiquaires", "store"), ("pergolas", "Pergolas et carports", "pergola")]
body += '<section id="services" class="sec"><div class="wrap"><span class="kick">Nos prestations</span><h2>Notre expertise en menuiseries et fermetures extérieures</h2><div class="cards">' + "".join(f'<a class="card" href="/{u}.html"><img loading="lazy" src="{IMG[im]}" alt="{e(t_)} à Rouen" width="560" height="373"><div class="card-t"><h3>{e(t_)}</h3><span class="arrow">Découvrir</span></div></a>' for u, t_, im in CARDS7) + '</div></div></section>'
body += f'''<section class="sec dark"><div class="wrap two"><div><span class="kick">Pourquoi nous</span><h2>Nos atouts</h2><p>Des menuiseries intérieures et extérieures avec un excellent rapport qualité/prix.</p>
<div class="atouts"><div><b>Depuis 30 ans</b></div><div><b>Réactivité</b></div><div><b>Matériaux français</b></div><div><b>Qualité supérieure</b></div></div><p><strong>Devis sous 48 h et service après-vente réactif.</strong></p></div><img loading="lazy" src="{IMG['equipe']}" alt="Équipe Renov'Pro Habitat" width="840" height="560"></div></section>'''
body += f'''<section class="sec"><div class="wrap"><h2>Notre entreprise de menuiserie certifiée pour fenêtres, volets et portes d'entrée</h2><p>{e(DESC1)} Membre du réseau L'Expert Fenêtre et certifiée Qualibat RGE, l'entreprise compte 6 menuisiers présents du premier rendez-vous jusqu'aux finitions.</p>
<div class="partners">{"".join(f'<img loading="lazy" src="{CDN}{p_}" alt="Logo partenaire fabricant" height="48">' for p_ in PARTENAIRES)}</div></div></section>'''
body += '<section id="realisations" class="sec alt"><div class="wrap"><h2>Découvrez nos produits en images pour vos projets d\'aménagement</h2><div class="gal">' + "".join(f'<img loading="lazy" src="{CDN}{g}" alt="{e(a_)}" width="400" height="300">' for g, a_ in GALERIE) + '</div></div></section>'
body += f'''<section class="sec"><div class="wrap two"><div><h2>Fenêtres, baies vitrées et verrières sur mesure à Rouen</h2><p>Double ou triple vitrage, portes-fenêtres, baies vitrées et verrières : nous fabriquons et posons des fenêtres en PVC, aluminium ou bois adaptées à votre maison, avec une isolation thermique et phonique performante.</p><p><a class="btn" href="/fenetres.html">Installez vos fenêtres</a></p></div><img loading="lazy" src="{IMG['fenetres2']}" alt="Fenêtres aluminium sur mesure à Rouen" width="840" height="560"></div></section>'''
body += f'''<section class="sec alt"><div class="wrap two"><a href="https://www.lexpertfenetre.fr" target="_blank" rel="noopener"><img loading="lazy" src="{IMG['catalogue']}" alt="Catalogue L'Expert Fenêtre" width="420" height="420"></a><div><h2>Besoin d'inspiration pour votre projet d'aménagement ?</h2><p>Consultez le catalogue du réseau L'Expert Fenêtre pour choisir vos menuiseries.</p><p><a class="btn btn-o" href="https://www.lexpertfenetre.fr" target="_blank" rel="noopener">Consulter le catalogue</a></p></div></div></section>'''
body += f'''<section class="sec"><div class="wrap two"><img loading="lazy" src="{IMG['volets2']}" alt="Volets battants et roulants à Rouen" width="840" height="560"><div><h2>Nos volets battants et roulants</h2><p>Confort, sécurité et esthétique : volets battants ou roulants, neufs ou en remplacement, à Rouen, Bois-Guillaume, Mont-Saint-Aignan et Le Mesnil-Esnard. Nous dépannons aussi vos volets.</p><p><a class="btn" href="/volets.html">Changez vos volets</a></p></div></div></section>'''
body += '<section class="sec"><div class="wrap"><h2>Zone d\'intervention autour de Rouen</h2><div class="chips">' + "".join(f'<a href="/{CS[c]}.html">Menuisier à {e(c)}</a>' for c in COMMUNES) + '<span>Rouen</span></div></div></section>'
body += f'<section id="contact" class="sec alt"><div class="wrap two"><div><h2>Un projet de menuiserie à Rouen ?</h2><p>Remplissez le formulaire, nous vous rappelons sous 48 h avec un devis gratuit. Pour une urgence ou un dépannage de volet, appelez directement.</p><p><a class="btn call-big" href="tel:{TELH}">Appeler le {TEL}</a></p><p>{e(ADDR)}<br>Lun-Jeu 8h-12h / 14h-18h, Ven 8h-12h / 14h-17h</p></div>{contact_form()}</div></section>'
body += depannage_band() + faq_block(HOME_FAQ) + reviews_block() + cta_band('Parlons de votre projet') + footer()
write("/index.html", body)

# ---------- Services
for u, tt, title, im, d, q, ans, opts, faqs in SERVICES:
    path = f"/{u}.html"
    b = head(title, d, path, ld(LB, faq_ld(faqs), bc_ld([("Accueil", "/"), (tt, path)]))) + header()
    b += f'<section class="phero" style="--bg:url({IMG[im]})"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › {e(tt)}</nav><h1>{e(tt)} à Rouen</h1><p class="lead">{e(d)}</p><a class="btn" href="/contact.html#devis">Devis gratuit</a> <a class="btn btn-o" href="tel:{TELH}">{TEL}</a></div></section>'
    b += f'<section class="sec"><div class="wrap two"><div><h2>{e(q)}</h2><p><strong>{e(ans)}</strong></p>'
    b += '<table class="tb"><tr><th>Option</th><th>À retenir</th></tr>' + "".join(f"<tr><td>{e(a)}</td><td>{e(c)}</td></tr>" for a, c in opts) + "</table></div>"
    b += f'<img loading="lazy" src="{IMG[im]}" alt="{e(tt)} posé(e) par Renov\'Pro Habitat près de Rouen" width="840" height="560"></div></section>'
    b += trust_bar() + sub_block(u) + steps_block() + (depannage_band() if u == 'volets' else '')
    b += f'<section class="sec"><div class="wrap"><h2>{e(tt)} : où intervenons-nous ?</h2><div class="chips">' + "".join((f'<a href="/{u}-{slug2(c)}.html">{e(c)}</a>' if u in S else f'<a href="/{slug2(c)}.html">{e(c)}</a>') for c in C) + "</div></div></section>"
    b += cta_band() + faq_block(faqs) + reviews_block() + footer()
    write(path, b)
render_subpages()

# ---------- Communes
COM_FAQ = lambda c: [(f"Intervenez-vous à {c} ?", f"Oui. Notre atelier est à Amfreville-la-Mi-Voie et nous intervenons à {c} et dans un rayon d'environ 20 km autour de Rouen."),
                      (f"Le devis est-il gratuit à {c} ?", "Oui, la visite et le devis sont gratuits, remis sous 48 h."),
                      (f"Quelles menuiseries posez-vous à {c} ?", "Fenêtres, volets, portes d'entrée, portes de garage, portails, stores et pergolas.")]
# ---------- Pages utilitaires
def simple(path, title, desc, h1, inner, extra=""):
    b = head(title, desc, path, ld(LB, extra) if extra else ld(LB)) + header() + f'<section class="phero"><div class="wrap"><h1>{h1}</h1></div></section><section class="sec"><div class="wrap">{inner}</div></section>' + (reviews_block() if path != "/avis.html" else "") + footer()
    write(path, b)
simple("/contact.html", "Contact et devis gratuit | Renov'Pro Habitat Rouen", "Contactez Renov'Pro Habitat à Amfreville-la-Mi-Voie : devis gratuit sous 48 h pour vos fenêtres, volets et portes.", "Contact et devis gratuit",
       f'<div class="two"><div id="devis">{quick_form()}</div><div><h2>Nous trouver</h2><p>{e(ADDR)}</p><p><a class="btn" href="tel:{TELH}">{TEL}</a></p><p>Lun-Jeu 8h-12h / 14h-18h<br>Ven 8h-12h / 14h-17h<br>Sam-Dim fermé</p></div></div>')
simple("/a-propos.html", "À propos : menuisier à Rouen depuis 30 ans | Renov'Pro", "Entreprise de menuiserie familiale installée depuis 30 ans à Amfreville-la-Mi-Voie, 6 menuisiers, Qualibat RGE.", "Menuisier à Rouen depuis 30 ans",
       "<p>Entreprise familiale de menuiserie, active depuis 30 ans à Amfreville-la-Mi-Voie, près de Rouen. 6 menuisiers vous accompagnent du premier rendez-vous jusqu'aux finitions.</p><p>Certification Qualibat RGE. Membre du réseau L'Expert Fenêtre. Menuiseries fabriquées en France. [À COMPLÉTER : nom du gérant, SIRET, photo de l'équipe]</p>")
simple("/avis.html", "Avis clients Renov'Pro Habitat | Menuisier Rouen", "Avis des clients de Renov'Pro Habitat après la pose de leurs menuiseries.", "Avis de nos clients", f'<div class="rvs">{REVIEW}</div><p class="center"><a class="btn" href="{GMAPS}" target="_blank" rel="noopener">Voir tous les avis Google</a></p>')
simple("/zones.html", "Zones d'intervention autour de Rouen | Renov'Pro Habitat", "Menuisier autour de Rouen : plateaux Est, Nord et Ouest, rive gauche, Elbeuf, Louviers, Val-de-Reuil et Les Andelys.", "Zones d'intervention", '<div class="chips big">' + "".join(f'<a href="/{slug2(c)}.html">Menuisier à {e(c)}</a>' for c in C) + "</div>")
simple("/actualite.html", "Conseils menuiserie à Rouen | Renov'Pro Habitat", "Conseils et actualités menuiserie : fenêtres, volets, portes. Articles à venir.", "Conseils menuiserie", "<p>Articles à venir : choisir ses fenêtres, volet battant ou roulant, aides à la rénovation. [Contenu à rédiger, voir le calendrier éditorial du rapport]</p>")
simple("/mentions-legales.html", "Mentions légales | Renov'Pro Habitat", "Mentions légales du site Renov'Pro Habitat.", "Mentions légales", f"<p>{NAME}, {e(ADDR)}. [À COMPLÉTER : forme juridique, SIRET, directeur de la publication, hébergeur]</p>")

# ---------- assets
css = open(os.path.join(HERE, "styles.css"), encoding="utf-8").read()
write("/assets/styles.css", css)
shutil.copy(os.path.join(HERE,"assets","showroom.jpg"),OUT+"/assets/showroom.jpg"); shutil.copy(os.path.join(HERE,"assets","logo.png"),OUT+"/assets/logo.png"); shutil.copy(os.path.join(HERE,"assets","logo-clair.png"),OUT+"/assets/logo-clair.png")
write("/assets/app.js", open(os.path.join(HERE, "app.js"), encoding="utf-8").read())
urls = ["/"] + [f"/{u}.html" for u, *_ in SERVICES] + [f"/{p['slug']}.html" for p in SUB] + ["/contact.html", "/a-propos.html", "/avis.html", "/zones.html", "/actualite.html"] + LOCAL_URLS
today = datetime.date.today().isoformat()
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>")
write("/robots.txt", ("User-agent: *\nDisallow: /\n" if os.environ.get("NOINDEX") else "User-agent: *\nAllow: /\n") + f"\nSitemap: {BASE}/sitemap.xml\n")
write("/llms.txt", f"# {NAME}\n> Entreprise de menuiserie à Amfreville-la-Mi-Voie, près de Rouen, depuis 30 ans. Fenêtres, volets, portes d'entrée, portes de garage, portails, stores, pergolas. Qualibat RGE, réseau L'Expert Fenêtre.\n\nAdresse : {ADDR}\nTéléphone : {TEL}\nHoraires : lun-jeu 8h-12h / 14h-18h, ven 8h-12h / 14h-17h\n\n## Pages\n" + "\n".join(f"- {BASE}{u}" for u in urls) + "\n")
write("/send.php", '<?php\n// Formulaire de devis. A COMPLETER : adresse de reception du client.\n$to = "A-COMPLETER@exemple.fr";\nif ($_SERVER["REQUEST_METHOD"] !== "POST" || !empty($_POST["site"])) { http_response_code(204); exit; }\n$f = fn($k) => trim(strip_tags($_POST[$k] ?? ""));\n$body = "Prestation: ".$f("prestation")."\\nProjet: ".$f("projet")."\\nCode postal: ".$f("cp")."\\nNom: ".$f("nom")."\\nTel: ".$f("tel")."\\nEmail: ".$f("email")."\\nMessage: ".$f("message");\n$ok = mail($to, "Demande de devis (site)", $body, "From: no-reply@renovprohabitat.com");\nheader("Location: /contact.html?" . ($ok ? "merci=1" : "erreur=1"));\n')
print(len(urls), "pages")
