# Pages locales : 1 page "menuisier" par commune + 1 page par activite prioritaire et par commune.
# Execute depuis build.py (exec) : utilise head, header, footer, ld, LB, faq_ld, bc_ld, reviews_block, IMG, e, TEL, TELH, write.
import math, unicodedata, hashlib

def slug2(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return s.lower().replace("'", "").replace(" ", "-")

HOME = (49.4176, 1.1183)  # atelier Amfreville-la-Mi-Voie

# commune: (lat, lng, secteur, phrase habitat propre a la commune, tags)
C = {
 "Amfreville-la-Mi-Voie": (49.4176, 1.1183, "plateau Est", "C'est la commune de notre atelier, au 177 route de Paris : maisons de bourg, pavillons sur le coteau et logements récents se côtoient entre la Seine et le plateau.", ["pavillon", "vent"]),
 "Bonsecours": (49.428, 1.130, "plateau Est", "Perchée sur le coteau qui domine Rouen et la Seine, la commune mêle maisons anciennes autour de la basilique et pavillons exposés au vent du plateau.", ["vent", "patrimoine"]),
 "Le Mesnil-Esnard": (49.412, 1.140, "plateau Est", "Commune résidentielle du plateau Est, faite surtout de pavillons construits entre les années 1970 et 2000, avec jardin, garage et portail.", ["pavillon", "vent"]),
 "Franqueville-Saint-Pierre": (49.404, 1.165, "plateau Est", "Commune résidentielle en croissance, avec beaucoup de lotissements récents où chaque maison a son garage, son portail et sa clôture.", ["pavillon", "rural"]),
 "Belbeuf": (49.390, 1.140, "plateau Est", "Village entre le plateau et les bords de Seine, avec des propriétés sur de grands terrains, des maisons anciennes et des constructions plus récentes.", ["rural", "seine"]),
 "Boos": (49.388, 1.204, "plateau Est", "Commune du plateau Est qui accueille l'aéroport Rouen Vallée de Seine : le confort acoustique compte autant que l'isolation thermique.", ["bruit", "pavillon"]),
 "Saint-Aubin-Celloville": (49.375, 1.160, "plateau Est", "Commune rurale du plateau, avec des maisons sur de grands terrains où portail, clôture et porte de garage sont souvent changés en même temps.", ["rural", "vent"]),
 "Montmain": (49.410, 1.240, "plateau Est", "Village rural en bordure du plateau Est, avec des maisons individuelles et des corps de ferme rénovés.", ["rural", "vent"]),
 "Quévreville-la-Poterie": (49.370, 1.190, "plateau Est", "Village du plateau Est, avec un bâti ancien en brique et silex à côté de pavillons plus récents.", ["rural", "patrimoine"]),
 "Ymare": (49.352, 1.178, "plateau Est", "Petit village du plateau, entre champs et bois, avec des maisons individuelles sur des parcelles généreuses.", ["rural", "vent"]),
 "Saint-Léger-du-Bourg-Denis": (49.433, 1.157, "plateau Est", "Commune de la vallée du Robec, entre Rouen et Darnétal, avec des maisons de ville en brique et des pavillons sur les hauteurs.", ["brique", "pavillon"]),
 "Darnétal": (49.445, 1.151, "plateau Est", "Ancienne cité textile des vallées du Robec et de l'Aubette, avec des maisons de ville en brique et des façades à pans de bois.", ["brique", "patrimoine"]),
 "Bois-Guillaume": (49.465, 1.120, "plateau Nord", "Commune résidentielle des hauteurs de Rouen, avec des maisons bourgeoises, des propriétés avec parc et de nombreux pavillons.", ["patrimoine", "pavillon"]),
 "Bihorel": (49.455, 1.120, "plateau Nord", "Commune résidentielle aux portes de Rouen, mélange de pavillons, de maisons des années 1950 à 1980 et de petits collectifs.", ["pavillon", "recent"]),
 "Isneauville": (49.497, 1.152, "plateau Nord", "Commune en plein développement sur le plateau Nord, avec beaucoup de maisons récentes et quelques fermes anciennes rénovées.", ["pavillon", "vent"]),
 "Mont-Saint-Aignan": (49.463, 1.088, "plateau Ouest", "Ville du campus universitaire, avec des quartiers de maisons des années 1960 à 1980 dont les menuiseries d'origine arrivent en bout de course.", ["recent", "pavillon"]),
 "Déville-lès-Rouen": (49.469, 1.050, "plateau Ouest", "Commune de la vallée du Cailly, marquée par son passé industriel, avec des maisons de ville en brique et des pavillons sur les coteaux.", ["brique", "pavillon"]),
 "Maromme": (49.479, 1.040, "plateau Ouest", "Ville de la vallée du Cailly, avec des rues de maisons mitoyennes en brique et des quartiers pavillonnaires sur les hauteurs.", ["brique", "recent"]),
 "Notre-Dame-de-Bondeville": (49.488, 1.050, "plateau Ouest", "Commune de la vallée du Cailly, entre anciennes maisons ouvrières en brique et pavillons récents sur les pentes.", ["brique", "pavillon"]),
 "Le Houlme": (49.509, 1.038, "plateau Ouest", "Commune verte de la haute vallée du Cailly, avec des maisons individuelles et un bâti ancien en brique.", ["brique", "rural"]),
 "Canteleu": (49.441, 1.025, "plateau Ouest", "Commune perchée sur le coteau qui domine la Seine, de Croisset au plateau, avec des pavillons exposés au vent et des logements des années 1960-1970.", ["vent", "recent"]),
 "Sotteville-lès-Rouen": (49.410, 1.090, "rive gauche", "Ville cheminote de la rive gauche, avec des rues entières de maisons de ville en brique, mitoyennes et souvent sans grand recul sur la rue.", ["brique", "bruit"]),
 "Le Petit-Quevilly": (49.426, 1.060, "rive gauche", "Ville dense de la rive gauche, faite de maisons de ville en brique, de petites cours et de garages donnant directement sur la rue.", ["brique", "bruit"]),
 "Le Grand-Quevilly": (49.408, 1.040, "rive gauche", "Ville de la rive gauche avec beaucoup de pavillons et de logements construits dans les années 1960 et 1970, proches des grands axes.", ["recent", "bruit"]),
 "Saint-Étienne-du-Rouvray": (49.378, 1.105, "rive gauche", "Grande commune de la rive gauche, des maisons de cheminots du centre aux pavillons du Madrillet, avec la forêt du Rouvray tout près.", ["brique", "recent"]),
 "Oissel": (49.342, 1.093, "rive gauche", "Ville des bords de Seine, entre la forêt et le fleuve, avec des maisons anciennes, des pavillons et un air souvent humide.", ["seine", "pavillon"]),
 "Petit-Couronne": (49.385, 1.027, "rive gauche", "Commune entre la Seine et la forêt de la Londe-Rouvray, avec des maisons individuelles et un bâti ancien près des bords de Seine.", ["seine", "pavillon"]),
 "Grand-Couronne": (49.357, 1.006, "rive gauche", "Commune de la rive gauche entre port, Seine et forêt, avec des quartiers pavillonnaires et des maisons anciennes.", ["seine", "recent"]),
 "Elbeuf": (49.287, 1.008, "boucle d'Elbeuf", "Ancienne capitale drapière, Elbeuf garde un centre riche en immeubles et maisons de brique du XIXe siècle, où les menuiseries doivent respecter le caractère des façades.", ["patrimoine", "brique"]),
 "Caudebec-lès-Elbeuf": (49.282, 1.023, "boucle d'Elbeuf", "Commune voisine d'Elbeuf, avec des maisons de ville en brique, des pavillons et des quartiers proches de la Seine.", ["brique", "seine"]),
 "Saint-Aubin-lès-Elbeuf": (49.302, 1.012, "boucle d'Elbeuf", "Commune des bords de Seine face à Elbeuf, avec des maisons anciennes et des pavillons, exposés à l'humidité du fleuve.", ["seine", "pavillon"]),
 "Pont-de-l'Arche": (49.303, 1.155, "vallée de Seine", "Bourg ancien des bords de Seine, avec des maisons à colombages et en pierre et des monuments protégés en centre-ville.", ["patrimoine", "seine"]),
 "Val-de-Reuil": (49.274, 1.210, "Eure", "Ville nouvelle construite à partir des années 1970 : une grande partie des logements a encore ses menuiseries de première génération, moins isolantes.", ["recent", "pavillon"]),
 "Louviers": (49.215, 1.165, "Eure", "Ville d'art au bord de l'Eure, avec un centre ancien de maisons à pans de bois et des quartiers pavillonnaires autour.", ["patrimoine", "seine"]),
 "Les Andelys": (49.246, 1.412, "Eure", "Au pied de Château-Gaillard et au bord de la Seine, la ville compte beaucoup de maisons en pierre et silex, dont une partie dans les abords de monuments protégés.", ["patrimoine", "seine"]),
}

T3 = {'Amfreville-la-Mi-Voie': 'seine', 'Bonsecours': 'pavillon', 'Le Mesnil-Esnard': 'recent', 'Franqueville-Saint-Pierre': 'vent', 'Belbeuf': 'patrimoine', 'Boos': 'rural', 'Saint-Aubin-Celloville': 'pavillon', 'Montmain': 'patrimoine', 'Quévreville-la-Poterie': 'vent', 'Ymare': 'pavillon', 'Saint-Léger-du-Bourg-Denis': 'seine', 'Darnétal': 'bruit', 'Bois-Guillaume': 'vent', 'Bihorel': 'bruit', 'Isneauville': 'rural', 'Mont-Saint-Aignan': 'vent', 'Déville-lès-Rouen': 'bruit', 'Maromme': 'bruit', 'Notre-Dame-de-Bondeville': 'seine', 'Le Houlme': 'pavillon', 'Canteleu': 'seine', 'Sotteville-lès-Rouen': 'recent', 'Le Petit-Quevilly': 'patrimoine', 'Le Grand-Quevilly': 'pavillon', 'Saint-Étienne-du-Rouvray': 'bruit', 'Oissel': 'patrimoine', 'Petit-Couronne': 'rural', 'Grand-Couronne': 'bruit', 'Elbeuf': 'seine', 'Caudebec-lès-Elbeuf': 'recent', 'Saint-Aubin-lès-Elbeuf': 'brique', "Pont-de-l'Arche": 'pavillon', 'Val-de-Reuil': 'bruit', 'Louviers': 'pavillon', 'Les Andelys': 'rural'}
REP = {'Amfreville-la-Mi-Voie': 'du centre-bourg aux rues du coteau, à deux pas de notre atelier', 'Bonsecours': 'autour de la basilique comme dans les rues du plateau', 'Le Mesnil-Esnard': 'dans les lotissements comme le long de la route de Paris', 'Franqueville-Saint-Pierre': 'du bourg aux nouveaux quartiers', 'Belbeuf': "du haut du coteau jusqu'aux bords de Seine", 'Boos': "du centre-bourg aux hameaux autour de l'aéroport", 'Saint-Aubin-Celloville': 'dans le bourg comme dans les hameaux', 'Montmain': 'dans le village comme dans les fermes alentour', 'Quévreville-la-Poterie': 'dans le bourg et les hameaux', 'Ymare': 'dans le bourg et les maisons en lisière de bois', 'Saint-Léger-du-Bourg-Denis': 'dans la vallée comme sur les hauteurs', 'Darnétal': 'du centre ancien aux quartiers des hauteurs', 'Bois-Guillaume': 'des maisons de maître aux quartiers pavillonnaires', 'Bihorel': 'dans les quartiers pavillonnaires comme dans les petites résidences', 'Isneauville': 'dans les nouveaux lotissements comme dans le vieux bourg', 'Mont-Saint-Aignan': 'des quartiers proches du campus aux rues pavillonnaires', 'Déville-lès-Rouen': 'dans les rues de la vallée comme sur les coteaux', 'Maromme': 'du centre aux quartiers des hauteurs', 'Notre-Dame-de-Bondeville': 'en fond de vallée comme sur les pentes', 'Le Houlme': 'dans le bourg et les maisons au bord du Cailly', 'Canteleu': "de Croisset, au bord de la Seine, jusqu'au plateau", 'Sotteville-lès-Rouen': 'des rues de maisons de cheminots du centre aux quartiers proches des voies ferrées', 'Le Petit-Quevilly': "des rues en brique du centre jusqu'aux abords de la Chartreuse Saint-Julien", 'Le Grand-Quevilly': 'des pavillons aux résidences des années 1960 et 1970', 'Saint-Étienne-du-Rouvray': 'du centre au Madrillet', 'Oissel': 'du centre-ville aux maisons en lisière de forêt', 'Petit-Couronne': 'du bourg aux quartiers en lisière de forêt', 'Grand-Couronne': 'du centre aux Essarts', 'Elbeuf': 'du centre-ville en brique aux quartiers des hauteurs', 'Caudebec-lès-Elbeuf': 'du centre aux quartiers proches de la Seine', 'Saint-Aubin-lès-Elbeuf': 'le long des quais comme dans les quartiers pavillonnaires', "Pont-de-l'Arche": 'dans le centre ancien comme dans les lotissements autour', 'Val-de-Reuil': 'dans les quartiers de la ville nouvelle comme dans les lotissements plus récents', 'Louviers': 'du centre ancien aux quartiers pavillonnaires', 'Les Andelys': 'du Grand Andely au Petit Andely, au bord de la Seine'}

def km(c):
    la, lo = C[c][0], C[c][1]
    d = math.hypot((la - HOME[0]) * 111, (lo - HOME[1]) * 111 * math.cos(math.radians(49.4)))
    return max(2, round(d * 1.3))  # distance routiere estimee

def near(c, n=4):
    return sorted((x for x in C if x != c), key=lambda x: (C[x][0]-C[c][0])**2 + ((C[x][1]-C[c][1])*0.65)**2)[:n]

# activite: (slug, nom, nom court pour titre, image, page hub, conseils par tag, intro expertise, faq specifique)
S = {
 "fenetres": ("Fenêtres", "Fenêtres", "fenetre", "/fenetres.html", {
   "brique": "Dans une maison de ville en brique, nous privilégions souvent la pose en dépose totale : on retire l'ancien dormant pour garder un maximum de clair de jour, puis on refait l'appui et les tableaux proprement. Le PVC ou l'alu avec petits bois ou couleur sombre respectent l'aspect de la façade.",
   "pavillon": "Sur un pavillon des années 1970 à 2000, la rénovation sur dormant existant permet de changer toutes les fenêtres en une à deux journées, sans abîmer les plâtres. Le double vitrage à isolation renforcée est le meilleur compromis entre confort et budget.",
   "rural": "Sur une maison avec terrain, les ouvertures sont souvent nombreuses et de tailles différentes : chaque fenêtre est mesurée sur place et fabriquée sur mesure, y compris les châssis de grenier ou de dépendance.",
   "patrimoine": "Sur un bâti ancien ou en abords de monument protégé, le choix du matériau, des petits bois et de la couleur peut être encadré. Le bois ou l'alu à profils fins gardent le caractère de la façade ; nous vous aidons à préparer la déclaration préalable en mairie.",
   "recent": "Les logements des années 1960 à 1980 ont souvent des fenêtres alu sans rupture de pont thermique ou un PVC de première génération : condensation, courants d'air et vitrages qui jaunissent. Le remplacement apporte un gain de confort immédiat.",
   "bruit": "Près des grands axes et des voies ferrées, nous proposons un vitrage acoustique asymétrique et une pose étanche à l'air : c'est souvent là que se joue le calme dans les chambres.",
   "vent": "Sur le plateau et les coteaux, les façades exposées prennent le vent et la pluie de face. Une pose soignée des joints et des appuis, avec un vitrage à isolation renforcée, évite les infiltrations et les sensations de froid.",
   "seine": "Près de la Seine ou de l'Eure, l'air humide favorise la condensation : une bonne ventilation des menuiseries et des intercalaires de vitrage isolants limitent les traces sur les tableaux.",
  }, "Nos menuisiers posent des fenêtres PVC, alu et bois depuis 30 ans autour de Rouen, en rénovation comme en neuf, avec des menuiseries fabriquées en France.",
  ("Faut-il une autorisation pour changer ses fenêtres à {c} ?", "Si l'aspect de la façade change (matériau, couleur, découpe), une déclaration préalable est demandée en mairie de {c}. À l'identique, elle n'est généralement pas nécessaire. Nous vous indiquons la démarche lors de la visite.")),
 "portes-entree": ("Porte d'entrée", "Porte d'entrée", "porte", "/portes-entree.html", {
   "brique": "Sur une maison de ville donnant sur la rue, la porte d'entrée est la première protection : nous conseillons une serrure multipoints et un vitrage feuilleté, avec un modèle qui s'accorde à la brique.",
   "pavillon": "Sur un pavillon, la porte d'origine est souvent mal isolée en bas et sur les côtés. Une porte alu ou PVC à isolation renforcée supprime les courants d'air de l'entrée.",
   "rural": "Pour une maison isolée ou en campagne, la sécurité prime : porte renforcée, serrure multipoints certifiée et éclairage du perron sont nos premiers conseils.",
   "patrimoine": "Sur une façade ancienne, nous proposons des portes bois ou alu au dessin classique (moulures, imposte vitrée) pour garder le caractère de la maison.",
   "recent": "Les portes des années 1960 à 1980 ferment souvent mal et isolent peu : le remplacement améliore à la fois la sécurité et le confort de l'entrée.",
   "bruit": "Sur une rue passante, une porte à âme isolante et à joints périphériques réduit nettement le bruit qui entre dans le couloir.",
   "vent": "Sur une façade exposée au vent, une porte bien réglée avec seuil isolé et joints doubles évite les sifflements et l'air froid au sol.",
   "seine": "En zone humide, l'alu et le PVC ne gonflent pas : la porte ferme aussi bien l'hiver que l'été, sans frotter.",
  }, "Nous posons des portes d'entrée alu, bois et PVC, ainsi que des portes blindées, avec des serrures de qualité et une pose réglée au millimètre.",
  ("Combien de temps dure la pose d'une porte d'entrée à {c} ?", "La pose se fait en général dans la journée, après une visite de mesure à {c} et un devis gratuit remis sous 48 h.")),
 "porte-garage": ("Porte de garage", "Porte de garage", "garage", "/porte-garage.html", {
   "brique": "Dans les rues de maisons mitoyennes, le garage donne souvent directement sur le trottoir : la porte enroulable s'ouvre sans débord sur la rue, idéale quand la place manque.",
   "pavillon": "Sur un pavillon, le garage sert aussi de cellier ou d'atelier : une porte sectionnelle isolée et motorisée garde la chaleur et s'ouvre depuis la voiture.",
   "rural": "Pour un garage de grande largeur ou une dépendance, nous fabriquons sur mesure et proposons une motorisation avec télécommande et commande de secours.",
   "patrimoine": "Sur une dépendance ancienne, une porte sectionnelle au décor bois ou une porte battante garde l'aspect d'origine tout en apportant le confort de la motorisation.",
   "recent": "Les vieilles basculantes des années 1970-1980 sont lourdes et mal isolées : la remplacer par une sectionnelle ou une enroulable libère le plafond et le devant du garage.",
   "bruit": "Une porte motorisée silencieuse et bien isolée limite aussi le bruit de la rue quand le garage communique avec la maison.",
   "vent": "Sur le plateau, les portes de garage subissent le vent : nous choisissons des lames et des coulisses renforcées pour éviter les claquements.",
   "seine": "Près de l'eau, nous choisissons des matériaux et des quincailleries qui résistent à l'humidité et à la corrosion.",
  }, "Portes de garage enroulables, sectionnelles et battantes, avec motorisation : nous dimensionnons chaque porte selon votre garage et votre usage.",
  ("Peut-on motoriser une porte de garage existante à {c} ?", "C'est parfois possible selon le modèle et son état. Nous vérifions sur place à {c} et vous proposons la solution la plus durable.")),
 "portails": ("Portail et clôture", "Portail et clôture", "portail", "/portails.html", {
   "brique": "Devant une maison de ville, l'espace est compté : portail coulissant ou portillon sur mesure, souvent assortis à la porte d'entrée pour une façade homogène.",
   "pavillon": "Sur un pavillon, l'ensemble portail, portillon et clôture se pense d'un coup : mêmes coloris, même dessin, motorisation du portail et boîte aux lettres intégrée.",
   "rural": "Sur un grand terrain, la longueur de clôture et la largeur d'entrée demandent un vrai métrage : nous calculons les poteaux et les fondations pour un ensemble qui dure.",
   "patrimoine": "Pour une maison ancienne, nous proposons des portails au dessin traditionnel (barreaudage, grilles) en alu ou en bois, dans le respect des règles locales.",
   "recent": "Les vieux portails acier rouillés ou les clôtures grillagées fatiguées se remplacent par un ensemble alu sans entretien.",
   "bruit": "Une clôture pleine en alu ou en lames composites crée un écran visuel et atténue une partie du bruit de la route.",
   "vent": "Sur le plateau, une clôture pleine prend beaucoup de vent : nous adaptons les poteaux, les scellements ou choisissons des lames ajourées.",
   "seine": "En zone humide, l'aluminium thermolaqué ne rouille pas et garde son aspect sans peinture.",
  }, "Portails battants ou coulissants, portillons et clôtures alu, bois ou PVC, avec motorisation : un ensemble fabriqué sur mesure et posé par nos équipes.",
  ("Faut-il déclarer une clôture ou un portail à {c} ?", "Selon le plan local d'urbanisme, une déclaration préalable peut être demandée à la mairie de {c}. Nous vous aidons à vérifier avant les travaux.")),
 "stores": ("Store banne", "Store banne", "store", "/stores.html", {
   "brique": "Sur une petite cour ou une terrasse de maison de ville, un store banne compact ou un store coffre se fixe en façade sans emprise au sol.",
   "pavillon": "Pour la terrasse d'un pavillon, un store banne coffre motorisé avec capteur vent protège la toile et s'utilise d'un geste.",
   "rural": "Pour une grande terrasse, nous dimensionnons l'avancée et la largeur du store, ou proposons une pergola si l'ombre doit couvrir toute la surface.",
   "patrimoine": "Sur une façade ancienne, le coloris de la toile et du coffre se choisit pour rester discret et en accord avec la maison.",
   "recent": "Les stores anciens à bras visibles et toile délavée se remplacent par un store coffre qui protège la toile une fois fermé.",
   "bruit": "Un store banne rend la terrasse agréable même en ville ; associé à des moustiquaires, il permet de garder les fenêtres ouvertes l'été.",
   "vent": "Sur le plateau et les coteaux exposés, un capteur vent qui replie le store automatiquement est indispensable.",
   "seine": "Près de l'eau, une toile traitée contre l'humidité et les moisissures garde ses couleurs plus longtemps.",
  }, "Stores bannes, stores coffres, moustiquaires et pergolas : nous posons des protections solaires fabriquées sur mesure pour votre terrasse.",
  ("Un store banne résiste-t-il au vent à {c} ?", "Un store se replie quand le vent forcit. Nous conseillons à {c} un capteur vent qui le referme automatiquement.")),
 "volets": ("Volets roulants et battants", "Volets", "volets", "/volets.html", {
   "brique": "Sur une maison de ville, le volet roulant à coffre intérieur ou en rénovation se pose sans toucher à la façade en brique et renforce la sécurité côté rue.",
   "pavillon": "Sur un pavillon, motoriser les volets roulants existants ou les remplacer par des volets solaires évite les sangles cassées et les tirages de câbles.",
   "rural": "Pour une maison isolée, des volets roulants en alu avec verrouillage automatique ou des volets battants pleins renforcent la sécurité en votre absence.",
   "patrimoine": "Sur une façade ancienne, les volets battants bois ou alu à lames ou persiennés gardent le cachet de la maison.",
   "recent": "Les volets roulants des années 1970-1980 à sangle ou en PVC fatigué se motorisent ou se remplacent sans gros travaux.",
   "bruit": "Un volet roulant fermé ajoute une couche d'isolation acoustique la nuit, appréciable près des voies passantes.",
   "vent": "Sur le plateau, les lames alu et les coulisses renforcées tiennent mieux face aux rafales que les lames PVC légères.",
   "seine": "En zone humide, les lames alu et les moteurs bien protégés évitent les blocages et la corrosion.",
  }, "Volets roulants, battants et persiennés, motorisation et dépannage : nous posons et réparons vos volets.",
  ("Dépannez-vous les volets roulants à {c} ?", "Oui, nous intervenons à {c} pour le dépannage de volets roulants. Appelez le " + TEL + " pour décrire la panne.")),
 "menuisier-exterieur": ("Menuisier extérieur", "Menuisier extérieur", "fenetres2", "/menuisier-exterieur.html", {
   "brique": "Sur une maison de ville en brique, nous traitons souvent fenêtres, porte d'entrée et volets ensemble pour une façade cohérente et une seule intervention.",
   "pavillon": "Sur un pavillon, une rénovation complète des menuiseries extérieures (fenêtres, volets, porte, garage) se planifie en un seul chantier avec un interlocuteur unique.",
   "rural": "Sur une maison avec terrain, nous intervenons aussi à l'extérieur : portail, clôture, carport et pergola, en plus des menuiseries de la maison.",
   "patrimoine": "Sur un bâti ancien, chaque menuiserie extérieure est choisie pour respecter la façade, avec le bon matériau et la bonne teinte.",
   "recent": "Dans les logements des années 1960 à 1980, remplacer l'ensemble des menuiseries extérieures améliore l'isolation, la sécurité et l'aspect de la maison.",
   "bruit": "Près des axes passants, fenêtres acoustiques, porte isolante et volets roulants travaillent ensemble pour le calme intérieur.",
   "vent": "Sur une maison exposée au vent, nous soignons l'étanchéité de chaque menuiserie extérieure, des appuis aux coulisses.",
   "seine": "En zone humide, nous privilégions alu et PVC et des quincailleries résistantes à la corrosion pour toutes les menuiseries extérieures.",
  }, "Menuisier extérieur depuis 30 ans : fenêtres, portes, volets, portes de garage, portails, clôtures, stores et pergolas, avec un seul interlocuteur.",
  ("Faites-vous fenêtres, portes et volets en une seule fois à {c} ?", "Oui, nous regroupons les travaux dans un seul devis et un seul planning à {c}, avec nos propres poseurs.")),
}

exec(open(os.path.join(HERE, "tags_data.py"), encoding="utf-8").read())
for _k, _v in NEWTIPS.items(): S[_k][4].update(_v)
INTROS = [
 "{n} à {c} : {nom} fabrique et pose sur mesure, depuis son atelier situé à environ {k} km.",
 "Vous cherchez un professionnel pour vos {nl} à {c} ? Notre atelier d'Amfreville-la-Mi-Voie est à environ {k} km.",
 "Pour vos {nl} à {c}, nos menuisiers interviennent depuis Amfreville-la-Mi-Voie, à environ {k} km.",
]
NOM = "Renov'Pro Habitat"

def pick(lst, key):
    return lst[int(hashlib.md5(key.encode()).hexdigest(), 16) % len(lst)]

def title_fit(*opts):
    for t in opts:
        if len(t) <= 62: return t
    return opts[-1][:62]

LOCAL_URLS = []
REVIEWS_END = reviews_block

def local_page(sk, c):
    n, short, im, hub, tips, expert, fq = S[sk]
    la, lo, sect, hab, tags = C[c]
    k = km(c)
    path = f"/{sk}-{slug2(c)}.html"
    LOCAL_URLS.append(path)
    nl = n.lower() if sk != "menuisier-exterieur" else "menuiseries extérieures"
    title = title_fit(f"{short} à {c} : pose sur mesure | Renov'Pro", f"{short} à {c} | Renov'Pro Habitat", f"{short} à {c}")
    desc = f"{n} à {c} ({sect}) : fabrication sur mesure et pose par nos menuisiers, atelier à {k} km. Devis gratuit sous 48 h, {TEL}."
    tg = TAGS[c]
    i = list(S).index(sk)
    j = (i + int(hashlib.md5(c.encode()).hexdigest(), 16)) % 3
    t1, t2, t3 = tips[tg[j]], tips[tg[(j + 1) % 3]], tips[tg[(j + 2) % 3]]
    rep = pick([f"Nous posons vos {nl} partout à {c}, {REP[c]}.", f"À {c}, nos menuisiers interviennent {REP[c]}.", f"De la visite à la pose, nous travaillons partout à {c}, {REP[c]}."], path + "r")
    faqs = [(f"Intervenez-vous à {c} pour vos {nl} ?", f"Oui. Notre atelier d'Amfreville-la-Mi-Voie est à environ {k} km de {c} ; nos menuisiers s'y déplacent pour la visite, les mesures et la pose."),
            (fq[0].format(c=c), fq[1].format(c=c)),
            (f"Le devis est-il gratuit à {c} ?", "Oui, la visite et le devis sont gratuits, remis sous 48 h, sans engagement."),
            (f"Qui réalise la pose à {c} ?", "Nos propres menuisiers qualifiés, de la prise de mesures aux finitions, avec un service après-vente réactif.")]
    b = head(title, desc, path, ld(LB, faq_ld(faqs), bc_ld([("Accueil", "/"), (n, hub), (c, path)]))) + header()
    b += f'<section class="phero" style="--bg:url({IMG[im]})"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › <a href="{hub}">{e(n)}</a> › {e(c)}</nav><h1>{e(n)} à {e(c)}</h1><p class="lead">{e(pick(INTROS, path).format(n=n, c=c, nom=NOM, k=k, nl=nl))}</p><a class="btn call-big" href="tel:{TELH}">Appeler le {TEL}</a> <a class="btn btn-o light" href="/contact.html#devis">Devis gratuit</a></div></section>'
    b += f'''<section class="sec"><div class="wrap two"><div><h2>{e(n)} à {e(c)} : ce qu'il faut savoir</h2><p><strong>{e(hab)}</strong> {e(rep)}</p><p>{e(t1)}</p><p>{e(t2)}</p><p>{e(t3)}</p><p>{e(expert)}</p></div>
<div><table class="tb"><tr><th>Repère</th><th>À {e(c)}</th></tr><tr><td>Secteur</td><td>{e(sect)}</td></tr><tr><td>Distance de l'atelier</td><td>environ {k} km</td></tr><tr><td>Visite et mesures</td><td>Gratuites, sur rendez-vous</td></tr><tr><td>Devis</td><td>Sous 48 h, sans engagement</td></tr><tr><td>Pose</td><td>Nos menuisiers, pas de sous-traitance</td></tr><tr><td>Fabrication</td><td>Française, sur mesure</td></tr><tr><td>Label</td><td>Qualibat RGE</td></tr></table>
<p class="cta-row"><a class="btn" href="tel:{TELH}">{TEL}</a></p></div></div></section>'''
    sv = {x[0]: x for x in SERVICES}.get(sk)
    if sv:
        b += f'<section class="sec alt"><div class="wrap"><h2>{e(sv[5])}</h2><p>{e(sv[6])}</p><table class="tb"><tr><th>Option</th><th>À retenir</th></tr>' + "".join(f"<tr><td>{e(a)}</td><td>{e(d)}</td></tr>" for a, d in sv[7]) + '</table></div></section>'
    b += steps_block()
    others = "".join(f'<a href="/{s}-{slug2(c)}.html">{e(S[s][0])} à {e(c)}</a>' for s in S if s != sk)
    nb = "".join(f'<a href="/{sk}-{slug2(x)}.html">{e(short)} à {e(x)}</a>' for x in near(c))
    b += f'<section class="sec alt"><div class="wrap"><h2>Nos autres menuiseries à {e(c)}</h2><div class="chips">{others}<a href="/{slug2(c)}.html">Menuisier à {e(c)}</a></div><h2>{e(short)} près de {e(c)}</h2><div class="chips">{nb}</div></div></section>'
    b += faq_block(faqs) + REVIEWS_END() + footer()
    write(path, b)

def commune_page(c):
    la, lo, sect, hab, tags = C[c]
    k = km(c)
    path = f"/{slug2(c)}.html"
    LOCAL_URLS.append(path)
    title = title_fit(f"Menuisier à {c} : fenêtres, volets, portes | Renov'Pro", f"Menuisier à {c} | Renov'Pro Habitat", f"Menuisier à {c}")
    faqs = [(f"Où êtes-vous situés par rapport à {c} ?", f"Notre atelier est au 177 route de Paris à Amfreville-la-Mi-Voie, à environ {k} km de {c}."),
            (f"Quelles menuiseries posez-vous à {c} ?", "Fenêtres, portes d'entrée, portes de garage, volets, portails, clôtures, stores bannes et pergolas."),
            ("Le devis est-il gratuit ?", "Oui, visite et devis gratuits, remis sous 48 h.")]
    b = head(title, f"Menuisier à {c} depuis 30 ans : fenêtres, portes, volets, portails et stores sur mesure. Atelier à {k} km, devis gratuit sous 48 h.", path, ld(LB, faq_ld(faqs), bc_ld([("Accueil", "/"), ("Zones", "/zones.html"), (c, path)]))) + header()
    b += f'<section class="phero" style="--bg:url({IMG["volets"]})"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › <a href="/zones.html">Zones</a> › {e(c)}</nav><h1>Menuisier à {e(c)}</h1><p class="lead">Fenêtres, portes, volets, portes de garage, portails et stores sur mesure à {e(c)}, posés par nos menuisiers depuis notre atelier à environ {k} km.</p><a class="btn call-big" href="tel:{TELH}">Appeler le {TEL}</a> <a class="btn btn-o light" href="/contact.html#devis">Devis gratuit</a></div></section>'
    tips = " ".join(S["menuisier-exterieur"][4][t] for t in TAGS[c][:2])
    b += f'<section class="sec"><div class="wrap"><h2>Votre menuisier à {e(c)}, {e(sect)}</h2><p><strong>{e(hab)}</strong></p><p>{e(tips)}</p></div></section>'
    b += f'<section class="sec alt"><div class="wrap"><h2>Nos menuiseries à {e(c)}</h2><div class="chips big">' + "".join(f'<a href="/{s}-{slug2(c)}.html">{e(S[s][0])} à {e(c)}</a>' for s in S) + '</div></div></section>'
    b += faq_block(faqs) + REVIEWS_END() + footer()
    write(path, b)

for c in C:
    commune_page(c)
    for sk in S:
        local_page(sk, c)

# page hub menuisier exterieur
_p = "/menuisier-exterieur.html"
LOCAL_URLS.append(_p)
_f = [("Que fait un menuisier extérieur ?", "Il fabrique et pose les menuiseries de l'enveloppe de la maison : fenêtres, portes, volets, portes de garage, portails, clôtures et protections solaires."),
      ("Intervenez-vous autour de Rouen ?", "Oui, sur les plateaux Est, Nord et Ouest, la rive gauche, la boucle d'Elbeuf, Louviers, Val-de-Reuil et Les Andelys.")]
_b = head("Menuisier extérieur à Rouen : fenêtres, portes | Renov'Pro", "Menuisier extérieur près de Rouen depuis 30 ans : fenêtres, portes, volets, garage, portails, stores. Devis gratuit sous 48 h.", _p, ld(LB, faq_ld(_f))) + header()
_b += f'<section class="phero" style="--bg:url({IMG["fenetres2"]})"><div class="wrap"><nav class="bc"><a href="/">Accueil</a> › Menuisier extérieur</nav><h1>Menuisier extérieur à Rouen</h1><p class="lead">{e(S["menuisier-exterieur"][5])}</p><a class="btn call-big" href="tel:{TELH}">Appeler le {TEL}</a></div></section>'
_b += '<section class="sec"><div class="wrap"><h2>Menuisier extérieur près de chez vous</h2><div class="chips big">' + "".join(f'<a href="/menuisier-exterieur-{slug2(c)}.html">{e(c)}</a>' for c in C) + '</div></div></section>'
_b += faq_block(_f) + REVIEWS_END() + footer()
write(_p, _b)
