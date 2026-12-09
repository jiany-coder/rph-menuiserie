# Pages detaillees par activite (sous-pages) + menu deroulant + bandeaux. Execute dans build.py (meme espace de noms).
SUB = [
 dict(slug="fenetres-pvc", parent="fenetres", label="Fenêtres PVC", img="fenetre",
  title="Fenêtres PVC sur mesure à Rouen | Renov'Pro Habitat",
  desc="Fenêtres PVC sur mesure, fabriquées en France et posées par nos menuisiers près de Rouen. Devis gratuit sous 48 h.",
  intro="Le PVC est le choix le plus répandu pour remplacer ses fenêtres : bon niveau d'isolation, entretien réduit et budget maîtrisé. Nous fabriquons vos fenêtres PVC sur mesure et nos poseurs les installent, du relevé de mesures aux finitions.",
  secs=[("Pourquoi choisir des fenêtres PVC ?", "Le PVC isole bien du froid comme du bruit, ne se peint pas et ne demande qu'un nettoyage régulier. C'est souvent le meilleur compromis entre performance et prix, en rénovation comme en construction neuve."),
        ("Double ou triple vitrage : comment décider ?", "Le double vitrage convient à la plupart des maisons. Le triple vitrage peut se justifier pour une façade très exposée au bruit ou au vent. Lors de la visite, nous regardons l'orientation, l'état des murs et votre usage pour vous conseiller sans surenchère."),
        ("Pose en rénovation ou dépose totale", "Selon l'état de vos huisseries, la pose se fait sur le dormant existant ou avec une dépose complète. Nous vous expliquons l'option adaptée et ses conséquences sur le chantier et sur le devis.")],
  ben=[("Isolation", "Confort thermique et acoustique"), ("Entretien réduit", "Un simple nettoyage"), ("Sur mesure", "Fabriquées pour votre ouverture"), ("Pose soignée", "Par nos propres poseurs")],
  faqs=[("Les fenêtres PVC sont-elles durables ?", "Oui, à condition d'avoir un profil de qualité et une pose soignée. C'est pourquoi nous fabriquons sur mesure et posons nous-mêmes."),
        ("Peut-on choisir la couleur ?", "Les coloris et finitions disponibles dépendent de la gamme. Ils vous sont présentés lors du rendez-vous."),
        ("Pouvez-vous poser en rénovation ?", "Oui, en rénovation et en neuf, dans un rayon d'environ 20 km autour de Rouen."),
        ("Le devis est-il gratuit ?", "Oui, la visite et le devis sont gratuits, remis sous 48 h.")]),
 dict(slug="fenetres-alu", parent="fenetres", label="Fenêtres alu", img="fenetres2",
  title="Fenêtres aluminium sur mesure à Rouen | Renov'Pro Habitat",
  desc="Fenêtres aluminium sur mesure : profils fins, grandes surfaces vitrées, longue durée de vie. Pose par nos menuisiers près de Rouen.",
  intro="L'aluminium permet des profils très fins et de grandes surfaces vitrées : plus de lumière, un style contemporain et un matériau durable. Nous fabriquons vos fenêtres alu sur mesure et nous les posons.",
  secs=[("Les atouts de l'aluminium", "Sa résistance autorise des profils plus fins que le PVC ou le bois, donc plus de clair de vitrage. Il ne gondole pas, ne se déforme pas et demande très peu d'entretien."),
        ("Isolation et finitions", "Les menuiseries alu modernes intègrent une rupture de pont thermique et un vitrage isolant. Les teintes sont thermolaquées et résistent bien aux intempéries, y compris en bord de route ou en façade exposée."),
        ("Pour quels projets ?", "Maisons contemporaines, extensions, grandes ouvertures, baies vitrées et coulissants : l'alu est souvent le choix naturel dès que l'on veut de la lumière et de la finesse.")],
  ben=[("Profils fins", "Plus de lumière"), ("Durable", "Ne se déforme pas"), ("Peu d'entretien", "Teintes thermolaquées"), ("Sur mesure", "Grandes dimensions possibles")],
  faqs=[("L'alu est-il froid en hiver ?", "Les profils alu actuels intègrent une rupture de pont thermique et un vitrage isolant. Nous vous conseillons le vitrage adapté à votre projet."),
        ("L'alu convient-il à une maison ancienne ?", "Oui selon le style recherché. Pour une maison de caractère, nous comparons avec le bois lors de la visite."),
        ("Proposez-vous des baies coulissantes ?", "Oui, voir notre page baies vitrées et portes-fenêtres."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="fenetres-bois", parent="fenetres", label="Fenêtres bois", img="fenetre",
  title="Fenêtres bois sur mesure à Rouen | Renov'Pro Habitat",
  desc="Fenêtres bois sur mesure pour maisons de caractère : chaleur du matériau, finitions soignées, pose par nos menuisiers près de Rouen.",
  intro="Le bois apporte chaleur et caractère, en particulier aux maisons anciennes, aux longères et aux façades qui demandent de la finesse. Nous fabriquons vos fenêtres bois sur mesure et nous les posons.",
  secs=[("Pourquoi choisir le bois ?", "C'est un matériau naturel, bon isolant, qui se répare et se repeint. Il respecte le style des maisons de caractère et se fond dans l'architecture existante."),
        ("L'entretien du bois", "Une fenêtre bois demande un entretien périodique (lasure ou peinture) pour rester belle. Nous vous expliquons la fréquence et les produits adaptés dès la livraison."),
        ("Bois, alu ou PVC ?", "Chaque matériau a sa logique. Lors de la visite, nous comparons les trois selon votre maison, votre budget et le temps que vous voulez consacrer à l'entretien.")],
  ben=[("Caractère", "Respecte le style de la maison"), ("Chaleur", "Matériau naturel"), ("Réparable", "Se repeint, se retouche"), ("Sur mesure", "Fabrication adaptée")],
  faqs=[("Le bois demande-t-il beaucoup d'entretien ?", "Un entretien périodique (lasure ou peinture) est nécessaire. Nous vous donnons les conseils à la pose."),
        ("Peut-on reproduire le style de mes anciennes fenêtres ?", "Dans la mesure du possible, oui : nous étudions le profil et les petits-bois lors de la visite."),
        ("Posez-vous aussi en rénovation ?", "Oui, en rénovation comme en neuf."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="volets-roulants", parent="volets", label="Volets roulants", img="volets",
  title="Volets roulants sur mesure à Rouen | Renov'Pro Habitat",
  desc="Volets roulants manuels ou motorisés, neufs ou en remplacement, fabriqués sur mesure et posés près de Rouen. Devis gratuit sous 48 h.",
  intro="Confort, sécurité et économies de chauffage : le volet roulant est l'équipement le plus pratique au quotidien. Nous fournissons et posons vos volets roulants, en neuf comme en remplacement, et nous assurons aussi leur dépannage.",
  secs=[("Manuel ou motorisé ?", "Le volet manuel reste simple et fiable. Le volet motorisé se commande par interrupteur ou télécommande et peut s'intégrer à une commande centralisée selon le modèle. Nous vous présentons les options lors du rendez-vous."),
        ("Neuf, rénovation, remplacement", "En remplacement, nous adaptons le volet à votre coffre et à vos coulisses existants quand c'est possible. En neuf, le coffre peut être intégré à la menuiserie ou à la maçonnerie."),
        ("Confort et sécurité", "Fermé, le volet limite les déperditions de chaleur en hiver, protège du soleil en été et renforce la sécurité de l'ouverture.")],
  ben=[("Confort", "Chaleur et fraîcheur mieux gérées"), ("Sécurité", "Protection de l'ouverture"), ("Motorisation", "Interrupteur ou télécommande"), ("Dépannage", "Nous réparons aussi vos volets")],
  faqs=[("Peut-on motoriser un volet manuel ?", "Souvent oui. Nous vérifions la faisabilité lors de la visite."),
        ("Remplacez-vous un volet roulant en panne ?", "Oui. Nous regardons d'abord si une réparation suffit, sinon nous chiffrons le remplacement."),
        ("Intervenez-vous près de chez moi ?", "Nous intervenons dans un rayon d'environ 20 km autour de Rouen."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="volets-battants", parent="volets", label="Volets battants", img="volets2",
  title="Volets battants sur mesure à Rouen | Renov'Pro Habitat",
  desc="Volets battants sur mesure, neufs ou en remplacement : style, caractère et protection de vos ouvertures près de Rouen.",
  intro="Le volet battant garde tout son charme sur les maisons normandes, les longères et les façades traditionnelles. Nous fabriquons et posons vos volets battants, ou remplaçons ceux qui ont vieilli.",
  secs=[("Un style qui s'adapte à votre maison", "Persiennes, volets pleins, barres et écharpes : nous choisissons avec vous le dessin qui s'accorde à la façade, ainsi que la teinte et la finition."),
        ("Matériaux et entretien", "Selon la gamme, les volets battants existent en bois, aluminium ou PVC. Chacun a son rythme d'entretien. Nous comparons avec vous lors de la visite."),
        ("Remplacement de volets existants", "Nous déposons les anciens volets, adaptons les ferrures et posons les nouveaux pour retrouver une façade harmonieuse.")],
  ben=[("Caractère", "Style traditionnel préservé"), ("Sur mesure", "Dimensions adaptées"), ("Choix de matériaux", "Bois, alu ou PVC selon la gamme"), ("Pose soignée", "Ferrures et finitions")],
  faqs=[("Peut-on conserver mes ferrures ?", "Parfois. Nous regardons leur état lors de la visite."),
        ("Quelle teinte choisir ?", "Nous vous aidons à choisir en fonction de la façade et du style de la maison."),
        ("Pouvez-vous dépanner mes volets battants ?", "Oui, nous dépannons aussi les volets, voir la page dépannage."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="reparation-volets-roulants", parent="volets", label="Dépannage volets", img="volets",
  title="Dépannage et réparation de volets roulants à Rouen | Renov'Pro",
  desc="Volet roulant bloqué, sangle cassée, moteur en panne : Renov'Pro Habitat dépanne et répare vos volets près de Rouen. Appelez-nous.",
  intro="Un volet bloqué, une sangle qui lâche, un moteur qui ne répond plus : nous dépannons vos volets roulants et battants près de Rouen. Pour une urgence, appelez-nous directement.",
  secs=[("Les pannes les plus fréquentes", "Volet bloqué à mi-course, sangle ou manivelle cassée, lames abîmées ou déformées, moteur qui ne répond plus, télécommande ou interrupteur défaillant : ce sont les situations que nous rencontrons le plus souvent."),
        ("Avant de nous appeler", "Vérifiez qu'aucun objet ne gêne les coulisses, que l'alimentation est en place et que les piles de la télécommande sont bonnes. Si le volet reste bloqué, ne forcez pas : cela peut abîmer les lames ou le mécanisme."),
        ("Réparer ou remplacer ?", "Nous regardons d'abord si une réparation suffit. Si le volet est trop abîmé, nous vous chiffrons le remplacement du tablier, du moteur ou de l'ensemble, avec un devis clair.")],
  ben=[("Volet bloqué", "Diagnostic sur place"), ("Sangle, manivelle", "Remplacement"), ("Moteur, télécommande", "Réparation ou remplacement"), ("Lames abîmées", "Remplacement du tablier")],
  faqs=[("Dépannez-vous aussi les volets battants ?", "Oui, nous dépannons les volets battants et roulants."),
        ("Comment vous joindre pour une urgence ?", f"Appelez directement le {TEL}, c'est le plus rapide."),
        ("Le déplacement est-il facturé ?", "Les conditions vous sont précisées au téléphone avant toute intervention."),
        ("Intervenez-vous partout ?", "Nous intervenons dans un rayon d'environ 20 km autour de Rouen.")]),
 dict(slug="portail", parent="portails", label="Portails", img="portail",
  title="Portail sur mesure à Rouen : battant ou coulissant | Renov'Pro",
  desc="Portails battants ou coulissants sur mesure, avec ou sans motorisation, posés près de Rouen par Renov'Pro Habitat.",
  intro="Le portail est la première image de votre maison. Battant ou coulissant, plein ou ajouré, nous fabriquons et posons le modèle adapté à votre terrain et à votre façade.",
  secs=[("Battant ou coulissant ?", "Le portail battant convient quand l'espace devant l'entrée est dégagé. Le coulissant est idéal si le terrain est en pente ou si l'espace manque. Nous prenons les mesures sur place pour trancher."),
        ("Motorisation et accessoires", "Vous pouvez ouvrir votre portail à distance grâce à la motorisation. Nous vous présentons les options (télécommande, interphone, accessoires de sécurité) lors du devis."),
        ("Accorder portail, portillon et clôture", "Pour un ensemble cohérent, nous proposons le portillon et la clôture assortis au portail.")],
  ben=[("Sur mesure", "Adapté à votre terrain"), ("Motorisation", "En option"), ("Style", "Plein, ajouré, contemporain"), ("Ensemble assorti", "Portillon et clôture")],
  faqs=[("Peut-on motoriser un portail existant ?", "Souvent oui. Nous vérifions la faisabilité lors de la visite."),
        ("Posez-vous les piliers ?", "Les travaux de maçonnerie dépendent de votre projet. Nous vous indiquons ce qui est inclus dans le devis."),
        ("Quels matériaux proposez-vous ?", "Voir notre page portail alu, ainsi que la page clôtures."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="portail-alu", parent="portails", label="Portail alu", img="portail",
  title="Portail aluminium sur mesure à Rouen | Renov'Pro Habitat",
  desc="Portail aluminium sur mesure : sans entretien, durable, battant ou coulissant, avec motorisation possible. Pose près de Rouen.",
  intro="L'aluminium est le matériau star des portails : il ne rouille pas, ne demande presque aucun entretien et permet des lignes très contemporaines. Nous fabriquons et posons votre portail alu.",
  secs=[("Pourquoi un portail alu ?", "Léger, résistant et thermolaqué, l'aluminium conserve son aspect dans le temps. Il convient aussi bien aux ouvertures étroites qu'aux grandes largeurs."),
        ("Plein, ajouré ou à lames", "Le remplissage plein protège des regards, l'ajouré laisse passer la lumière, les lames offrent un style contemporain. Nous choisissons avec vous selon l'intimité souhaitée."),
        ("Teintes et finitions", "Les teintes thermolaquées s'harmonisent avec vos menuiseries. Les coloris proposés vous sont présentés lors du rendez-vous.")],
  ben=[("Sans rouille", "Aluminium thermolaqué"), ("Peu d'entretien", "Un nettoyage suffit"), ("Contemporain", "Lignes sobres"), ("Motorisable", "Ouverture à distance")],
  faqs=[("Le portail alu est-il solide ?", "Oui, bien dimensionné et posé dans les règles, il est durable. Nous adaptons l'épaisseur des profils à la largeur."),
        ("Peut-on assortir la clôture ?", "Oui, voir notre page clôtures."),
        ("Motorisation possible ?", "Oui, en option, avec télécommande."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="cloture", parent="portails", label="Clôtures", img="portail",
  title="Clôtures et portillons sur mesure à Rouen | Renov'Pro Habitat",
  desc="Clôtures et portillons sur mesure, assortis à votre portail, pour délimiter et sécuriser votre terrain près de Rouen.",
  intro="Une clôture délimite, protège et valorise votre extérieur. Nous posons clôtures et portillons sur mesure, assortis à votre portail pour un ensemble cohérent.",
  secs=[("Ajourée ou occultante", "Une clôture ajourée garde de la légèreté, une clôture pleine ou à lames protège des regards. Nous choisissons selon l'intimité souhaitée et votre environnement."),
        ("Un ensemble cohérent avec le portail", "Même matériau, même teinte, même style : portail, portillon et clôture se répondent pour une façade harmonieuse."),
        ("Pose adaptée au terrain", "Nous tenons compte de la pente, des angles et des contraintes de votre terrain lors du relevé de mesures.")],
  ben=[("Sur mesure", "Adaptée à votre terrain"), ("Assortie", "Portail et portillon"), ("Intimité", "Ajourée ou occultante"), ("Durable", "Matériaux résistants")],
  faqs=[("Faut-il une autorisation ?", "Les règles dépendent de votre commune et du PLU. Renseignez-vous en mairie avant de poser une clôture."),
        ("Peut-on avoir un portillon assorti ?", "Oui, nous le proposons avec le portail."),
        ("Posez-vous sur muret ?", "Selon votre projet. Nous précisons ce qui est inclus dans le devis."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
 dict(slug="porte-blindee", parent="portes-entree", label="Portes blindées", img="porte",
  title="Porte blindée sur mesure à Rouen | Renov'Pro Habitat",
  desc="Porte d'entrée blindée sur mesure pour renforcer la sécurité de votre maison ou appartement près de Rouen. Devis gratuit.",
  intro="Une porte blindée renforce la sécurité de votre logement sans sacrifier le style. Nous vous conseillons le modèle adapté et nous le posons.",
  secs=[("À quoi sert une porte blindée ?", "Elle protège l'entrée grâce à une structure renforcée et à une serrure multipoints. C'est un choix fréquent pour les maisons isolées, les rez-de-chaussée et les appartements."),
        ("Sécurité et esthétique", "Les portes blindées existent dans de nombreux styles et teintes pour s'accorder à la façade ou à l'entrée d'immeuble. Nous vous présentons les modèles lors du rendez-vous."),
        ("Isolation", "Une bonne porte d'entrée contribue aussi à l'isolation thermique et acoustique de votre logement.")],
  ben=[("Sécurité", "Structure renforcée"), ("Serrure multipoints", "Verrouillage renforcé"), ("Style", "Modèles et teintes variés"), ("Pose soignée", "Par nos poseurs")],
  faqs=[("Quel niveau de sécurité choisir ?", "Cela dépend de votre logement et de votre assurance. Nous en parlons lors de la visite."),
        ("Posez-vous en appartement ?", "Oui, sous réserve des règles de la copropriété."),
        ("Reprenez-vous l'ancienne porte ?", "Nous organisons la dépose lors du devis."),
        ("Le devis est-il gratuit ?", "Oui, remis sous 48 h après la visite.")]),
]
SUBMAP = {s["slug"]: s for s in SUB}
CHILDREN = {
 "fenetres": ["fenetres-pvc", "fenetres-alu", "fenetres-bois"],
 "volets": ["volets-roulants", "volets-battants", "reparation-volets-roulants"],
 "portails": ["portail", "portail-alu", "cloture"],
 "portes-entree": ["porte-blindee"],
}
PARENT_LABEL = {u: t for u, t, *_ in SERVICES}
MENU = [
 ("Fenêtres", "/fenetres.html", "fenetre", "Fenêtres sur mesure", "PVC, alu ou bois : le bon matériau pour votre maison.",
  [("/fenetres-pvc.html", "Fenêtres PVC", "Isolation et budget maîtrisé"), ("/fenetres-alu.html", "Fenêtres alu", "Profils fins, grandes vitres"), ("/fenetres-bois.html", "Fenêtres bois", "Chaleur et caractère"), ("/baies-vitrees.html", "Baies vitrées", "Coulissants et portes-fenêtres"), ("/pose-fenetres.html", "Pose de fenêtres", "Du relevé aux finitions"), ("/verriere.html", "Verrières", "Cloisons vitrées lumineuses")]),
 ("Portes", "/portes-entree.html", "porte", "Portes d'entrée et de garage", "Style, isolation et sécurité pour votre entrée.",
  [("/portes-entree.html", "Portes d'entrée", "Le style de votre façade"), ("/porte-blindee.html", "Portes blindées", "Sécurité renforcée"), ("/porte-garage.html", "Portes de garage", "Pour votre garage")]),
 ("Volets", "/volets.html", "volets2", "Volets battants et roulants", "Confort, sécurité et dépannage de vos volets.",
  [("/volets-roulants.html", "Volets roulants", "Confort et sécurité"), ("/volets-battants.html", "Volets battants", "Le charme traditionnel"), ("/reparation-volets-roulants.html", "Dépannage volets", "Volet bloqué, sangle, moteur")]),
 ("Portails", "/portails.html", "portail", "Portails et clôtures", "Battants ou coulissants, assortis à votre façade.",
  [("/portail.html", "Portails", "Battants ou coulissants"), ("/portail-alu.html", "Portail alu", "Sans entretien"), ("/cloture.html", "Clôtures", "Portillons assortis"), ("/garde-corps.html", "Garde-corps", "Sécurité et style")]),
]
CHEV = '<svg class="chv" viewBox="0 0 10 6" width="10" height="6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'

def nav(active=""):
    out = ""
    for t, u, im, ft, fd, subs in MENU:
        links = "".join(f'<a class="ml" href="{x}"><b>{y}</b><span>{z}</span></a>' for x, y, z in subs)
        links = f'<a class="ml all" href="{u}"><b>Voir tout : {t}</b></a>' + links
        out += (f'<div class="dd"><a href="{u}" style="--im:url({IMG[im]})">{t}{CHEV}</a><div class="mega"><div class="wrap mg"><div class="mg-l">{links}</div>'
                f'<a class="mf" href="{u}"><img loading="lazy" src="{IMG[im]}" alt=""><span><b>{ft}</b><em>{fd}</em><i class="btn btn-sm">Découvrir</i></span></a></div></div></div>')
    out += '<a href="/pergolas.html">Pergolas</a><a class="dep" href="/reparation-volets-roulants.html"><i></i>Dépannage</a><a href="/#realisations">Réalisations</a><a href="/a-propos.html">À propos</a>'
    out += f'<a class="nav-m btn" href="/contact.html#devis">Demander un devis</a><a class="nav-m tel" href="tel:{TELH}">Appeler le {TEL}</a>'
    return out

PHONE_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

def header():
    return (f'<header class="hd"><div class="wrap hd-in"><a class="brand" href="/"><img src="{IMG["logo"]}" alt="Logo {NAME}, l\'Expert Fenêtre" width="140" height="85"></a>'
            f'<nav id="nav" class="nav" aria-label="Navigation principale">{nav()}</nav>'
            f'<div class="hd-r"><a class="hd-tel" href="tel:{TELH}" data-ev="tel"><span class="ic">{PHONE_SVG}</span><span><small>Appelez-nous</small><b>{TEL}</b></span></a><a class="btn btn-sm" href="/contact.html#devis" data-ev="devis">Demander un devis</a></div>'
            f'<button class="burger" aria-label="Menu" aria-expanded="false" onclick="var n=document.getElementById(\'nav\');var o=n.classList.toggle(\'open\');this.setAttribute(\'aria-expanded\',o)"><span></span><span></span><span></span></button></div></header>')

def cta_band(h="Un projet de menuiserie à Rouen ?"):
    return (f'<section class="band"><div class="wrap"><div><h2>{e(h)}</h2><p>Devis gratuit sous 48 h. Visite, conseils et pose par nos menuisiers.</p></div>'
            f'<div class="cta-row"><a class="btn" href="/contact.html#devis" data-ev="devis">Demander un devis gratuit</a><a class="btn btn-o light" href="tel:{TELH}" data-ev="tel">Appeler le {TEL}</a></div></div></section>')

def depannage_band():
    return (f'<section class="band alt2"><div class="wrap"><div><span class="kick">Dépannage</span><h2>Volet bloqué, sangle cassée, moteur en panne ?</h2><p>Nous dépannons aussi vos volets roulants et battants. Pour une urgence, appelez directement.</p></div>'
            f'<div class="cta-row"><a class="btn" href="tel:{TELH}" data-ev="tel">Appeler le {TEL}</a><a class="btn btn-o light" href="/reparation-volets-roulants.html">Voir le dépannage</a></div></div></section>')

def sub_block(u):
    ch = CHILDREN.get(u)
    if not ch:
        return ""
    cards = ""
    for s in ch:
        p = SUBMAP[s]
        cards += f'<a class="card" href="/{s}.html"><img loading="lazy" src="{IMG[p["img"]]}" alt="{e(p["label"])}"><span class="card-t"><h3>{e(p["label"])}</h3><span class="arrow">Découvrir</span></span></a>'
    return f'<section class="sec alt"><div class="wrap"><span class="kick">Aller plus loin</span><h2>Nos solutions en détail</h2><div class="cards">{cards}</div></div></section>'

IMGSEQ = {"fenetres": ["fenetre", "fenetres2", "equipe"], "volets": ["volets", "volets2", "equipe"], "portails": ["portail", "pergola", "equipe"], "portes-entree": ["porte", "garage", "equipe"]}

def render_subpages():
    for p in SUB:
        s, par = p["slug"], p["parent"]
        path = f"/{s}.html"; pl = PARENT_LABEL[par]
        b = head(p["title"], p["desc"], path, ld(LB, faq_ld(p["faqs"]), bc_ld([("Accueil", "/"), (pl, f"/{par}.html"), (p["label"], path)]))) + header()
        b += f'<section class="phero" style="--bg:url({IMG[p["img"]]})"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › <a href="/{par}.html">{e(pl)}</a> › {e(p["label"])}</nav><h1>{e(p["label"])} à Rouen</h1><p class="lead">{e(p["intro"])}</p><a class="btn" href="/contact.html#devis" data-ev="devis">Devis gratuit</a> <a class="btn btn-o light" href="tel:{TELH}" data-ev="tel">{TEL}</a></div></section>'
        b += '<section class="trust" aria-label="Points forts"><div class="wrap">' + "".join(f'<div class="it"><span class="num">{i+1}</span><div><b>{e(a)}</b><span>{e(c)}</span></div></div>' for i, (a, c) in enumerate(p["ben"])) + "</div></section>"
        for i, (h2, tx) in enumerate(p["secs"]):
            seq = IMGSEQ[par]; k = seq[(i + (1 if p["img"] == seq[1] else 0)) % len(seq)]
            img = f'<img loading="lazy" src="{IMG[k]}" alt="{e(p["label"])} par Renov\'Pro Habitat" width="840" height="560">'
            txt = f'<div><span class="kick">{e(p["label"])}</span><h2>{e(h2)}</h2><p>{e(tx)}</p></div>'
            b += f'<section class="sec{" alt" if i % 2 else ""}"><div class="wrap two{" flip" if i % 2 else ""}">' + (txt + img if i % 2 == 0 else img + txt) + "</div></section>"
        sib = [x for x in CHILDREN[par] if x != s]
        chips = "".join(f'<a href="/{x}.html">{e(SUBMAP[x]["label"])}</a>' for x in sib) + f'<a href="/{par}.html">{e(pl)}</a>'
        b += f'<section class="sec"><div class="wrap"><h2>À voir aussi</h2><div class="chips">{chips}</div></div></section>'
        b += steps_block() + cta_band() + faq_block(p["faqs"]) + reviews_block() + footer()
        write(path, b)
    # page parent "Depannage" = la page reparation-volets-roulants
