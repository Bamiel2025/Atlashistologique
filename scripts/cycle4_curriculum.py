# -*- coding: utf-8 -*-
"""Définition pédagogique des 33 unités SVT Cycle 4 (5e, 4e, 3e) et du lexique.

Chaque unité référence directement les pages slideview / EM-view de
www.HistologyGuide.org (T. Clark Brelje & Robert L. Sorenson, Univ. of Minnesota)
avec plusieurs objectifs (vue d'ensemble, tissu, cellules, microscopie électronique).
"""
from __future__ import annotations

THEMES = [
    {"id": "cellule", "label": "La cellule, unité du vivant", "short": "Cellule & division", "color": "#0F766E", "icon": "🔬"},
    {"id": "effort", "label": "Effort, respiration et sang", "short": "Effort & sang", "color": "#BE123C", "icon": "❤️"},
    {"id": "digestion", "label": "Digestion et filtration", "short": "Digestion & rein", "color": "#B45309", "icon": "🍽️"},
    {"id": "nerveux", "label": "Système nerveux et sens", "short": "Nerveux & sens", "color": "#1D4ED8", "icon": "⚡"},
    {"id": "reproduction", "label": "Reproduction humaine", "short": "Reproduction", "color": "#7E22CE", "icon": "🧬"},
    {"id": "immunite", "label": "Défense immunitaire", "short": "Immunité & peau", "color": "#047857", "icon": "🛡️"},
]

LEXIQUE = [
    {"term": "Cellule", "def": "Plus petite brique vivante d'un être vivant : elle possède une membrane, du cytoplasme et (presque toujours) un noyau.", "units": ["cellule-animale", "epithelium-tissu", "cellule-vegetale-mitose"]},
    {"term": "Membrane plasmique", "def": "Enveloppe souple qui délimite la cellule et contrôle les échanges avec l'extérieur.", "units": ["cellule-animale", "epithelium-tissu"]},
    {"term": "Noyau", "def": "Compartiment central de la cellule qui contient l'ADN (le programme génétique).", "units": ["cellule-animale", "mitose-animale", "moelle-neurone"]},
    {"term": "Paroi végétale", "def": "Enveloppe rigide entourant la membrane des cellules végétales, donnant sa tenue à la plante.", "units": ["cellule-vegetale-mitose"]},
    {"term": "Chromosome", "def": "Bâtonnet d'ADN condensé visible uniquement lorsque la cellule se divise.", "units": ["cellule-vegetale-mitose", "mitose-animale"]},
    {"term": "Mitose", "def": "Division d'une cellule mère en deux cellules filles génétiquement identiques.", "units": ["cellule-vegetale-mitose", "mitose-animale"]},
    {"term": "Épithélium", "def": "Tissu formé de cellules serrées les unes contre les autres qui tapisse ou protège un organe (peau, intestin, trachée...).", "units": ["epithelium-tissu", "trachee-cils", "peau-barriere"]},
    {"term": "Fibre musculaire", "def": "Cellule allongée capable de se raccourcir (se contracter) pour produire un mouvement ou propulser le sang.", "units": ["muscle-squelettique", "muscle-cardiaque", "muscle-lisse"]},
    {"term": "Sarcomère", "def": "Plus petite unité contractile de la fibre musculaire, responsable des rayures (stries) visibles au microscope.", "units": ["muscle-squelettique", "muscle-cardiaque"]},
    {"term": "Alvéole pulmonaire", "def": "Minuscule sac d'air au fond des poumons, à paroi très fine, où le dioxygène passe dans le sang.", "units": ["poumon-alveoles"]},
    {"term": "Cils vibratiles", "def": "Microscopiques poils mobiles sur les cellules de la trachée qui évacuent poussières et microbes piégés dans le mucus.", "units": ["trachee-cils"]},
    {"term": "Artère / Veine", "def": "Une artère part du cœur (paroi épaisse et élastique) ; une veine ramène le sang au cœur (paroi plus mince).", "units": ["artere-veine", "atherosclerose"]},
    {"term": "Athérosclérose", "def": "Dépôt de graisses (plaque d'athérome) dans la paroi d'une artère qui rétrécit le passage du sang.", "units": ["atherosclerose"]},
    {"term": "Globule rouge (hématie)", "def": "Cellule du sang sans noyau qui transporte le dioxygène des poumons vers les organes.", "units": ["frottis-sanguin", "globules-blancs"]},
    {"term": "Plaquette sanguine", "def": "Minuscule fragment de cellule dans le sang qui colmate les brèches des vaisseaux (coagulation).", "units": ["frottis-sanguin"]},
    {"term": "Villosité intestinale", "def": "Repli en doigt de gant de l'intestin grêle qui multiplie la surface d'absorption des nutriments.", "units": ["intestin-villosites"]},
    {"term": "Glomérule (rein)", "def": "Pelote de fins capillaires dans le rein qui filtre le sang pour fabriquer l'urine.", "units": ["rein-glomerule"]},
    {"term": "Îlot de Langerhans", "def": "Amas de cellules du pancréas qui libèrent des hormones (comme l'insuline) dans le sang pour réguler le sucre.", "units": ["pancreas-ilots"]},
    {"term": "Neurone", "def": "Cellule nerveuse (corps cellulaire + dendrites + axone) qui reçoit et transmet des messages nerveux.", "units": ["cerveau-cortex", "cervelet-purkinje", "moelle-neurone"]},
    {"term": "Nerf", "def": "Faisceau de très nombreux prolongements nerveux (axones) qui relie le cerveau ou la moelle aux organes.", "units": ["nerf-myeline"]},
    {"term": "Gaine de myéline", "def": "Enveloppe isolante autour de certains axones qui accélère la propagation du message nerveux.", "units": ["nerf-myeline"]},
    {"term": "Synapse", "def": "Zone de contact entre un neurone et une autre cellule (neurone ou muscle) où le message passe par messager chimique.", "units": ["synapse-jonction"]},
    {"term": "Rétine", "def": "Membrane au fond de l'œil contenant les cellules photoréceptrices qui transforment la lumière en message nerveux.", "units": ["oeil-retine"]},
    {"term": "Cochlée", "def": "Organe en spirale de l'oreille interne qui transforme les vibrations sonores en messages nerveux auditifs.", "units": ["oreille-cochlee"]},
    {"term": "Follicule ovarien & ovule", "def": "Petit sac de l'ovaire qui nourrit et protège l'ovule (cellule reproductrice femelle) jusqu'à l'ovulation.", "units": ["ovaire-follicule"]},
    {"term": "Muqueuse utérine (endomètre)", "def": "Couche interne de l'utérus qui s'épaissit à chaque cycle pour accueillir un éventuel embryon (sinon : règles).", "units": ["uterus-muqueuse"]},
    {"term": "Tube séminifère & spermatozoïde", "def": "Fin tube du testicule où sont produits en continu les spermatozoïdes (cellules reproductrices mâles).", "units": ["testicule-tubes"]},
    {"term": "Placenta", "def": "Organe d'échanges entre le sang maternel et le sang du fœtus (O₂, nutriments, déchets) sans mélange direct des sangs.", "units": ["placenta-echanges"]},
    {"term": "Épiderme / Derme", "def": "Deux couches de la peau : l'épiderme serré en surface bloque les microbes ; le derme en dessous contient vaisseaux et nerfs.", "units": ["peau-barriere"]},
    {"term": "Phagocyte & Lymphocyte", "def": "Deux familles de globules blancs : les phagocytes avalent rapidement les microbes ; les lymphocytes mènent une réponse ciblée.", "units": ["globules-blancs", "ganglion-lymphatique", "moelle-thymus"]},
]

# Définition des 33 unités Cycle 4.
# Chaque vue (view) est soit :
# - kind: "overview" (vue d'ensemble du .zif)
# - kind: "poi" avec match=[regex1, regex2...] sur label/context du POI parsé
# - kind: "em" (cliché EM-view, avec pref_color=True/False)
UNITS = [
    # ================= THÈME 1 : LA CELLULE & LA DIVISION =================
    {
        "id": "cellule-animale", "num": "01",
        "title": "Cellule animale : noyau, cytoplasme et membrane",
        "subtitle": "Observer l'organisation de base d'une cellule animale",
        "theme": "cellule", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Toute cellule animale possède une <b>membrane plasmique</b> qui la délimite, un <b>cytoplasme</b> interne et un <b>noyau</b> contenant l'ADN.",
        "keywords": ["cellule", "noyau", "cytoplasme", "membrane", "organite", "animal", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-268-269-270-pancreas/01-slide-1.html",
        "hgLabel": "Explorer cette lame sur HistologyGuide.org",
        "quiz": {
            "question": "Quel compartiment très coloré au centre de la cellule contient l'ADN ?",
            "choices": ["Le noyau", "La paroi végétale", "La trachée", "Le plasma sanguin"],
            "answerIndex": 0,
            "explanation": "Les colorants basiques (violet/bleu) marquent fortement le noyau où se trouve l'ADN."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Tissu complet (pancréas H&E)", "url": "https://histologyguide.com/slideview/MHS-268-269-270-pancreas/01-slide-1.html", "kind": "overview", "page": 1, "guide": "À faible grossissement, on voit des milliers de cellules regroupées pour former un organe."},
            {"obj": "×40 Cellules", "title": "Noyaux violets et cytoplasmes roses", "url": "https://histologyguide.com/slideview/MHS-268-269-270-pancreas/01-slide-1.html", "kind": "poi", "match": ["nuclei"], "page": 1, "guide": "Repère les cercles violets (noyaux) entourés de rose (cytoplasme) et séparés par la membrane."},
            {"obj": "×40 Détail noyaux", "title": "Morphologie nucléaire (euchromatine)", "url": "https://histologyguide.com/slideview/MH-001-nuclear-morphology/01-slide-1.html", "kind": "poi", "match": ["nuclei"], "guide": "À très fort grossissement, on distingue même le nucléole à l'intérieur du noyau."},
            {"obj": "⚡ ME Couleurs", "title": "Ultrastructure d'une cellule animale (ME)", "url": "https://histologyguide.com/EM-view/EM-001-cell-structures/01-photo-1.html", "kind": "em", "pref_color": True, "guide": "Au microscope électronique, la résolution révèle le noyau (au centre) et les organites dans le cytoplasme."},
        ],
    },
    {
        "id": "epithelium-tissu", "num": "02",
        "title": "Des cellules assemblées en tissu : les épithéliums",
        "subtitle": "Comment des cellules jointives forment une surface d'échange ou de protection",
        "theme": "cellule", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Un <b>tissu</b> est un ensemble de cellules spécialisées de même fonction. Un <b>épithélium</b> est formé de cellules serrées qui tapissent les cavités et la surface du corps.",
        "keywords": ["tissu", "épithélium", "cellules jointives", "organe", "organisation", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-016-simple-epithelia/02-slide-1.html",
        "hgLabel": "Comparer les épithéliums sur HistologyGuide.org",
        "quiz": {
            "question": "Comment sont disposées les cellules d'un épithélium qui tapisse une cavité ?",
            "choices": ["Serrées les unes contre les autres sans vide", "Flottant librement dans le sang", "En longs câbles nerveux isolés", "Remplies d'air comme des alvéoles"],
            "answerIndex": 0,
            "explanation": "Les cellules épithéliales sont étroitement jointives pour former une barrière ou une surface d'échange."
        },
        "views": [
            {"obj": "×10 Tissu", "title": "Tubes bordés par un épithélium simple", "url": "https://histologyguide.com/slideview/MH-016-simple-epithelia/02-slide-1.html", "kind": "poi", "match": ["kidney", "renal corpuscles"], "guide": "Observe les anneaux rosés : chaque tube est tapissé par une couche régulière de cellules."},
            {"obj": "×40 Cellules", "title": "Cellules épithéliales aplaties (×40)", "url": "https://histologyguide.com/slideview/MH-016-simple-epithelia/02-slide-1.html", "kind": "poi", "match": ["simple squamous"], "guide": "Zoom sur la fine bordure de cellules serrées et leurs noyaux alignés."},
            {"obj": "×40 Cylindrique", "title": "Épithélium cylindrique (intestin)", "url": "https://histologyguide.com/slideview/MH-016-simple-epithelia/02-slide-3.html", "kind": "poi", "match": ["simple columnar", "absorptive", "columnar"], "guide": "D'autres épithéliums ont des cellules hautes en colonnes pour absorber les nutriments."},
            {"obj": "⚡ ME Noyau", "title": "Détail d'un noyau cellulaire en ME", "url": "https://histologyguide.com/EM-view/EM-007-nucleus/01-photo-1.html", "kind": "em", "pref_color": True, "guide": "En microscopie électronique, on voit l'enveloppe qui sépare le noyau du cytoplasme."},
        ],
    },
    {
        "id": "cellule-vegetale-mitose", "num": "03",
        "title": "Cellules végétales & division (racine d'oignon)",
        "subtitle": "Paroi végétale rigide et chromosomes lors de la division",
        "theme": "cellule", "niveau": ["5e", "3e"], "niveauLabel": "5e · 3e",
        "cours": "La cellule végétale possède une <b>paroi rigide</b> autour de sa membrane. En se divisant (<b>mitose</b>), elle transmet exactement les mêmes <b>chromosomes</b> aux deux cellules filles.",
        "keywords": ["plante", "végétal", "oignon", "racine", "paroi", "mitose", "chromosome", "5e", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-015-mitosis/01-slide-1.html",
        "hgLabel": "Explorer la racine d'oignon sur HistologyGuide.org",
        "quiz": {
            "question": "Quel élément distingue nettement une cellule végétale d'une cellule animale ?",
            "choices": ["Une paroi rigide aux bords géométriques", "L'absence de noyau", "La présence de globules rouges", "Des fibres striées contractiles"],
            "answerIndex": 0,
            "explanation": "Les cellules végétales ont une paroi rigide qui leur donne une forme rectangulaire bien alignée."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Pointe de racine végétale en croissance", "url": "https://histologyguide.com/slideview/MH-015-mitosis/01-slide-1.html", "kind": "overview", "guide": "La pointe de la racine est la zone où les cellules végétales se multiplient le plus vite."},
            {"obj": "×40 Parois & repos", "title": "Cellules rectangulaires au repos (interphase)", "url": "https://histologyguide.com/slideview/MH-015-mitosis/01-slide-1.html", "kind": "poi", "match": ["interphase"], "guide": "Repère les parois rectilignes en rectangles et le noyau rond au centre des cellules qui ne se divisent pas."},
            {"obj": "×40 Métaphase", "title": "Chromosomes alignés au centre (métaphase)", "url": "https://histologyguide.com/slideview/MH-015-mitosis/01-slide-1.html", "kind": "poi", "match": ["metaphase"], "guide": "Au centre, les bâtonnets sombres (chromosomes) s'alignent juste avant leur séparation."},
            {"obj": "×40 Séparation", "title": "Séparation en deux lots (anaphase)", "url": "https://histologyguide.com/slideview/MH-015-mitosis/01-slide-1.html", "kind": "poi", "match": ["anaphase", "telophase"], "guide": "Deux groupes identiques de chromosomes migrent chacun vers un pôle de la cellule."},
        ],
    },
    {
        "id": "mitose-animale", "num": "04",
        "title": "Division cellulaire animale : mitose et chromosomes",
        "subtitle": "Suivre les étapes clés qui conservent l'information génétique",
        "theme": "cellule", "niveau": ["3e"], "niveauLabel": "3e",
        "cours": "Avant la <b>mitose</b>, la cellule copie son ADN. Lors de la division, les <b>chromosomes</b> se condensent, s'alignent au centre puis se séparent en deux lots identiques.",
        "keywords": ["mitose", "division", "chromosome", "ADN", "génétique", "prophase", "métaphase", "anaphase", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-400-mitosis/01-slide-1.html",
        "hgLabel": "Observer les mitoses animales sur HistologyGuide.org",
        "quiz": {
            "question": "Que reçoivent les deux cellules filles à la fin d'une mitose ?",
            "choices": ["Exactement le même lot de chromosomes que la cellule mère", "La moitié seulement des chromosomes", "Aucun ADN", "Uniquement du cytoplasme sans noyau"],
            "answerIndex": 0,
            "explanation": "La mitose est une division conforme : chaque cellule fille hérite de l'intégralité du programme génétique."
        },
        "views": [
            {"obj": "×10 Ensemble", "title": "Tissu animal en multiplication active", "url": "https://histologyguide.com/slideview/MHS-400-mitosis/01-slide-1.html", "kind": "overview", "guide": "Cherche parmi les cellules normales celles dont le noyau foncé forme des filaments ou deux paquets."},
            {"obj": "×60 Prophase", "title": "1. Condensation des chromosomes (prophase)", "url": "https://histologyguide.com/slideview/MHS-400-mitosis/01-slide-1.html", "kind": "poi", "match": ["early prophase", "prometaphase"], "guide": "L'ADN se pelotonne : les chromosomes deviennent visibles sous forme de fins filaments sombres."},
            {"obj": "×60 Métaphase", "title": "2. Alignement à l'équateur (métaphase)", "url": "https://histologyguide.com/slideview/MHS-400-mitosis/01-slide-1.html", "kind": "poi", "match": ["metaphase 1", "metaphase"], "guide": "Les chromosomes doubles sont alignés bien au milieu de la cellule avant le partage."},
            {"obj": "×60 Anaphase", "title": "3. Séparation vers deux pôles (anaphase)", "url": "https://histologyguide.com/slideview/MHS-400-mitosis/01-slide-1.html", "kind": "poi", "match": ["anaphase 1", "anaphase"], "guide": "Deux lots identiques de chromosomes s'écartent pour former les deux futurs noyaux."},
        ],
    },

    # ================= THÈME 2 : EFFORT, RESPIRATION & SANG =================
    {
        "id": "muscle-squelettique", "num": "05",
        "title": "Muscle strié squelettique",
        "subtitle": "Des fibres géantes rayées qui se raccourcissent pour bouger",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Nos muscles attachés aux os sont constitués de longues <b>fibres musculaires striées</b>. Pendant l'effort, elles se contractent en consommant <b>dioxygène</b> et <b>nutriments</b>.",
        "keywords": ["muscle", "fibre", "effort", "mouvement", "bouger", "strie", "sarcomère", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-055a-skeletal-muscle/04-slide-1.html",
        "hgLabel": "Explorer le muscle squelettique sur HistologyGuide.org",
        "quiz": {
            "question": "Comment reconnaît-on une fibre musculaire squelettique en coupe longitudinale ?",
            "choices": ["Une longue fibre avec des stries transversales et des noyaux sur les bords", "Un disque rouge sans noyau", "Une boule creuse contenant un ovule", "Une cellule portant des cils vibratiles"],
            "answerIndex": 0,
            "explanation": "Les fibres musculaires squelettiques sont cylindriques, nettement striées et possèdent plusieurs noyaux en périphérie."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Coupe transversale et longitudinale", "url": "https://histologyguide.com/slideview/MH-055a-skeletal-muscle/04-slide-1.html", "kind": "overview", "guide": "À gauche les fibres sont coupées en rond (faisceaux), à droite elles sont coupées dans leur longueur."},
            {"obj": "×40 Coupe transv.", "title": "Faisceau de fibres vues en bout", "url": "https://histologyguide.com/slideview/MH-055a-skeletal-muscle/04-slide-1.html", "kind": "poi", "match": ["skeletal muscle cell"], "guide": "Chaque polygone rose est une fibre musculaire ; repère les noyaux violets plaqués contre son bord."},
            {"obj": "×40 Stries", "title": "Stries et sarcomères en longueur", "url": "https://histologyguide.com/slideview/MH-055a-skeletal-muscle/04-slide-1.html", "kind": "poi", "match": ["sarcomere", "myofibrils"], "guide": "Les fines rayures perpendiculaires (sarcomères) coulissent les unes sur les autres lors de la contraction."},
            {"obj": "⚡ ME Sarcomère", "title": "Moteur moléculaire du muscle (ME)", "url": "https://histologyguide.com/EM-view/EM-368-sarcomere/04-photo-1.html", "kind": "em", "pref_color": True, "guide": "En microscopie électronique, on voit les bandes organisées qui raccourcissent le muscle à chaque effort."},
        ],
    },
    {
        "id": "muscle-cardiaque", "num": "06",
        "title": "Muscle cardiaque (paroi du cœur)",
        "subtitle": "Un muscle strié ramifié qui bat en continu toute la vie",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Le <b>cœur</b> est un muscle creux composé de <b>fibres cardiaques</b> reliées entre elles. Richement irrigué, il propulse le sang dans tout l'organisme et bat plus vite à l'effort.",
        "keywords": ["cœur", "cardiaque", "muscle", "effort", "sang", "circulation", "pulsation", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-054-cardiac-muscle/04-slide-1.html",
        "hgLabel": "Explorer le muscle cardiaque sur HistologyGuide.org",
        "quiz": {
            "question": "Où se situe le noyau dans une cellule musculaire cardiaque (contrairement au muscle squelettique) ?",
            "choices": ["Au centre de la cellule musculaire", "Il n'y a jamais de noyau", "À l'extérieur du cœur", "Dans les alvéoles pulmonaires"],
            "answerIndex": 0,
            "explanation": "Les cellules du cœur ont un noyau central et sont reliées bout à bout pour se contracter de façon coordonnée."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Paroi musculaire du cœur", "url": "https://histologyguide.com/slideview/MH-054-cardiac-muscle/04-slide-1.html", "kind": "overview", "guide": "Le myocarde forme une paroi épaisse capable d'envoyer le sang sous pression dans les artères."},
            {"obj": "×10 Fibres en long", "title": "Réseau de fibres ramifiées", "url": "https://histologyguide.com/slideview/MH-054-cardiac-muscle/04-slide-1.html", "kind": "poi", "match": ["longitudinal section"], "guide": "Les cellules cardiaques se ramifient et s'attachent entre elles pour synchroniser chaque battement."},
            {"obj": "×40 Cellules", "title": "Noyaux centraux et stries", "url": "https://histologyguide.com/slideview/MH-054-cardiac-muscle/04-slide-1.html", "kind": "poi", "match": ["cardiac muscle cells"], "guide": "Repère le noyau violet au milieu de la fibre rose et les nombreux capillaires nourriciers autour."},
            {"obj": "⚡ ME Cœur", "title": "Mitochondries et fibres en ME", "url": "https://histologyguide.com/EM-view/EM-122-cardiac-muscle/04-photo-1.html", "kind": "em", "pref_color": True, "guide": "Le cœur contient énormément de mitochondries (centrales énergétiques) pour ne jamais fatiguer."},
        ],
    },
    {
        "id": "muscle-lisse", "num": "07",
        "title": "Muscle lisse (paroi des organes creux)",
        "subtitle": "Des contractions lentes et involontaires (intestin, vaisseaux, utérus)",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Contrairement aux muscles des membres, le <b>muscle lisse</b> n'est pas strié. Il tapisse les organes creux (tube digestif, artères, vessie) et se contracte de façon automatique.",
        "keywords": ["muscle lisse", "involontaire", "intestin", "artère", "utérus", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-053-smooth-muscle/04-slide-1.html",
        "hgLabel": "Observer le muscle lisse sur HistologyGuide.org",
        "quiz": {
            "question": "Comment se contractent les muscles lisses (paroi de l'intestin ou des artères) ?",
            "choices": ["De manière involontaire et lente", "Uniquement quand on décide de bouger un bras", "Uniquement pendant le sommeil", "Ils ne se contractent jamais"],
            "answerIndex": 0,
            "explanation": "Les muscles lisses assurent des contractions involontaires (progression des aliments, réglage du diamètre des vaisseaux)."
        },
        "views": [
            {"obj": "×10 Tissu", "title": "Couches de muscle lisse", "url": "https://histologyguide.com/slideview/MH-053-smooth-muscle/04-slide-1.html", "kind": "poi", "match": ["longitudinal section"], "guide": "On ne voit aucune rayure transversale : les cellules en fuseau sont serrées en nappes."},
            {"obj": "×40 Noyaux", "title": "Noyaux allongés en fuseau", "url": "https://histologyguide.com/slideview/MH-053-smooth-muscle/04-slide-1.html", "kind": "poi", "match": ["nuclei"], "guide": "Chaque cellule lisse possède un seul noyau allongé au centre."},
            {"obj": "⚡ ME Cellule lisse", "title": "Cellule musculaire lisse en ME", "url": "https://histologyguide.com/EM-view/EM-121-smooth-muscle/04-photo-1.html", "kind": "em", "pref_color": True, "guide": "En microscopie électronique, on voit les cellules fusiformes serrées sans stries régulières."},
        ],
    },
    {
        "id": "poumon-alveoles", "num": "08",
        "title": "Poumon : bronchiole et alvéoles pulmonaires",
        "subtitle": "La surface d'échange entre l'air inspiré et le sang",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Au fond des poumons, l'air arrive dans des millions d'<b>alvéoles</b> à paroi extrêmement fine. Le <b>dioxygène (O₂)</b> passe dans le sang et le <b>CO₂</b> est rejeté dans l'air.",
        "keywords": ["poumon", "alvéole", "bronchiole", "respirer", "respiration", "air", "dioxygène", "O2", "CO2", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-138-lung/17-slide-1.html",
        "hgLabel": "Explorer le poumon sur HistologyGuide.org",
        "quiz": {
            "question": "Pourquoi les alvéoles pulmonaires permettent-elles des échanges rapides entre l'air et le sang ?",
            "choices": ["Leur paroi est très fine, très étendue et entourée de capillaires", "Leur paroi est épaisse et cartilagineuse", "Elles sont remplies d'urine", "Elles bloquent totalement le dioxygène"],
            "answerIndex": 0,
            "explanation": "La finesse extrême de la paroi alvéolaire et l'immense surface des alvéoles facilitent le passage des gaz."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Architecture spongieuse du poumon", "url": "https://histologyguide.com/slideview/MH-138-lung/17-slide-1.html", "kind": "overview", "guide": "Le poumon ressemble à une éponge pleine de minuscules poches blanches (air) séparées par de fines cloisons."},
            {"obj": "×10 Bronchiole", "title": "Arrivée d'air : bronchiole terminale", "url": "https://histologyguide.com/slideview/MH-138-lung/17-slide-1.html", "kind": "poi", "match": ["terminal bronchioles"], "guide": "Le conduit à paroi plissée (violet) amène l'air inspiré jusque dans les grappes d'alvéoles."},
            {"obj": "×40 Alvéoles", "title": "Parois alvéolaires et capillaires", "url": "https://histologyguide.com/slideview/MH-138-lung/17-slide-1.html", "kind": "poi", "match": ["alveolar", "alveoli", "pneumocytes", "type i"], "guide": "Entre deux cavités d'air blanches, la cloison ne fait que quelques micromètres avec des globules rouges."},
            {"obj": "⚡ ME Alvéole", "title": "Barrière air-sang en ME", "url": "https://histologyguide.com/EM-view/EM-266-lung/17-photo-1.html", "kind": "em", "pref_color": True, "guide": "L'image montre l'extrême finesse de la paroi entre l'air de l'alvéole et le capillaire sanguin."},
        ],
    },
    {
        "id": "trachee-cils", "num": "09",
        "title": "Trachée : épithélium cilié et défense respiratoire",
        "subtitle": "Un tapis roulant de mucus et de cils contre les poussières et microbes",
        "theme": "effort", "niveau": ["5e", "3e"], "niveauLabel": "5e · 3e",
        "cours": "La paroi de la <b>trachée</b> est renforcée par du cartilage et tapissée de cellules à <b>cils vibratiles</b> et à <b>mucus</b> qui piègent et remontent poussières et bactéries (endommagées par le tabac).",
        "keywords": ["trachée", "cils", "mucus", "respirer", "tabac", "poussière", "barrière", "5e", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-136-trachea/17-slide-1.html",
        "hgLabel": "Observer la trachée sur HistologyGuide.org",
        "quiz": {
            "question": "Quel est le rôle des cils vibratiles et du mucus tapissant la trachée ?",
            "choices": ["Piéger et évacuer les poussières et microbes vers la gorge", "Digérer les protéines alimentaires", "Produire des globules rouges", "Filtrer l'urine"],
            "answerIndex": 0,
            "explanation": "Le mucus colle les particules et les cils battent en rythme pour nettoyer les voies respiratoires."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Coupe de trachée et anneau de cartilage", "url": "https://histologyguide.com/slideview/MH-136-trachea/17-slide-1.html", "kind": "poi", "match": ["cross-section"], "guide": "La bande bleu-violet épaisse est le cartilage qui maintient le tube ouvert pour laisser passer l'air."},
            {"obj": "×10 Muqueuse", "title": "Épithélium respiratoire en bordure", "url": "https://histologyguide.com/slideview/MH-136-trachea/17-slide-1.html", "kind": "poi", "match": ["respiratory epithelium"], "guide": "En surface vers l'air (zone blanche), une couche dense de cellules protège les voies respiratoires."},
            {"obj": "×40 Cils", "title": "Cils vibratiles et cellules à mucus", "url": "https://histologyguide.com/slideview/MH-136-trachea/17-slide-1.html", "kind": "poi", "match": ["pseudostratified columnar", "cilia", "goblet"], "guide": "Observe la fine frange de cils en haut des cellules et les poches claires remplies de mucus."},
            {"obj": "⚡ ME Cils", "title": "Cils et microvillosités en ME", "url": "https://histologyguide.com/EM-view/EM-070-respiratory-epithelium/17-photo-1.html", "kind": "em", "pref_color": True, "guide": "À très fort grossissement électronique, chaque cil apparaît comme un fin battant aligné."},
        ],
    },
    {
        "id": "artere-veine", "num": "10",
        "title": "Artère et veine : comparer leurs parois",
        "subtitle": "Pourquoi la paroi d'une artère est plus épaisse que celle d'une veine",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Une <b>artère</b> transporte le sang chassé par le cœur sous forte pression : sa paroi est <b>épaisse et élastique</b>. Une <b>veine</b> ramène le sang au cœur à faible pression : sa paroi est <b>plus mince</b>.",
        "keywords": ["artère", "veine", "vaisseau", "sang", "pression", "cœur", "circulation", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-063-carotid-artery-and-brachiocephalic-vein/09-slide-1.html",
        "hgLabel": "Comparer artère et veine sur HistologyGuide.org",
        "quiz": {
            "question": "Comment distinguer une artère d'une veine sur une coupe au microscope ?",
            "choices": ["L'artère a une paroi beaucoup plus épaisse et musclée qui garde sa forme", "La veine a une paroi osseuse rigide", "L'artère ne contient jamais de sang", "La veine transporte de l'air"],
            "answerIndex": 0,
            "explanation": "La paroi épaisse et élastique de l'artère résiste à la pression élevée du sang envoyé par le cœur."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Artère et veine côte à côte", "url": "https://histologyguide.com/slideview/MH-063-carotid-artery-and-brachiocephalic-vein/09-slide-1.html", "kind": "overview", "guide": "Compare d'un coup d'œil la forme ronde et épaisse à droite avec la paroi plus souple à gauche."},
            {"obj": "×10 Artère", "title": "Paroi épaisse de l'artère élastique", "url": "https://histologyguide.com/slideview/MH-063-carotid-artery-and-brachiocephalic-vein/09-slide-1.html", "kind": "poi", "match": ["elastic artery"], "guide": "La couche moyenne (média) est très épaisse, riche en fibres élastiques et cellules musculaires."},
            {"obj": "×40 Fibres artère", "title": "Lames élastiques de l'artère", "url": "https://histologyguide.com/slideview/MH-063-carotid-artery-and-brachiocephalic-vein/09-slide-1.html", "kind": "poi", "match": ["alternating layers", "tunica media"], "guide": "Ces couches ondulées se dilatent à chaque battement cardiaque puis restituent la pression."},
            {"obj": "×10 Veine", "title": "Paroi mince de la grosse veine", "url": "https://histologyguide.com/slideview/MH-063-carotid-artery-and-brachiocephalic-vein/09-slide-1.html", "kind": "poi", "match": ["large vein"], "guide": "La paroi veineuse est nettement plus fine car la pression sanguine y est beaucoup plus faible."},
        ],
    },
    {
        "id": "atherosclerose", "num": "11",
        "title": "Santé cardiovasculaire : l'athérosclérose",
        "subtitle": "Comprendre ce qui bouche progressivement une artère",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Une alimentation déséquilibrée, le tabac ou la sédentarité favorisent les dépôts de graisses (<b>plaques d'athérome</b>) dans la paroi des artères, réduisant l'arrivée de sang aux organes (infarctus, AVC).",
        "keywords": ["athérosclérose", "infarctus", "artère", "bouchée", "cholestérol", "tabac", "santé", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-279-280-femoral-artery/09-slide-1.html",
        "hgLabel": "Explorer l'athérosclérose sur HistologyGuide.org",
        "quiz": {
            "question": "Que provoque une plaque d'athérome dans une artère ?",
            "choices": ["Elle épaissit la paroi vers l'intérieur et rétrécit le passage du sang", "Elle transforme l'artère en bronchiole", "Elle augmente la taille des alvéoles", "Elle accélère la mitose des plantes"],
            "answerIndex": 0,
            "explanation": "La plaque s'accumule sous la paroi interne de l'artère et diminue le diamètre disponible pour la circulation sanguine."
        },
        "views": [
            {"obj": "×10 Artère atteinte", "title": "Artère fémorale rétrécie par une plaque", "url": "https://histologyguide.com/slideview/MHS-279-280-femoral-artery/09-slide-1.html", "kind": "poi", "match": ["femoral artery"], "page": 1, "guide": "La lumière (passage du sang au centre) est déformée et rétrécie par un épais bourrelet dans la paroi."},
            {"obj": "×40 Plaque", "title": "Détail de la paroi interne épaissie", "url": "https://histologyguide.com/slideview/MHS-279-280-femoral-artery/09-slide-1.html", "kind": "poi", "match": ["tunica intima"], "page": 1, "guide": "Sous la fine couche interne, des amas graisseux et fibreux se sont accumulés."},
            {"obj": "×10 Stade avancé", "title": "Rétrécissement sévère (lame suivante)", "url": "https://histologyguide.com/slideview/MHS-279-280-femoral-artery/09-slide-1.html", "kind": "poi", "match": ["femoral artery"], "page": 3, "guide": "À un stade plus avancé, le passage libre pour le sang devient très étroit et peut se boucher."},
        ],
    },
    {
        "id": "frottis-sanguin", "num": "12",
        "title": "Frottis sanguin : globules rouges et plaquettes",
        "subtitle": "Observer les cellules transportant le dioxygène dans le plasma",
        "theme": "effort", "niveau": ["5e", "3e"], "niveauLabel": "5e · 3e",
        "cours": "Le sang contient du liquide (<b>plasma</b>), de très nombreux <b>globules rouges</b> (disques roses sans noyau riches en hémoglobine pour transporter l'O₂), des <b>plaquettes</b> et des <b>globules blancs</b>.",
        "keywords": ["sang", "frottis", "globule rouge", "hématie", "plaquette", "plasma", "dioxygène", "5e", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html",
        "hgLabel": "Explorer le frottis sanguin sur HistologyGuide.org",
        "quiz": {
            "question": "Quelle cellule sanguine est de loin la plus nombreuse et n'a pas de noyau chez l'humain ?",
            "choices": ["Le globule rouge (hématie)", "Le lymphocyte", "Le neurone", "L'ovule"],
            "answerIndex": 0,
            "explanation": "Les globules rouges perdent leur noyau pour contenir davantage d'hémoglobine et transporter plus de dioxygène."
        },
        "views": [
            {"obj": "×10 Champ", "title": "Étalement d'une goutte de sang (Wright)", "url": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html", "kind": "poi", "match": ["zone of best morphology", "red blood cells"], "guide": "Des milliers de disques roses flottent dans le plasma : ce sont les globules rouges."},
            {"obj": "×60 Globules rouges", "title": "Globules rouges biconcaves (sans noyau)", "url": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html", "kind": "poi", "match": ["red blood cells"], "zoom_override": 100.0, "guide": "Chaque globule rouge a un centre plus pâle car il est plus mince au milieu (forme de disque creux)."},
            {"obj": "×60 Plaquettes", "title": "Plaquettes sanguines (coagulation)", "url": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html", "kind": "poi", "match": ["platelets"], "zoom_override": 100.0, "guide": "Cherche les minuscules points violets entre les globules rouges : ce sont les plaquettes."},
            {"obj": "⚡ ME Plaquette", "title": "Plaquette sanguine en ME", "url": "https://histologyguide.com/EM-view/EM-159-platelet/07-photo-1.html", "kind": "em", "pref_color": True, "guide": "En microscopie électronique, on observe les granules internes servant à déclencher la coagulation."},
        ],
    },
    {
        "id": "os-compact", "num": "13",
        "title": "Os compact : un tissu vivant et irrigué",
        "subtitle": "Découvrir les canaux sanguins et les cellules logées dans l'os",
        "theme": "effort", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Un os n'est pas une pierre morte : il est parcouru par des <b>vaisseaux sanguins</b> dans des canaux microscopiques (canaux de Havers) et contient des <b>cellules vivantes</b> qui renouvellent et réparent le squelette.",
        "keywords": ["os", "squelette", "ostéone", "vivant", "fracture", "vaisseau", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-044-ground-bone/05-slide-1.html",
        "hgLabel": "Explorer l'os compact sur HistologyGuide.org",
        "quiz": {
            "question": "Pourquoi une fracture osseuse parvient-elle à se réparer toute seule ?",
            "choices": ["Parce que l'os est un tissu vivant nourri par le sang et doté de cellules", "Parce que l'os est un minéral inerte", "Grâce aux stomates de l'os", "Grâce aux alvéoles osseuses"],
            "answerIndex": 0,
            "explanation": "L'os contient des vaisseaux sanguins et des cellules vivantes capables de reconstruire la matière osseuse."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Coupe transversale d'os compact", "url": "https://histologyguide.com/slideview/MH-044-ground-bone/05-slide-1.html", "kind": "overview", "guide": "L'os compact est formé de dizaines de cylindres concentriques serrés les uns contre les autres."},
            {"obj": "×10 Ostéones", "title": "Systèmes de Havers en cercles", "url": "https://histologyguide.com/slideview/MH-044-ground-bone/05-slide-1.html", "kind": "poi", "match": ["circumferential lamellae", "#1"], "guide": "Au centre de chaque cible ronde passe un canal contenant un vaisseau sanguin et un nerf."},
            {"obj": "×40 Cellules osseuses", "title": "Logettes des cellules vivantes (ostéocytes)", "url": "https://histologyguide.com/slideview/MH-044-ground-bone/05-slide-1.html", "kind": "poi", "match": ["#3", "#1"], "zoom_override": 100.0, "guide": "Les petits points noirs en anneaux sont les logettes où vivent les cellules de l'os, reliées par de fins canaux."},
        ],
    },

    # ================= THÈME 3 : DIGESTION & FILTRATION =================
    {
        "id": "intestin-villosites", "num": "14",
        "title": "Intestin grêle : villosités et absorption",
        "subtitle": "Multiplier la surface pour faire passer les nutriments dans le sang",
        "theme": "digestion", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "La paroi interne de l'<b>intestin grêle</b> forme d'innombrables replis (<b>villosités</b>) et micro-replis. Cette immense surface très fine et irriguée permet l'<b>absorption des nutriments</b> dans le sang.",
        "keywords": ["intestin", "villosité", "digestion", "nutriment", "absorption", "manger", "digérer", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-119-ileum/14-slide-1.html",
        "hgLabel": "Explorer l'intestin grêle sur HistologyGuide.org",
        "quiz": {
            "question": "À quoi servent les milliers de villosités de l'intestin grêle ?",
            "choices": ["À augmenter énormément la surface d'absorption des nutriments vers le sang", "À absorber le dioxygène de l'air", "À bloquer les rayons du soleil", "À fabriquer les spermatozoïdes"],
            "answerIndex": 0,
            "explanation": "Plus la surface de contact est grande et fine, plus les nutriments passent efficacement dans le sang."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Paroi de l'intestin grêle (iléon)", "url": "https://histologyguide.com/slideview/MH-119-ileum/14-slide-1.html", "kind": "overview", "guide": "Repère la muqueuse plissée à l'intérieur et les couches musculaires à l'extérieur qui brassent les aliments."},
            {"obj": "×10 Villosités", "title": "Replis en doigts de gant (villosités)", "url": "https://histologyguide.com/slideview/MH-119-ileum/14-slide-1.html", "kind": "poi", "match": ["villi"], "guide": "Chaque doigt de la paroi plonge dans le contenu digestif pour capter les nutriments."},
            {"obj": "×40 Cellules", "title": "Cellules absorbantes (entérocytes) et mucus", "url": "https://histologyguide.com/slideview/MH-119-ileum/14-slide-1.html", "kind": "poi", "match": ["absorptive cells"], "guide": "Une seule couche de cellules sépare la nourriture digérée des capillaires sanguins juste dessous."},
            {"obj": "⚡ ME Microvillosités", "title": "Bordure en brosse en ME", "url": "https://histologyguide.com/EM-view/EM-017-small-intestine/14-photo-1.html", "kind": "em", "pref_color": True, "guide": "Chaque cellule porte encore des milliers de microvillosités minuscules qui décuplent la surface !"},
        ],
    },
    {
        "id": "estomac-glandes", "num": "15",
        "title": "Estomac : muqueuse protectrice et sucs gastriques",
        "subtitle": "Produire de l'acide et des enzymes sans s'auto-digérer",
        "theme": "digestion", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Les glandes de la paroi de l'<b>estomac</b> libèrent un suc acide et des <b>enzymes</b> pour fragmenter les aliments. Une épaisse couche de <b>mucus</b> (colorée ici en rose vif) protège sa propre paroi.",
        "keywords": ["estomac", "digestion", "enzyme", "acide", "mucus", "glande", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-247-fundic-stomach/14-slide-1.html",
        "hgLabel": "Explorer l'estomac sur HistologyGuide.org",
        "quiz": {
            "question": "Comment la paroi de l'estomac résiste-t-elle à sa propre acidité et à ses enzymes ?",
            "choices": ["Grâce à un épais mucus protecteur sécrété en surface", "Grâce à une couche d'os compact", "Parce qu'il n'y a aucune enzyme dans l'estomac", "Grâce à la myéline"],
            "answerIndex": 0,
            "explanation": "Les cellules de surface produisent en permanence du mucus qui forme un bouclier contre le suc gastrique."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Paroi de l'estomac (coloration PAS)", "url": "https://histologyguide.com/slideview/MHS-247-fundic-stomach/14-slide-1.html", "kind": "overview", "guide": "La bande rose magenta en surface correspond au mucus protecteur ; en dessous se trouvent les glandes."},
            {"obj": "×10 Muqueuse", "title": "Cryptes et surface à mucus", "url": "https://histologyguide.com/slideview/MHS-247-fundic-stomach/14-slide-1.html", "kind": "poi", "match": ["gastric pits"], "guide": "Observe les petits puits roses où s'accumule le mucus protecteur avant de déboucher dans l'estomac."},
            {"obj": "×40 Glandes", "title": "Glandes gastriques à enzymes et acide", "url": "https://histologyguide.com/slideview/MHS-247-fundic-stomach/14-slide-1.html", "kind": "poi", "match": ["fundic glands"], "guide": "En profondeur, les cellules fabriquent les enzymes digestives et l'acide chlorhydrique."},
        ],
    },
    {
        "id": "foie-lobules", "num": "16",
        "title": "Foie : lobules, sang et réserves énergétiques",
        "subtitle": "L'usine chimique qui trie les nutriments, stocke le glucose et produit la bile",
        "theme": "digestion", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Tout le sang venu de l'intestin traverse d'abord le <b>foie</b>. Organisé en <b>lobules</b>, il régule le glucose (stocké en glycogène), neutralise les déchets et fabrique la <b>bile</b> qui aide à digérer les graisses.",
        "keywords": ["foie", "bile", "lobule", "glucose", "réserve", "digestion", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-126b-liver/15-slide-1.html",
        "hgLabel": "Explorer le foie sur HistologyGuide.org",
        "quiz": {
            "question": "Quel liquide produit par le foie aide à fragmenter les graisses dans l'intestin ?",
            "choices": ["La bile", "L'urine", "Le plasma", "La salive"],
            "answerIndex": 0,
            "explanation": "Le foie produit la bile (stockée dans la vésicule biliaire) pour émulsionner les lipides lors de la digestion."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Organisation générale du foie", "url": "https://histologyguide.com/slideview/MH-126b-liver/15-slide-1.html", "kind": "overview", "guide": "Le foie est un tissu très compact traversé par de nombreux vaisseaux sanguins."},
            {"obj": "×10 Lobule", "title": "Lobule hépatique centré sur une veine", "url": "https://histologyguide.com/slideview/MH-126b-liver/15-slide-1.html", "kind": "poi", "match": ["lobule structure"], "guide": "Les travées de cellules rayonnent autour de la veine centrale comme les rayons d'une roue."},
            {"obj": "×40 Hépatocytes", "title": "Veine centrale et cellules du foie", "url": "https://histologyguide.com/slideview/MH-126b-liver/15-slide-1.html", "kind": "poi", "match": ["central vein"], "guide": "Entre les rangées de cellules hépatiques circule le sang venu de l'intestin."},
        ],
    },
    {
        "id": "pancreas-ilots", "num": "17",
        "title": "Pancréas : sucs digestifs et îlots de Langerhans",
        "subtitle": "Un organe double : digestion des aliments et contrôle du sucre sanguin",
        "theme": "digestion", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Le <b>pancréas</b> fabrique des <b>enzymes digestives</b> envoyées dans l'intestin, mais contient aussi de petits amas clairs appelés <b>îlots de Langerhans</b> qui libèrent des hormones (dont l'insuline) dans le sang.",
        "keywords": ["pancréas", "îlot", "insuline", "sucre", "digestion", "diabète", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-131-pancreas/13-slide-1.html",
        "hgLabel": "Explorer le pancréas sur HistologyGuide.org",
        "quiz": {
            "question": "Quel rôle jouent les îlots clairs (îlots de Langerhans) visibles dans le pancréas ?",
            "choices": ["Ils libèrent des hormones comme l'insuline pour réguler le taux de sucre dans le sang", "Ils pompent l'air vers les alvéoles", "Ils fabriquent des ovules", "Ils forment l'épiderme"],
            "answerIndex": 0,
            "explanation": "Le pancréas a une double fonction : exocrine (sucs digestifs) et endocrine (îlots de Langerhans produisant l'insuline)."
        },
        "views": [
            {"obj": "×10 Ensemble", "title": "Glandes digestives et îlots clairs", "url": "https://histologyguide.com/slideview/MH-131-pancreas/13-slide-1.html", "kind": "poi", "match": ["islands"], "guide": "Au milieu des grappes foncées digestives, repère les « îlots » arrondis plus clairs."},
            {"obj": "×40 Îlot", "title": "Îlot de Langerhans (hormones)", "url": "https://histologyguide.com/slideview/MH-131-pancreas/13-slide-1.html", "kind": "poi", "match": ["islet of langerhans 1"], "guide": "Les cellules de cet îlot déversent leurs hormones directement dans les fins capillaires sanguins."},
            {"obj": "×40 Digestif", "title": "Acini digestifs (enzymes)", "url": "https://histologyguide.com/slideview/MHS-268-269-270-pancreas/01-slide-1.html", "kind": "poi", "match": ["acinus 1"], "page": 1, "guide": "Autour des îlots, ces rosettes de cellules produisent les enzymes du suc pancréatique."},
        ],
    },
    {
        "id": "rein-glomerule", "num": "18",
        "title": "Rein : glomérules et filtration du sang",
        "subtitle": "Éliminer les déchets du sang pour fabriquer l'urine",
        "theme": "digestion", "niveau": ["5e"], "niveauLabel": "5e",
        "cours": "Chaque rein contient près d'un million d'unités de filtration : le sang passe sous pression dans une pelote de capillaires appelée <b>glomérule</b>, où l'eau et les déchets sont filtrés pour former l'<b>urine</b>.",
        "keywords": ["rein", "glomérule", "urine", "pipi", "filtration", "déchet", "sang", "5e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-143-kidney/16-slide-1.html",
        "hgLabel": "Explorer le rein sur HistologyGuide.org",
        "quiz": {
            "question": "Quel liquide est filtré dans les glomérules du rein pour éliminer les déchets du corps ?",
            "choices": ["Le sang", "L'air inspiré", "La salive", "Le suc gastrique"],
            "answerIndex": 0,
            "explanation": "Les reins filtrent en continu le sang (environ 180 L par jour) pour éliminer les déchets toxiques dans l'urine."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Zone externe du rein (cortex rénal)", "url": "https://histologyguide.com/slideview/MH-143-kidney/16-slide-1.html", "kind": "poi", "match": ["cortex"], "guide": "Repère les nombreux petits points ronds foncés répartis dans le cortex : ce sont les glomérules."},
            {"obj": "×40 Glomérule", "title": "Pelote de capillaires filtrants (glomérule)", "url": "https://histologyguide.com/slideview/MH-143-kidney/16-slide-1.html", "kind": "poi", "match": ["#1"], "guide": "Le sang arrive dans cette sphère de capillaires entourée d'un espace blanc qui recueille le filtrat."},
            {"obj": "×40 Tubules", "title": "Tubes récupérant l'eau et les nutriments", "url": "https://histologyguide.com/slideview/MH-143-kidney/16-slide-1.html", "kind": "poi", "match": ["cortical labyrinths"], "guide": "Autour des glomérules, les tubes réabsorbent 99 % de l'eau et du glucose utiles, ne laissant que l'urine."},
            {"obj": "⚡ ME Filtre", "title": "Podocytes du filtre rénal en ME", "url": "https://histologyguide.com/EM-view/EM-195-podocytes/16-photo-1.html", "kind": "em", "pref_color": True, "guide": "En microscopie électronique 3D, les cellules en « pieds » (podocytes) forment un tamis ultra-fin autour du vaisseau."},
        ],
    },

    # ================= THÈME 4 : SYSTÈME NERVEUX & SENS =================
    {
        "id": "cerveau-cortex", "num": "19",
        "title": "Cerveau : cortex cérébral et neurones",
        "subtitle": "Un réseau de cellules nerveuses ramifiées qui traitent l'information",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Le <b>cortex cérébral</b> contient des milliards de <b>neurones</b>. Grâce à leurs longs prolongements ramifiés (<b>dendrites</b> et <b>axone</b>), ils reçoivent, intègrent et transmettent des messages nerveux.",
        "keywords": ["cerveau", "cortex", "neurone", "dendrite", "axone", "golgi", "message nerveux", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-284-brain/06-slide-1.html",
        "hgLabel": "Explorer le cortex cérébral sur HistologyGuide.org",
        "quiz": {
            "question": "À quoi servent les nombreuses branches (dendrites) qui partent du corps d'un neurone ?",
            "choices": ["À recevoir les signaux venant d'autres neurones", "À transporter le dioxygène dans le sang", "À digérer les lipides", "À fabriquer l'urine"],
            "answerIndex": 0,
            "explanation": "Les dendrites forment des antennes qui reçoivent des milliers de connexions (synapses) d'autres neurones."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Cortex cérébral (imprégnation de Golgi)", "url": "https://histologyguide.com/slideview/MHS-284-brain/06-slide-1.html", "kind": "overview", "guide": "Cette coloration historique à l'argent ne teinte qu'1 % des neurones en noir pour montrer leur forme entière."},
            {"obj": "×10 Neurones", "title": "Neurones pyramidaux en couches", "url": "https://histologyguide.com/slideview/MHS-284-brain/06-slide-1.html", "kind": "poi", "match": ["pyramidal neurons"], "guide": "Repère les corps cellulaires triangulaires alignés avec une longue tige dirigée vers la surface du cerveau."},
            {"obj": "×40 Arborisation", "title": "Corps cellulaire et dendrites ramifiées", "url": "https://histologyguide.com/slideview/MHS-284-brain/06-slide-1.html", "kind": "poi", "match": ["#1", "pyramidal shape"], "guide": "Observe l'extraordinaire forêt de prolongements permettant de communiquer avec des milliers de voisins."},
        ],
    },
    {
        "id": "cervelet-purkinje", "num": "20",
        "title": "Cervelet : coordination et cellules de Purkinje",
        "subtitle": "Le centre qui coordonne l'équilibre et la précision de nos gestes",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Situé à l'arrière du crâne, le <b>cervelet</b> ajuste nos mouvements et notre équilibre. Ses célèbres <b>cellules de Purkinje</b> possèdent l'arborisation dendritique la plus dense du corps humain.",
        "keywords": ["cervelet", "équilibre", "mouvement", "purkinje", "neurone", "cerveau", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-MHS-RnD-cerebellum/01-slide-1.html",
        "hgLabel": "Explorer le cervelet sur HistologyGuide.org",
        "quiz": {
            "question": "Quel rôle joue principalement le cervelet dans le système nerveux ?",
            "choices": ["Coordonner les mouvements et maintenir l'équilibre", "Produire les globules blancs", "Filtrer le sang pour faire de l'urine", "Absorber les nutriments"],
            "answerIndex": 0,
            "explanation": "Le cervelet intègre les informations sensorielles et motrices pour rendre nos gestes précis et fluides."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Replis du cervelet (folia)", "url": "https://histologyguide.com/slideview/MH-MHS-RnD-cerebellum/01-slide-1.html", "kind": "poi", "match": ["cerebellar cortex"], "page": 1, "guide": "Les plis serrés augmentent la surface du cervelet ; repère les trois couches bien distinctes."},
            {"obj": "×20 Purkinje", "title": "Couche des cellules de Purkinje", "url": "https://histologyguide.com/slideview/MH-MHS-RnD-cerebellum/01-slide-1.html", "kind": "poi", "match": ["purkinje cell layer"], "page": 1, "guide": "Entre la couche claire et la couche très dense en noyaux s'alignent les grandes cellules de Purkinje."},
            {"obj": "×40 Arborisation", "title": "Panache géant de dendrites (coloration spéciale)", "url": "https://histologyguide.com/slideview/MH-MHS-RnD-cerebellum/01-slide-1.html", "kind": "poi", "match": ["purkinje cells 2", "purkinje cells 1"], "page": 4, "guide": "Cette coloration révèle l'immense éventail de dendrites recevant jusqu'à 200 000 contacts !"},
        ],
    },
    {
        "id": "moelle-neurone", "num": "21",
        "title": "Moelle épinière : substance grise et motoneurone",
        "subtitle": "Le relais des messages entre le cerveau et les nerfs du corps",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Protégée dans la colonne vertébrale, la <b>moelle épinière</b> forme un papillon central de <b>substance grise</b> (corps cellulaires des neurones, dont les <b>neurones moteurs</b>) entouré de <b>substance blanche</b>.",
        "keywords": ["moelle épinière", "neurone moteur", "substance grise", "réflexe", "commande", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-240-spinal-cord/06-slide-1.html",
        "hgLabel": "Explorer la moelle épinière sur HistologyGuide.org",
        "quiz": {
            "question": "Que contient la zone centrale en forme de papillon (substance grise) de la moelle épinière ?",
            "choices": ["Les corps cellulaires et noyaux des neurones", "Uniquement de l'air", "Des fibres musculaires striées", "Des follicules ovariens"],
            "answerIndex": 0,
            "explanation": "La substance grise regroupe les corps cellulaires des neurones (dont les motoneurones qui commandent les muscles)."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Papillon de substance grise", "url": "https://histologyguide.com/slideview/MHS-240-spinal-cord/06-slide-1.html", "kind": "overview", "guide": "On distingue nettement le papillon rose/violet au centre (substance grise) entouré de substance blanche."},
            {"obj": "×10 Corne ventrale", "title": "Zone des neurones moteurs", "url": "https://histologyguide.com/slideview/MHS-240-spinal-cord/06-slide-1.html", "kind": "poi", "match": ["gray matter"], "guide": "Dans la partie avant du papillon se regroupent les grands neurones qui envoient les ordres aux muscles."},
            {"obj": "×40 Motoneurone", "title": "Grand corps cellulaire de neurone moteur", "url": "https://histologyguide.com/slideview/MHS-240-spinal-cord/06-slide-1.html", "kind": "poi", "match": ["motor neurons"], "guide": "Observe la forme étoilée du neurone, son gros noyau clair avec un point foncé (nucléole) et ses prolongements."},
        ],
    },
    {
        "id": "nerf-myeline", "num": "22",
        "title": "Nerf périphérique et gaines de myéline",
        "subtitle": "Des faisceaux de câbles isolés pour conduire vite les messages nerveux",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Un <b>nerf</b> rassemble des milliers d'<b>axones</b> entourés d'une gaine protectrice. Beaucoup d'axones possèdent une <b>gaine de myéline</b> isolante qui accélère fortement la propagation du message nerveux.",
        "keywords": ["nerf", "axone", "myéline", "fibre nerveuse", "message nerveux", "vitesse", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-052-peripheral-nerve/06-slide-1.html",
        "hgLabel": "Explorer le nerf périphérique sur HistologyGuide.org",
        "quiz": {
            "question": "Quel est le rôle de la gaine de myéline autour de nombreux axones dans un nerf ?",
            "choices": ["Isoler l'axone et accélérer le passage du message nerveux", "Digérer les glucides", "Fabriquer des anticorps", "Transporter du CO₂"],
            "answerIndex": 0,
            "explanation": "La myéline forme une gaine isolante qui permet une conduction électrique beaucoup plus rapide le long de l'axone."
        },
        "views": [
            {"obj": "×10 Faisceaux", "title": "Coupe transversale d'un nerf", "url": "https://histologyguide.com/slideview/MH-052-peripheral-nerve/06-slide-1.html", "kind": "poi", "match": ["cross-section"], "guide": "Comme un câble électrique, le nerf est divisé en plusieurs faisceaux entourés d'enveloppes protectrices."},
            {"obj": "×40 Axones", "title": "Axones entourés d'anneaux de myéline", "url": "https://histologyguide.com/slideview/MH-052-peripheral-nerve/06-slide-1.html", "kind": "poi", "match": ["myelin", "nerve fibers", "axon", "schwann"], "guide": "Chaque petit cercle clair avec un point central est un axone isolé dans sa gaine de myéline."},
            {"obj": "⚡ ME Myéline", "title": "Enroulement de la myéline en ME", "url": "https://histologyguide.com/EM-view/EM-151-peripheral-nerve/06-photo-1.html", "kind": "em", "pref_color": True, "guide": "En microscopie électronique, on voit les dizaines de tours serrés de membrane formant l'isolant autour de l'axone."},
        ],
    },
    {
        "id": "synapse-jonction", "num": "23",
        "title": "Synapse : passage du message par voie chimique",
        "subtitle": "Voir l'espace minuscule entre un neurone et la cellule suivante",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Au niveau d'une <b>synapse</b>, les deux cellules ne se touchent pas directement. L'arrivée du message nerveux déclenche la libération de <b>messagers chimiques</b> dans la fente synaptique.",
        "keywords": ["synapse", "fente synaptique", "messager chimique", "vésicule", "neurone", "muscle", "4e"],
        "hgUrl": "https://histologyguide.com/EM-view/EM-219-neuromuscular-junction/06-photo-1.html",
        "hgLabel": "Explorer la synapse en ME sur HistologyGuide.org",
        "quiz": {
            "question": "Comment l'information traverse-t-elle l'espace vide (fente) d'une synapse ?",
            "choices": ["Grâce à des messagers chimiques libérés par le neurone émetteur", "Par un fil de cuivre continu", "Par passage de globules rouges", "Par contraction de l'os"],
            "answerIndex": 0,
            "explanation": "Les vésicules du bouton synaptique libèrent des messagers chimiques (neurotransmetteurs) qui se fixent sur la cellule suivante."
        },
        "views": [
            {"obj": "⚡ ME Couleurs", "title": "Jonction neurone–muscle colorisée (ME)", "url": "https://histologyguide.com/EM-view/EM-219-neuromuscular-junction/06-photo-1.html", "kind": "em", "pref_color": True, "guide": "En haut, la terminaison du neurone pleine de petites bulles (vésicules) ; en bas, la fibre musculaire."},
            {"obj": "⚡ ME Zoom", "title": "Gros plan sur les vésicules et la fente", "url": "https://histologyguide.com/EM-view/EM-219-neuromuscular-junction/06-photo-1.html", "kind": "em_zoom", "pref_color": True, "guide": "Observe les dizaines de petites sphères (vésicules de messagers chimiques) prêtes à être libérées dans la fente."},
            {"obj": "⚡ ME Original", "title": "Cliché électronique noir et blanc d'origine", "url": "https://histologyguide.com/EM-view/EM-219-neuromuscular-junction/06-photo-1.html", "kind": "em", "pref_color": False, "guide": "Voici l'image brute obtenue au microscope électronique à transmission avant colorisation pédagogique."},
        ],
    },
    {
        "id": "oeil-retine", "num": "24",
        "title": "Organe des sens : l'œil et la rétine",
        "subtitle": "Capteur sensoriel qui transforme la lumière en message nerveux",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "La lumière traverse la <b>cornée</b> et le <b>cristallin</b> pour former une image sur la <b>rétine</b> au fond de l'œil. Les cellules photoréceptrices de la rétine produisent alors un message nerveux envoyé au cerveau.",
        "keywords": ["œil", "rétine", "cornée", "cristallin", "lumière", "vision", "sens", "récepteur", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-229-eye/20-slide-1.html",
        "hgLabel": "Explorer la coupe d'œil sur HistologyGuide.org",
        "quiz": {
            "question": "Quelle couche au fond de l'œil capte la lumière et génère le message nerveux visuel ?",
            "choices": ["La rétine", "La sclère", "Le derme", "La trachée"],
            "answerIndex": 0,
            "explanation": "La rétine contient les photorécepteurs (cônes et bâtonnets) et les neurones qui forment le nerf optique."
        },
        "views": [
            {"obj": "×2 Ensemble", "title": "Coupe complète d'un globe oculaire", "url": "https://histologyguide.com/slideview/MHS-229-eye/20-slide-1.html", "kind": "overview", "guide": "À gauche, la cornée transparente et le cristallin laissent entrer la lumière jusqu'au fond de l'œil (à droite)."},
            {"obj": "×10 Rétine", "title": "Fond de l'œil : paroi et rétine", "url": "https://histologyguide.com/slideview/MHS-229-eye/20-slide-1.html", "kind": "poi", "match": ["retina"], "guide": "La bande violette stratifiée vers l'intérieur est la rétine, collée à une couche brune qui absorbe les reflets."},
            {"obj": "×40 Couches", "title": "Photorécepteurs et neurones de la rétine", "url": "https://histologyguide.com/slideview/MHS-229-eye/20-slide-1.html", "kind": "poi", "match": ["10 layers"], "guide": "On distingue plusieurs rangées superposées de noyaux : photorécepteurs puis neurones qui relaient vers le cerveau."},
        ],
    },
    {
        "id": "oreille-cochlee", "num": "25",
        "title": "Organe des sens : l'oreille interne (cochlée)",
        "subtitle": "Transformer les vibrations sonores en messages nerveux (et danger du bruit)",
        "theme": "nerveux", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Dans l'oreille interne, la <b>cochlée</b> abrite des cellules sensorielles fragiles (organe de Corti) qui convertissent les vibrations sonores en messages nerveux. Un son trop fort peut les détruire définitivement.",
        "keywords": ["oreille", "cochlée", "son", "bruit", "audition", "entendre", "surdité", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-230-inner-ear/20-slide-1.html",
        "hgLabel": "Explorer l'oreille interne sur HistologyGuide.org",
        "quiz": {
            "question": "Pourquoi l'écoute prolongée de musique trop forte peut-elle causer une surdité définitive ?",
            "choices": ["Elle détruit les cellules sensorielles ciliées de la cochlée qui ne se renouvellent pas", "Elle bouche la trachée", "Elle dissout les os des jambes", "Elle empêche la mitose des plantes"],
            "answerIndex": 0,
            "explanation": "Les cellules ciliées de l'organe de Corti dans la cochlée sont extrêmement fragiles et ne repoussent pas une fois détruites."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Cochlée en spirale dans l'os du crâne", "url": "https://histologyguide.com/slideview/MHS-230-inner-ear/20-slide-1.html", "kind": "poi", "match": ["cochlea"], "guide": "La coupe traverse la spirale en colimaçon de la cochlée, remplie de liquide où voyagent les vibrations."},
            {"obj": "×20 Organe de Corti", "title": "Capteur sonore (organe de Corti)", "url": "https://histologyguide.com/slideview/MHS-230-inner-ear/20-slide-1.html", "kind": "poi", "match": ["organ of corti"], "guide": "Posé sur une fine membrane vibrante, ce petit massif cellulaire porte les cils sensoriels auditifs."},
            {"obj": "×40 Nerf auditif", "title": "Fibres du nerf auditif", "url": "https://histologyguide.com/slideview/MHS-230-inner-ear/20-slide-1.html", "kind": "poi", "match": ["cochlear nerves", "spiral ganglia"], "guide": "Les neurones du ganglion spiral recueillent le signal et l'envoient au cerveau par le nerf auditif."},
        ],
    },

    # ================= THÈME 5 : REPRODUCTION HUMAINE =================
    {
        "id": "ovaire-follicule", "num": "26",
        "title": "Ovaire : follicules ovariens et ovule",
        "subtitle": "Là où grandit la cellule reproductrice femelle avant l'ovulation",
        "theme": "reproduction", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Les <b>ovaires</b> contiennent une réserve de <b>follicules</b>. À chaque cycle, un follicule grossit, forme une cavité remplie de liquide et libère un <b>ovule</b> (cellule reproductrice femelle) lors de l'ovulation.",
        "keywords": ["ovaire", "ovule", "ovocyte", "follicule", "ovulation", "reproduction", "cycle", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-161-ovary/18-slide-1.html",
        "hgLabel": "Explorer l'ovaire sur HistologyGuide.org",
        "quiz": {
            "question": "Quel rôle joue le follicule ovarien au cours du cycle féminin ?",
            "choices": ["Protéger et faire mûrir un ovule jusqu'à l'ovulation", "Fabriquer des millions de spermatozoïdes", "Pomper le sang vers les poumons", "Filtrer l'urine"],
            "answerIndex": 0,
            "explanation": "Le follicule entoure et nourrit l'ovocyte, sécrète des hormones (œstrogènes) puis éclate au moment de l'ovulation."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Coupe d'ovaire et réserve de follicules", "url": "https://histologyguide.com/slideview/MH-161-ovary/18-slide-1.html", "kind": "poi", "match": ["cortex -"], "guide": "À la périphérie de l'ovaire se trouvent les tout petits follicules en réserve et un gros follicule avec cavité."},
            {"obj": "×40 Réserve", "title": "Follicules primordiaux de réserve", "url": "https://histologyguide.com/slideview/MH-161-ovary/18-slide-1.html", "kind": "poi", "match": ["primordial follicles"], "guide": "Ces petits cercles contiennent chacun un ovocyte immature en attente."},
            {"obj": "×40 Ovule", "title": "Ovocyte (futur ovule) dans son follicule", "url": "https://histologyguide.com/slideview/MH-161-ovary/18-slide-1.html", "kind": "poi", "match": ["oocyte"], "guide": "Observe la grande cellule ronde rose (l'ovocyte) entourée d'une couronne de cellules nourricières."},
            {"obj": "⚡ ME Ovocyte", "title": "Ovocyte au microscope électronique", "url": "https://histologyguide.com/EM-view/EM-264-oocyte/18-photo-1.html", "kind": "em", "pref_color": True, "guide": "On distingue l'ovocyte riche en réserves et sa membrane protectrice qui le sépare des cellules voisines."},
        ],
    },
    {
        "id": "uterus-muqueuse", "num": "27",
        "title": "Utérus : muqueuse utérine (endomètre et cycle)",
        "subtitle": "Un nid riche en vaisseaux qui se prépare à chaque cycle (ou donne les règles)",
        "theme": "reproduction", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "La couche interne de l'utérus, la <b>muqueuse utérine (endomètre)</b>, s'épaissit et se remplit de glandes et de vaisseaux sanguins à chaque cycle pour accueillir un éventuel embryon. Sans fécondation, elle est éliminée : ce sont les <b>règles</b>.",
        "keywords": ["utérus", "muqueuse", "endomètre", "règles", "cycle", "embryon", "nidation", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-223-uterus/18-slide-1.html",
        "hgLabel": "Explorer l'utérus sur HistologyGuide.org",
        "quiz": {
            "question": "Que devient la couche interne épaissie de la muqueuse utérine s'il n'y a pas de fécondation ?",
            "choices": ["Elle se détache et s'écoule avec du sang : ce sont les règles", "Elle devient un muscle squelettique", "Elle part dans les poumons", "Elle se transforme en ovule"],
            "answerIndex": 0,
            "explanation": "La destruction cyclique de la couche superficielle de l'endomètre provoque les menstruations (règles)."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Paroi de l'utérus : muscle et muqueuse", "url": "https://histologyguide.com/slideview/MHS-223-uterus/18-slide-1.html", "kind": "poi", "match": ["endometrium"], "guide": "Distingue l'épais muscle utérin (à droite/bas) et la muqueuse violette pleine de tubes (endomètre)."},
            {"obj": "×10 Glandes", "title": "Muqueuse riche en glandes sinueuses", "url": "https://histologyguide.com/slideview/MHS-223-uterus/18-slide-1.html", "kind": "poi", "match": ["uterine glands", "functional layer"], "guide": "Les tubes contournés produisent des substances nutritives prêtes à nourrir un jeune embryon."},
            {"obj": "×40 Épithélium", "title": "Surface interne de l'endomètre", "url": "https://histologyguide.com/slideview/MHS-223-uterus/18-slide-1.html", "kind": "poi", "match": ["simple columnar epithelium"], "guide": "C'est au contact de cette bordure cellulaire que l'embryon peut s'implanter (nidation)."},
        ],
    },
    {
        "id": "testicule-tubes", "num": "28",
        "title": "Testicule : tubes séminifères et spermatozoïdes",
        "subtitle": "Production continue de millions de cellules reproductrices mâles dès la puberté",
        "theme": "reproduction", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "À partir de la puberté, les <b>tubes séminifères</b> des testicules fabriquent des millions de <b>spermatozoïdes</b> par jour. Entre les tubes, d'autres cellules produisent la <b>testostérone</b>.",
        "keywords": ["testicule", "tube séminifère", "spermatozoïde", "puberté", "testostérone", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-178a-testis/19-slide-1.html",
        "hgLabel": "Explorer le testicule sur HistologyGuide.org",
        "quiz": {
            "question": "Où sont fabriqués les spermatozoïdes à l'intérieur du testicule ?",
            "choices": ["Dans la paroi des tubes séminifères", "Dans le foie", "Dans la muqueuse utérine", "Dans les glomérules"],
            "answerIndex": 0,
            "explanation": "Les cellules souches de la paroi des tubes séminifères se divisent et se transforment progressivement en spermatozoïdes."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Testicule adulte rempli de tubes", "url": "https://histologyguide.com/slideview/MH-178a-testis/19-slide-1.html", "kind": "poi", "match": ["adult testis"], "guide": "Le testicule est rempli de centaines de tubes pelotonnés coupés sous différents angles."},
            {"obj": "×20 Tubes", "title": "Paroi épaisse des tubes séminifères", "url": "https://histologyguide.com/slideview/MH-178a-testis/19-slide-1.html", "kind": "poi", "match": ["seminiferous tubules"], "guide": "Les cellules évoluent de l'extérieur du tube (jeunes) vers le centre (spermatozoïdes formés)."},
            {"obj": "×40 Spermatides", "title": "Formation des spermatozoïdes vers la lumière", "url": "https://histologyguide.com/slideview/MH-178a-testis/19-slide-1.html", "kind": "poi", "match": ["spermatids", "spermatogonia"], "guide": "Vers le centre du tube apparaissent de petites têtes sombres et de fins flagelles."},
            {"obj": "⚡ ME Spermatozoïde", "title": "Tête et flagelle du spermatozoïde (ME)", "url": "https://histologyguide.com/EM-view/EM-318-spermatozoa/19-photo-1.html", "kind": "em", "pref_color": True, "guide": "On reconnaît la tête (avec le noyau et une coiffe pour percer l'ovule) et le départ du flagelle moteur."},
        ],
    },
    {
        "id": "placenta-echanges", "num": "29",
        "title": "Placenta : surface d'échange mère–fœtus",
        "subtitle": "Nourrir et oxygéner le fœtus pendant la grossesse sans mélanger les sangs",
        "theme": "reproduction", "niveau": ["4e"], "niveauLabel": "4e",
        "cours": "Pendant la grossesse, le <b>placenta</b> forme une immense surface de villosités où le sang maternel et le sang du fœtus passent très près l'un de l'autre : le fœtus reçoit <b>O₂ et nutriments</b> et rejette le <b>CO₂</b>, sans mélange des deux sangs.",
        "keywords": ["placenta", "grossesse", "bébé", "fœtus", "échanges", "villosité", "4e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-175-placenta/18-slide-1.html",
        "hgLabel": "Explorer le placenta sur HistologyGuide.org",
        "quiz": {
            "question": "Lors des échanges au niveau du placenta, les sangs de la mère et du fœtus se mélangent-ils ?",
            "choices": ["Non, ils restent séparés par une fine paroi d'échange", "Oui, ils coulent dans le même vaisseau", "Le fœtus respire de l'air dans l'utérus", "Le placenta ne contient aucun vaisseau sanguin"],
            "answerIndex": 0,
            "explanation": "Les gaz et nutriments traversent la très fine barrière placentaire, mais les sangs maternel et fœtal ne se mélangent pas."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Villosités du placenta humain", "url": "https://histologyguide.com/slideview/MH-175-placenta/18-slide-1.html", "kind": "overview", "guide": "Des milliers de branches (villosités fœtales) baignent dans des espaces où circule le sang maternel."},
            {"obj": "×20 Villosités", "title": "Branches placentaires en coupe", "url": "https://histologyguide.com/slideview/MH-175-placenta/18-slide-1.html", "kind": "poi", "match": ["villi"], "guide": "Chaque îlot rose contient les vaisseaux du fœtus et est baigné tout autour par le sang de la mère."},
            {"obj": "×40 Barrière", "title": "Fine membrane d'échange mère–fœtus", "url": "https://histologyguide.com/slideview/MH-175-placenta/18-slide-1.html", "kind": "poi", "match": ["syncytiotrophoblasts", "simple cuboidal"], "guide": "La couche qui sépare les deux sangs est très fine : O₂, glucose et parfois alcool/nicotine la traversent !"},
        ],
    },

    # ================= THÈME 6 : DÉFENSE IMMUNITAIRE =================
    {
        "id": "peau-barriere", "num": "30",
        "title": "Peau : épiderme et derme (barrière naturelle)",
        "subtitle": "Notre premier rempart contre l'entrée des microbes",
        "theme": "immunite", "niveau": ["3e"], "niveauLabel": "3e",
        "cours": "La <b>peau</b> forme une barrière mécanique continue. En surface, l'<b>épiderme</b> est composé de multiples couches de cellules très serrées recouvertes d'une couche protectrice imperméable qui bloque les microbes.",
        "keywords": ["peau", "épiderme", "derme", "barrière", "microbe", "contamination", "plaie", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-091-thick-skin/11-slide-1.html",
        "hgLabel": "Explorer la peau sur HistologyGuide.org",
        "quiz": {
            "question": "Comment la peau empêche-t-elle la plupart des microbes d'entrer dans l'organisme ?",
            "choices": ["Par un épiderme formé de couches serrées et d'une couche cornée étanche", "En avalant les bactéries avec ses cils", "En envoyant des messages électriques", "En filtrant l'urine"],
            "answerIndex": 0,
            "explanation": "Tant que l'épiderme est intact, ses cellules étroitement soudées bloquent physiquement les microbes."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Peau épaisse : épiderme, derme et hypoderme", "url": "https://histologyguide.com/slideview/MH-091-thick-skin/11-slide-1.html", "kind": "overview", "guide": "En haut la couche violette protectrice (épiderme), au milieu le derme rose résistant avec les vaisseaux."},
            {"obj": "×20 Épiderme", "title": "Épiderme stratifié en plusieurs couches", "url": "https://histologyguide.com/slideview/MH-091-thick-skin/11-slide-1.html", "kind": "poi", "match": ["epidermis"], "guide": "Les cellules se renouvellent à la base et forment un mur serré en montant vers la surface."},
            {"obj": "×40 Couche cornée", "title": "Bouclier externe (couche cornée)", "url": "https://histologyguide.com/slideview/MH-091-thick-skin/11-slide-1.html", "kind": "poi", "match": ["stratum corneum"], "guide": "Les couches de surface riches en kératine protègent contre les frottements, la perte d'eau et les microbes."},
            {"obj": "×10 Derme", "title": "Derme nourricier (vaisseaux et nerfs)", "url": "https://histologyguide.com/slideview/MH-091-thick-skin/11-slide-1.html", "kind": "poi", "match": ["dermis"], "guide": "Si une coupure atteint le derme, les vaisseaux saignent et les microbes peuvent entrer : la défense immunitaire s'active !"},
        ],
    },
    {
        "id": "globules-blancs", "num": "31",
        "title": "Globules blancs : phagocytes et lymphocytes",
        "subtitle": "Reconnaître les cellules qui détruisent les microbes dans le sang",
        "theme": "immunite", "niveau": ["3e"], "niveauLabel": "3e",
        "cours": "Les <b>globules blancs (leucocytes)</b> défendent le corps. Les <b>phagocytes</b> (neutrophiles à noyau découpé, monocytes) avalent rapidement les microbes (phagocytose). Les <b>lymphocytes</b> à gros noyau rond assurent une réponse ciblée.",
        "keywords": ["globule blanc", "leucocyte", "phagocyte", "phagocytose", "lymphocyte", "microbe", "immunité", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html",
        "hgLabel": "Comparer les globules blancs sur HistologyGuide.org",
        "quiz": {
            "question": "Comment reconnaît-on un phagocyte neutrophile sur un frottis sanguin ?",
            "choices": ["À son noyau violet découpé en plusieurs lobes", "À son absence totale de noyau", "À sa forme de long cylindre strié", "À sa paroi végétale rectangulaire"],
            "answerIndex": 0,
            "explanation": "Le neutrophile possède un noyau polylobé très caractéristique ; c'est le premier phagocyte arrivé sur une infection."
        },
        "views": [
            {"obj": "×60 Phagocyte", "title": "Neutrophile (phagocyte à noyau lobé)", "url": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html", "kind": "poi", "match": ["neutrophil 1"], "zoom_override": 100.0, "guide": "Repère au centre la grosse cellule à noyau violet en plusieurs lobes : elle avale et digère les bactéries."},
            {"obj": "×60 Lymphocyte", "title": "Lymphocyte (gros noyau rond violet)", "url": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html", "kind": "poi", "match": ["lymphocyte 1"], "zoom_override": 100.0, "guide": "Le noyau presque rond occupe presque toute la cellule : les lymphocytes fabriquent les anticorps ou détruisent les cellules infectées."},
            {"obj": "×60 Monocyte", "title": "Monocyte (futur grand macrophage)", "url": "https://histologyguide.com/slideview/MH-033hr-blood-smear/07-slide-1.html", "kind": "poi", "match": ["monocyte 1"], "zoom_override": 100.0, "guide": "C'est le plus grand des globules blancs, avec un noyau en fer à cheval : dans les tissus, il devient macrophage."},
            {"obj": "⚡ ME Phagocyte", "title": "Neutrophile au microscope électronique", "url": "https://histologyguide.com/EM-view/EM-169-neutrophil/07-photo-1.html", "kind": "em", "pref_color": True, "guide": "En ME, on voit les lobes du noyau et les nombreux granules remplis d'enzymes pour digérer les microbes."},
        ],
    },
    {
        "id": "ganglion-lymphatique", "num": "32",
        "title": "Ganglion lymphatique : multiplication des lymphocytes",
        "subtitle": "Pourquoi nos ganglions gonflent quand nous sommes malades",
        "theme": "immunite", "niveau": ["3e"], "niveauLabel": "3e",
        "cours": "Lors d'une infection, les <b>ganglions lymphatiques</b> (cou, aisselles, aine) filtrent la lymphe. Les <b>lymphocytes</b> s'y activent et se multiplient massivement dans les follicules lymphoïdes pour combattre le microbe.",
        "keywords": ["ganglion", "lymphe", "lymphocyte", "anticorps", "infection", "maladie", "gonfler", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MH-076-077-078-lymph-node/10-slide-1.html",
        "hgLabel": "Explorer le ganglion lymphatique sur HistologyGuide.org",
        "quiz": {
            "question": "Pourquoi les ganglions du cou gonflent-ils souvent lors d'une angine ?",
            "choices": ["Les lymphocytes s'y multiplient activement pour lutter contre l'infection", "Ils se remplissent d'air venant des poumons", "Ils stockent les aliments digérés", "Ils produisent des globules rouges sans noyau"],
            "answerIndex": 0,
            "explanation": "L'activation et la multiplication rapide des lymphocytes B et T font augmenter le volume du ganglion."
        },
        "views": [
            {"obj": "×4 Ensemble", "title": "Ganglion lymphatique entier", "url": "https://histologyguide.com/slideview/MH-076-077-078-lymph-node/10-slide-1.html", "kind": "overview", "page": 1, "guide": "En bordure (cortex), repère les grosses boules violettes : ce sont les follicules où s'activent les lymphocytes."},
            {"obj": "×10 Cortex", "title": "Follicules lymphoïdes en activité", "url": "https://histologyguide.com/slideview/MH-076-077-078-lymph-node/10-slide-1.html", "kind": "poi", "match": ["outer cortex", "cortex"], "page": 1, "guide": "Le centre plus clair de chaque boule est un « centre germinatif » où les lymphocytes B se multiplient à toute vitesse."},
            {"obj": "×40 Lymphocytes", "title": "Foule dense de lymphocytes", "url": "https://histologyguide.com/slideview/MH-076-077-078-lymph-node/10-slide-1.html", "kind": "poi", "match": ["subcapsular sinus", "lymphocytes"], "page": 1, "guide": "Des milliers de noyaux ronds violets très serrés prêts à défendre l'organisme."},
        ],
    },
    {
        "id": "moelle-thymus", "num": "33",
        "title": "Moelle osseuse rouge & thymus : origine des défenses",
        "subtitle": "L'usine qui fabrique toutes les cellules du sang et forme les lymphocytes",
        "theme": "immunite", "niveau": ["3e"], "niveauLabel": "3e",
        "cours": "Toutes les cellules sanguines (globules rouges, plaquettes, phagocytes et lymphocytes) naissent dans la <b>moelle osseuse rouge</b>. Les lymphocytes T terminent ensuite leur maturation dans le <b>thymus</b>.",
        "keywords": ["moelle osseuse", "thymus", "cellule souche", "lymphocyte", "immunité", "sang", "3e"],
        "hgUrl": "https://histologyguide.com/slideview/MHS-304-bone-marrow/08-slide-1.html",
        "hgLabel": "Explorer la moelle osseuse sur HistologyGuide.org",
        "quiz": {
            "question": "Où sont fabriqués au départ tous les globules rouges, plaquettes et globules blancs ?",
            "choices": ["Dans la moelle osseuse rouge", "Dans les alvéoles pulmonaires", "Dans l'estomac", "Dans le cristallin de l'œil"],
            "answerIndex": 0,
            "explanation": "La moelle osseuse rouge abrite les cellules souches qui renouvellent sans cesse toutes les cellules du sang."
        },
        "views": [
            {"obj": "×10 Moelle rouge", "title": "Moelle osseuse rouge : usine du sang", "url": "https://histologyguide.com/slideview/MHS-304-bone-marrow/08-slide-1.html", "kind": "poi", "match": ["cellular environment"], "guide": "Entre quelques gouttes blanches (graisse), des milliers de jeunes cellules sanguines sont en fabrication."},
            {"obj": "×40 Cellules mères", "title": "Cellules en maturation et mégacaryocyte", "url": "https://histologyguide.com/slideview/MHS-304-bone-marrow/08-slide-1.html", "kind": "poi", "match": ["clusters of cells", "#1"], "guide": "On observe des grappes de futures cellules sanguines et de très grosses cellules qui fabriquent les plaquettes."},
            {"obj": "×10 Thymus", "title": "Thymus : école des lymphocytes T", "url": "https://histologyguide.com/slideview/MH-079-thymus/10-slide-1.html", "kind": "poi", "match": ["cortex"], "guide": "Dans cet organe situé au-dessus du cœur, les jeunes lymphocytes T apprennent à ne pas attaquer nos propres cellules."},
        ],
    },
]
