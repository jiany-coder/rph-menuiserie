# Renov'Pro Habitat : brief de reprise du site (Next Business)

Client : Renov'Pro Habitat (l'Expert Fenêtre), menuiserie, 177 route de Paris, 76920 Amfreville-la-Mi-Voie.
Tél. fixe : 02 35 52 01 00. Site actuel : https://www.renovprohabitat.com (Duda, photos sur le-de.cdn-website.com).
Google : 4,2/5 sur 49 avis. Qualibat RGE, réseau L'Expert Fenêtre, 30 ans, 6 menuisiers, devis gratuit sous 48 h.

## Fichiers
- build.py : générateur. Lancer `NOINDEX=1 python3 build.py` (prépublication, non indexée) ou `python3 build.py` (mise en ligne réelle). Sortie dans dist/.
- local.py : pages locales (activité x commune + « Menuisier à <commune> » + hub menuisier extérieur).
- tags_data.py : conseils et étiquettes par commune qui rendent chaque page unique.
- styles.css, app.js : design (À REFAIRE, voir plus bas).

## DESIGN : refonte faite (palette du brief : marine #123B63, bleu #1976B9, turquoise #09B8AD, gris #F3F6F9, rouge #E52D35 en accent ; Manrope ; logo dans assets/)
Ancienne section, gardée pour mémoire :
Demande du client : copie FIDÈLE de son site actuel. Mêmes couleurs, même logo, mêmes polices, mêmes photos, mêmes sections dans le même ordre.
- Les couleurs actuelles de styles.css (bleu nuit #0f1a24, orange #e8742a, Montserrat/Inter) sont des SUPPOSITIONS : à remplacer.
- Ouvrir renovprohabitat.com, relever : couleurs exactes (en-tête, boutons, titres, fonds, pied de page), polices, logo, style des cartes, boutons et sections. Puis caler styles.css dessus.
- Garder toutes ses photos (déjà référencées dans build.py, dict IMG, GALERIE, PARTENAIRES).
- Pas de 3D, pas d'effets, pas de « site IA ». Comparer en captures bureau et mobile avec l'original avant de livrer.

## MOBILE (demandé par le client, à garder)
- Barre fixe en bas : Appeler / Devis gratuit.
- Gros bouton « Appeler le 02 35 52 01 00 » en haut de l'accueil.
- Formulaire de devis court sur le premier écran (nom, téléphone, projet).
- Formulaire de contact complet aussi sur l'accueil.
- Avis Google bien visibles, et un bloc d'avis à la FIN de chaque page.
- Inspiration responsive et avis : HV Toiture, Color Pro, bogeyrenovation.fr.

## SEO (fait, à garder)
- Ses pages existantes gardées, pages ajoutées.
- Activités prioritaires : fenêtres, portes d'entrée, portes de garage, portails et clôtures, stores, volets, menuisier / menuisier extérieur. Chacune a une page par commune.
- 35 communes : plateau Est, plateau Nord, plateau Ouest, rive gauche (Sotteville, Petit et Grand-Quevilly, Saint-Étienne-du-Rouvray, Oissel, Couronne), boucle d'Elbeuf, Pont-de-l'Arche, Val-de-Reuil, Louviers, Les Andelys.
- Chaque page doit rester DIFFÉRENTE (pas interchangeable, consigne Google) : habitat de la commune, quartiers, distance de l'atelier, 3 conseils d'expert selon le bâti, FAQ propre. Similarité mesurée : 43 % en moyenne, 80 % maximum entre deux pages d'une même activité.
- Titres de 62 caractères max, JSON-LD (LocalBusiness, FAQPage, BreadcrumbList), sitemap, robots.txt, llms.txt, send.php (pot de miel).
- Aucun tiret cadratin ni demi-cadratin dans les textes.

## À fournir par le client
Avis Google supplémentaires (6 à 8, idéalement avec commune ou produit), photos de chantiers réels avec la ville, nom du gérant, SIRET, mentions légales, adresse mail de réception des devis (send.php).

## Mise en ligne de prépublication
Dépôt GitHub public jiany-coder/rph-menuiserie, puis Cloudflare Pages (https://rph-menuiserie.pages.dev), build `NOINDEX=1 python3 build.py`, sortie dist. Envoi des fichiers via Chrome (page upload de GitHub). Jamais de lien claude.ai montré au client.
