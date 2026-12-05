"""Maquette Festival des Hospitaliers (Nant, Aveyron) : trois trails sur deux jours, fin octobre.
Mise en page propre : anthracite et jaune de l'affiche 2026, code couleur des courses repris de l'affiche
(vert pour les Hospitaliers, rose pour le Larzac-Dourbie, ambre pour la Nantaise, rouge pour les enfants).
Structure : le week-end en deux volets (samedi de jour, dimanche à la frontale), les trois trails comparés
ligne à ligne, puis le 76 km étape par étape avec ses barrières horaires.
Usage : python3 _gabarit/sites/festival_hospitaliers.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'festival-hospitaliers', 'index.html')
SITE = 'https://www.festival-des-hospitaliers.com/'
FB = 'https://www.facebook.com/festivaldesHospitaliers'
IG = 'https://www.instagram.com/festival.des.hospitaliers/'
MAIL = 'inscriptions@festival-des-hospitaliers.com'
TEL = '07 70 61 76 61'
TELH = '+33770617661'
OBJ = 'mailto:' + MAIL + '?subject=Inscriptions%202027'

# Sources (relevé du 5 décembre 2026) :
#  - affiche officielle 2026 (dates, distances 14 / 29 / 76 km, horaires, courses enfants, partenaires, devise, couleurs)
#  - page d'attente du site officiel (mail, Facebook, Instagram)
#  - fiche jds.fr renseignée par l'agence départementale du tourisme (téléphone, mail, courses enfants, lieu)
#  - pacing-trail.fr et guide-ski.fr, octobre 2026 (dénivelés, barrières, ravitaillements, 17e édition, dossards)
#  - finishers.com (histoire, Ligue contre le cancer, matériel) ; statistik.d-u-v.org (palmarès, 76 km couru depuis 2010)
#  - corsenetinfos.corsica, octobre 2025 (inscriptions ouvertes mi-juin, complet en moins de dix jours)
#  - prochaine édition « fin octobre 2027 » : finishers.com et milesrepublic.com (date à confirmer)
T = [
    dict(id='hospitaliers', cls='grand c-h', nm='Trail des Hospitaliers', km='76', dp='3 990', dep='Dimanche, 5 h',
         trace='Par Sauclières et Saint-Jean-du-Bruel jusqu\'au Saint-Guiral, à 1 366 m, puis retour par Dourbies, Trèves et Cantobre.',
         bh='Sauclières 8 h, Dourbies 13 h 45, Trèves 16 h, Cantobre 19 h', rav='Liquide à Sauclières et à la croix des Prisonniers. Solide et liquide à Dourbies, Trèves et Cantobre.',
         prix='À confirmer'),
    dict(id='larzac-dourbie', cls='c-l', nm='Trail Larzac-Dourbie', km='29', dp='1 350', dep='Samedi, 14 h',
         trace='Entre le causse du Larzac et la vallée de la Dourbie, avec un retour par Cantobre.',
         bh='Loulette 16 h, Cantobre 18 h 15', rav='Liquide à Loulette. Solide et liquide à Cantobre.',
         prix='33 €'),
    dict(id='nantaise', cls='c-n', nm='La Nantaise', km='14', dp='540', dep='Samedi, 14 h 30',
         trace='Un tracé en huit autour de la Dourbie, au plus près du village.',
         bh='Aucune relevée', rav='Liquide à Vellas, au km 7.',
         prix='19 €'),
]

# Le 76 km, étape par étape (édition 2026). Pas de kilométrage pour Dourbies : les sources ne s'accordent pas.
ETAPES = [
    ('Nant', 'Départ à 5 h, au Claux', 'dep'),
    ('Sauclières', 'km 15, barrière à 8 h', 'bh'),
    ('Saint-Jean-du-Bruel', 'Sur la Dourbie, au pied des Cévennes', ''),
    ('Saint-Guiral', '1 366 m, le point haut du parcours', 'haut'),
    ('Dourbies', 'Barrière à 13 h 45', 'bh'),
    ('Trèves', 'km 52, barrière à 16 h', 'bh'),
    ('Cantobre', 'km 67, barrière à 19 h', 'bh'),
    ('Roc Nantais', 'Au-dessus du village, juste avant l\'arrivée', ''),
    ('Nant', 'Arrivée', 'dep'),
]

# Palmarès du grand trail : statistik.d-u-v.org (éditions 2021 à 2025, arrivants hommes + femmes)
PALM = [
    ('2025', 'Vincent Coiffard', '7 h 43 min 41 s', 'Marie Chasseray', '9 h 42 min 50 s', '450'),
    ('2024', 'Bruno Lecerf', '7 h 53 min 52 s', 'Marion Kerandel', '9 h 43 min 28 s', '441'),
    ('2023', 'Alex Molin Pradel', '7 h 28 min 54 s', 'Delphine Levasseur', '10 h 39 min 51 s', '460'),
    ('2022', 'Florian Petit', '7 h 51 min 22 s', 'Virginie Alleaud', '9 h 42 min 04 s', '419'),
    ('2021', 'Jean Blancheteau', '7 h 34 min 04 s', 'Lucie Bidault', '9 h 59 min 07 s', '355'),
]

# Partenaires relevés sur l'affiche 2026
PARTS_INST = ['ITRA National League', 'Région Occitanie', 'Département de l\'Aveyron', 'Département du Gard', 'Mont Aigoual Causses Cévennes',
              'Communauté de communes Larzac et Vallées', 'Causses et Cévennes']
PARTS = ['Commune de Nant', 'Commune du Causse-Bégon', 'Commune de Dourbies', 'Commune de Revens', 'Commune de Trèves',
         'Commune de Saint-Jean-du-Bruel', 'Commune de Sauclières', 'Association Saint-Jacques']

FALLBACK = ("Je n'ai pas cette information. Sur le site en ligne, je transmets la question aux bénévoles de l'organisation. "
            "En attendant, vous pouvez écrire à " + MAIL + ".")

chat_css, chat_html, chat_js = block(dict(
    acc='#232327', acc1='#3A3A40', acc2='#141416', ink='#18181B', bg='#F4F4F1', rgb='35,35,39',
    ini='FH', font="'Archivo',system-ui,sans-serif", bottom=24,
    tz='Une question sur le festival ?', small='Nant, Aveyron', title='Festival des Hospitaliers',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Festival des Hospitaliers</strong>.</p><p>Les trois trails, les barrières horaires du 76 km, les dossards, les inscriptions 2027… posez-moi votre question !</p>",
    fallback=FALLBACK,
    Q=[["🏔️ Les trails", "Quelles sont les trois courses ?"], ["📅 Date 2027", "Quelle est la date en 2027 ?"], ["⏱️ Barrières", "Quelles sont les barrières horaires du 76 km ?"],
       ["🎽 Dossards", "Où retirer mon dossard ?"], ["✍️ Inscriptions", "Quand ouvrent les inscriptions ?"], ["🧒 Enfants", "Y a-t-il des courses pour les enfants ?"]],
    R=[
        [['barriere', 'elimin', 'hors delai', 'temps limite'], "En 2026, sur le 76 km : Sauclières (km 15) à 8 h, Dourbies à 13 h 45, Trèves (km 52) à 16 h et Cantobre (km 67) à 19 h. Sur le Larzac-Dourbie : Loulette (km 10) à 16 h et Cantobre (km 22) à 18 h 15. Les barrières 2027 restent à confirmer."],
        [['ravito', 'ravitaill', 'gobelet', 'manger', 'boire'], "Les courses se font en semi-autonomie, sans gobelet fourni : prenez le vôtre. En 2026, sur le 76 km : liquide à Sauclières et à la croix des Prisonniers, solide et liquide à Dourbies, Trèves et Cantobre. Larzac-Dourbie : liquide à Loulette, complet à Cantobre. La Nantaise : liquide à Vellas (km 7)."],
        [['coureurs', 'participant', 'combien de monde', 'combien de personnes', 'arrivants'], "Plus de 1 300 coureurs prennent le départ sur les trois trails, et le nombre de dossards est volontairement limité. En 2025, 450 coureurs ont terminé le grand trail."],
        [['tarif', 'prix', 'cout', 'combien', '€', 'euro', 'payer'], "En 2026, le dossard coûtait 33 € pour le Trail Larzac-Dourbie et 19 € pour La Nantaise. Pour le 76 km et pour 2027, les tarifs restent à confirmer par l'organisation. 1 € par inscription est reversé à la Ligue contre le cancer."],
        [['dossard', 'retrait', 'retirer'], "En 2026, les dossards se retiraient le samedi à l'église Saint-Jacques, à Nant, et le dimanche de 3 h 30 à 4 h 45 au Claux pour le 76 km. Les horaires 2027 restent à confirmer."],
        [['enfant', 'jeune', 'kid', 'mini', 'barbaresque', 'durzon', 'fils', 'fille'], "Oui, trois courses enfants ont lieu le samedi, avec un départ à 13 h 15 en 2026 : la Petite Barbaresque (6-8 ans, 950 m, sans classement), le mini-trail du Durzon (9-10 ans, 1,7 km) et le mini-trail de la Dourbie (11-14 ans, 2,7 km). Une autorisation parentale est demandée."],
        [['materiel', 'obligatoire', 'frontale', 'baton', 'sac', 'equipement'], "Sur les éditions précédentes : au moins 1 litre d'eau, une réserve alimentaire, une frontale avec des piles de rechange et une couverture de survie. Les bâtons étaient tolérés après le 2e kilomètre. La liste 2027 sera celle du règlement, à confirmer."],
        [['cancer', 'ligue', 'octobre rose', 'solidaire', 'ruban'], "1 € par inscription est reversé à la Ligue contre le cancer, dans le cadre d'Octobre rose."],
        [['resultat', 'classement', 'palmares', 'vainqueur', 'gagn', 'record', 'chrono'], "Sur le grand trail en 2025 : Vincent Coiffard en 7 h 43 min 41 s et Marie Chasseray en 9 h 42 min 50 s. En 2024 : Bruno Lecerf et Marion Kerandel. Le palmarès des cinq dernières années est dans la partie « Le 76 km » de la page."],
        [['inscri', 'ouvr', 'complet', 'place', 'liste d\'attente'], "La date d'ouverture des inscriptions 2027 n'est pas encore annoncée. En 2025, elles ont ouvert à la mi-juin et les dossards sont partis en moins de dix jours : mieux vaut ne pas attendre. Pour être prévenu, écrivez à " + MAIL + "."],
        [['date', '2027', 'quand a lieu', 'quel jour', 'prochaine', 'week-end', 'weekend'], "La prochaine édition est annoncée pour la fin octobre 2027 ; les dates exactes restent à confirmer par l'organisation. La dernière édition, la 17e, a eu lieu les samedi 24 et dimanche 25 octobre 2026."],
        [['histoire', 'pourquoi', 'nom', 'origine', 'depuis', 'creation', 'c\'est quoi', 'edition'], "Le festival a lieu chaque année à Nant, en octobre, depuis 2009 ; le grand trail est couru depuis 2010 et l'édition 2026 était la 17e. Son nom vient des Hospitaliers, ces religieux qui, au Moyen Âge, accueillaient et soignaient les voyageurs."],
        [['itra', 'utmb', 'point', 'qualif', 'league'], "L'affiche 2026 porte le label ITRA National League : catégorie 20K pour le Trail Larzac-Dourbie, 100K pour le Trail des Hospitaliers. Pour 2027, c'est à confirmer auprès de l'organisation."],
        [['benevole', 'aider', 'coup de main'], "Le festival repose sur ses bénévoles. Pour proposer votre aide, écrivez à " + MAIL + "."],
        [['partenaire', 'sponsor', 'soutien'], "L'affiche 2026 cite l'ITRA National League, la Région Occitanie, les Départements de l'Aveyron et du Gard, la communauté de communes Larzac et Vallées et les communes traversées, de Nant à Sauclières."],
        [['contact', 'mail', 'telephone', 'joindre', 'appeler', 'ecrire', 'numero', 'facebook', 'instagram'], "Vous pouvez écrire à " + MAIL + " ou appeler le " + TEL + ". Le festival est aussi sur Facebook et Instagram."],
        [['76', '75', 'trail des hospitaliers', 'ultra', 'guiral', 'grand trail', 'long', 'nuit'], "Le Trail des Hospitaliers : 76 km et 3 990 m de dénivelé positif en 2026. Départ le dimanche à 5 h, à la frontale, du Claux. Il passe par Sauclières et Saint-Jean-du-Bruel, monte au Saint-Guiral (1 366 m) et revient par Dourbies, Trèves et Cantobre."],
        [['29', '30', 'larzac'], "Le Trail Larzac-Dourbie : 29 km et 1 350 m de dénivelé positif en 2026. Départ le samedi à 14 h. Deux barrières : Loulette (km 10) à 16 h et Cantobre (km 22) à 18 h 15. Dossard à 33 € en 2026."],
        [['14', '13', 'nantaise', 'court', 'debut', 'petit'], "La Nantaise : 14 km et 540 m de dénivelé positif en 2026, sur un tracé en huit autour de la Dourbie. Départ le samedi à 14 h 30. Un ravitaillement liquide à Vellas, au km 7. Dossard à 19 € en 2026."],
        [['course', 'trail', 'distance', 'parcours', 'epreuve', 'denivele', 'trois'], "Trois trails au départ de Nant : le Trail des Hospitaliers (76 km, 3 990 m de dénivelé, dimanche 5 h), le Trail Larzac-Dourbie (29 km, 1 350 m, samedi 14 h) et La Nantaise (14 km, 540 m, samedi 14 h 30). Ce sont les chiffres de 2026 ; ceux de 2027 restent à confirmer."],
        [['heure', 'horaire', 'depart', 'programme', 'samedi', 'dimanche'], "En 2026 : le samedi, courses enfants à 13 h 15, Trail Larzac-Dourbie à 14 h et La Nantaise à 14 h 30. Le dimanche, départ du Trail des Hospitaliers à 5 h. Les départs sont donnés au Claux, au centre de Nant."],
        [['nant', 'lieu', 'venir', 'acces', 'aveyron', 'claux', 'adresse', 'se trouve'], "Tout se passe à Nant, dans le sud de l'Aveyron, entre la vallée de la Dourbie et le causse du Larzac. Les départs sont donnés au Claux, au centre du village."],
        [['bonjour', 'salut', 'hello', 'coucou', 'bonsoir'], "Bonjour ! Posez-moi votre question sur le Festival des Hospitaliers."],
    ]))

CSS = r'''
:root{color-scheme:light;--nuit:#232327;--nuit2:#17171A;--jaune:#F7EB5E;--papier:#EFEFEC;--blanc:#fff;--encre:#18181B;--gris:#5A5A61;--ligne:rgba(24,24,27,.17);
--c-h:#88B844;--c-l:#C44C90;--c-n:#F0AC10;--c-e:#D03824;--f:'Archivo','DejaVu Sans',Verdana,sans-serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--blanc);color:var(--encre);font:17px/1.6 var(--f);overflow-wrap:break-word}
a{color:inherit}
a:focus-visible,button:focus-visible{outline:3px solid var(--c-l);outline-offset:3px}
sup{line-height:0;font-size:.7em}
.w{max-width:1180px;margin:0 auto;padding:0 32px}
h1,h2,h3{font-family:var(--f);font-stretch:75%;font-weight:800;line-height:1.02;margin:0}
.num{font-stretch:75%;font-weight:800;font-variant-numeric:tabular-nums}
.maq{background:#000;color:#fff;font-size:13px;line-height:1.45;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--jaune)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 26px;background:var(--jaune);color:var(--encre);text-decoration:none;font:700 16.5px/1.15 var(--f);transition:background .15s}
.btn:hover{background:#fff}
.btn.vide{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.85)}
.btn.vide:hover{background:rgba(255,255,255,.16)}

/* en-tête : le village vu d'en haut ; l'aplat anthracite reste si la photo manque */
.hero{position:relative;isolation:isolate;color:#fff;background:linear-gradient(160deg,#17171A 0,#2C2C31 55%,#4B4A3A 100%);min-height:min(800px,calc(100vh - 34px));display:flex;flex-direction:column;overflow:hidden}
.hero .ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 62%;z-index:-2}
img.ph,.bande img,.vue img{visibility:hidden}
img.ph.ok,.bande img.ok,.vue img.ok{visibility:visible}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(23,23,26,.92) 0,rgba(23,23,26,.76) 42%,rgba(23,23,26,.1) 80%),linear-gradient(0deg,rgba(23,23,26,.72) 0,rgba(23,23,26,0) 34%),linear-gradient(180deg,rgba(23,23,26,.55) 0,rgba(23,23,26,0) 22%)}
.hero>.w{width:100%;display:flex;flex-direction:column;flex:1}
.nav{display:flex;align-items:center;gap:30px;padding:22px 0}
.wm{font:800 23px/1 var(--f);font-stretch:75%;text-transform:uppercase;text-decoration:none;letter-spacing:.01em}
.wm small{display:block;font:500 13.5px/1.2 var(--f);font-stretch:100%;text-transform:none;letter-spacing:0;opacity:.85;margin-top:5px}
.nav ul{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:28px}
.nav ul a{text-decoration:none;font-weight:600;font-size:15.5px;padding:6px 0;border-bottom:2px solid transparent}
.nav ul a:hover{border-color:var(--jaune)}
.hero .in{margin:auto 0 0;padding:60px 0 70px}
.hero h1{font-size:clamp(42px,11.6vw,112px);font-stretch:66%;line-height:.88;text-transform:uppercase;letter-spacing:-.005em;overflow-wrap:normal}
.hero .date{display:inline-block;background:var(--jaune);color:var(--encre);font:800 clamp(18px,2.1vw,25px)/1.2 var(--f);font-stretch:75%;margin:26px 0 0;padding:7px 14px}
.hero .lead{font-size:19px;line-height:1.55;margin:18px 0 30px;max-width:33em}
.hero .row{display:flex;gap:14px;flex-wrap:wrap}

/* dernière édition : une phrase sur la bande jaune de l'affiche */
.dern{background:var(--jaune);color:var(--encre)}
.dern p{margin:0;padding:20px 0;font-size:18px;line-height:1.5;max-width:60em}
.dern b{font-weight:700}

.sec{padding:104px 0}
.sec h2{font-size:clamp(38px,5vw,68px);max-width:15em}
.sec .intro{max-width:40em;font-size:18.5px;color:var(--gris);margin:20px 0 48px}
.note{font-size:14.5px;line-height:1.55;color:var(--gris);margin:22px 0 0;max-width:62em}

/* le week-end : deux volets, le jour et la nuit */
.we{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.volet{padding:44px 44px 48px}
.volet.jour{background:var(--papier)}
.volet.nuit{background:var(--nuit);color:#fff}
.volet h3{font-size:40px;text-transform:uppercase}
.volet .quand{margin:8px 0 26px;font-size:16px;color:var(--gris)}
.volet.nuit .quand{color:rgba(255,255,255,.74)}
.hr{list-style:none;margin:0;padding:0}
.hr li{display:grid;grid-template-columns:112px minmax(0,1fr);gap:18px;align-items:baseline;padding:15px 0;border-top:1px solid var(--ligne)}
.volet.nuit .hr li{border-top-color:rgba(255,255,255,.2)}
.hr time{font-size:29px;line-height:1.05;white-space:nowrap}
.volet.nuit .hr time{color:var(--jaune)}
.hr span{font-size:16.5px;line-height:1.45}
.hr b{font-weight:700}
.pt{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:9px;background:var(--c)}
.c-h{--c:var(--c-h)}.c-l{--c:var(--c-l)}.c-n{--c:var(--c-n)}.c-e{--c:var(--c-e)}

/* bandeaux photo */
.bande{position:relative;isolation:isolate;margin:0;height:clamp(280px,40vw,540px);background:linear-gradient(120deg,#2C2C31 0,#3D4234 60%,#5A5F45 100%);display:flex;align-items:flex-end;overflow:hidden}
.bande img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.bande::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(23,23,26,.78) 0,rgba(23,23,26,0) 58%)}
.bande .w{width:100%;padding-bottom:30px;color:#fff}
.bande p{margin:0;font:800 clamp(30px,4.2vw,58px)/1 var(--f);font-stretch:75%;max-width:16em}
.bande figcaption{display:none;font-size:13.5px;opacity:.88;margin-top:10px}
.bande img.ok~.w figcaption{display:block}
.bande:not(:has(img.ok)){height:auto;padding-top:clamp(70px,9vw,120px)}

/* les trois trails, ligne à ligne */
.cmp{display:grid;grid-template-columns:minmax(0,1.14fr) minmax(0,1fr) minmax(0,1fr);grid-template-rows:repeat(7,auto)}
.tr{display:grid;grid-row:span 7;grid-template-rows:subgrid;padding:0 30px;border-left:1px solid var(--ligne);border-top:8px solid var(--c)}
.tr:first-child{border-left:0}
.tr.grand{background:var(--nuit);color:#fff;border-left:0}
.tr>*{padding:17px 0;border-top:1px solid var(--ligne);margin:0}
.tr.grand>*{border-top-color:rgba(255,255,255,.2)}
.tr>h3{border-top:0;padding:28px 0 6px;font-size:30px}
.tr .km{border-top:0;padding:0 0 22px;display:flex;flex-wrap:wrap;gap:6px 14px;align-items:baseline}
.tr .km b{font-size:88px;line-height:.9}
.tr .km i{font:800 20px/1 var(--f);font-stretch:75%;font-style:normal;background:var(--c);color:var(--encre);padding:5px 9px;align-self:center}
.tr .km span{flex-basis:100%;font-size:21px}
.tr dl{display:block}
.tr dt{font-size:14px;color:var(--gris);margin-bottom:3px}
.tr.grand dt{color:rgba(255,255,255,.68)}
.tr dd{margin:0;font-size:16.5px;line-height:1.45}
.tr dd.fort{font-weight:700;font-size:18px}

/* le 76 km, étape par étape */
.fil{background:var(--papier)}
.etapes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(9,minmax(0,1fr))}
.etapes li{position:relative;padding:36px 12px 0 0}
.etapes li::before{content:"";position:absolute;z-index:1;left:0;top:0;width:20px;height:20px;border-radius:50%;background:var(--papier);border:2px solid var(--encre)}
.etapes li:not(:last-child)::after{content:"";position:absolute;left:20px;right:0;top:9px;height:2px;background:var(--encre)}
.etapes li.bh::before{background:var(--encre)}
.etapes li.dep::before{background:var(--jaune)}
.etapes li.haut::before{background:var(--c-h);transform:scale(1.35)}
.etapes b{display:block;font-weight:700;font-size:16px;line-height:1.2}
.etapes span{display:block;font-size:14px;line-height:1.38;color:var(--gris);margin-top:6px}
.legende{display:flex;flex-wrap:wrap;gap:8px 26px;margin:34px 0 0;padding:0;list-style:none;font-size:14.5px;color:var(--gris)}
.legende li{display:flex;align-items:center;gap:9px}
.legende i{width:14px;height:14px;border-radius:50%;border:2px solid var(--encre);flex:none}
.legende .l1{background:var(--encre)}.legende .l2{background:var(--c-h)}.legende .l3{background:var(--jaune)}
.duo{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:56px;margin-top:72px;align-items:start}
.vue{position:relative;margin:0;aspect-ratio:4/3;background:linear-gradient(150deg,#3D4234 0,#2C2C31 100%);overflow:hidden}
.vue img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vue figcaption{position:absolute;left:0;right:0;bottom:0;padding:44px 20px 16px;color:#fff;font-size:15px;line-height:1.4;background:linear-gradient(0deg,rgba(23,23,26,.85),rgba(23,23,26,0))}
.palm h3{font-size:32px;margin-bottom:8px}
.palm p{margin:0 0 20px;color:var(--gris);font-size:16px}
.palm table{width:100%;border-collapse:collapse;font-size:15.5px;table-layout:fixed}
.palm th:first-child{width:74px}.palm th:last-child{width:76px}
.palm th{text-align:left;font-weight:500;font-size:14px;color:var(--gris);padding:0 12px 9px 0}
.palm td{padding:12px 12px 12px 0;border-top:1px solid var(--ligne);vertical-align:top;line-height:1.35}
.palm td:first-child{font-size:24px;white-space:nowrap}
.palm td small{display:block;color:var(--gris);font-size:13.5px}
.palm td:last-child,.palm th:last-child{text-align:right;padding-right:0;white-space:nowrap}

/* l'esprit */
.esprit{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:64px;align-items:start}
.esprit .txt p{font-size:18.5px;line-height:1.62;margin:22px 0 0;max-width:33em}
.esprit .txt .devise{font:800 30px/1.08 var(--f);font-stretch:75%;margin-top:34px;max-width:14em}
.esprit .devise small{display:block;font:400 14.5px/1.4 var(--f);font-stretch:100%;color:var(--gris);margin-top:10px}
.faits{list-style:none;margin:8px 0 0;padding:0}
.faits li{padding:20px 0;border-top:1px solid var(--ligne);display:grid;grid-template-columns:150px minmax(0,1fr);gap:20px;align-items:baseline;font-size:16.5px;line-height:1.5}
.faits li:last-child{border-bottom:1px solid var(--ligne)}
.faits b{justify-self:start;font-size:25px;line-height:1.1;background:var(--jaune);padding:5px 10px;white-space:nowrap}

/* inscriptions */
.insc{background:var(--nuit);color:#fff}
.insc .w{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:64px;align-items:start}
.insc h2{color:#fff}
.insc .txt p{font-size:18.5px;line-height:1.6;margin:22px 0 0;max-width:32em;color:rgba(255,255,255,.92)}
.insc .txt .btn{margin-top:32px}
.insc .txt .adr{font-size:15px;color:rgba(255,255,255,.72);margin-top:14px}
.tarifs{margin:6px 0 0;padding:0;list-style:none}
.tarifs li{display:flex;justify-content:space-between;gap:20px;align-items:baseline;padding:17px 0;border-top:1px solid rgba(255,255,255,.22);font-size:17px}
.tarifs li:last-child{border-bottom:1px solid rgba(255,255,255,.22)}
.tarifs b{font-size:29px;color:var(--jaune);white-space:nowrap}
.tarifs b.ac{font-size:17px;font-stretch:100%;font-weight:600;color:rgba(255,255,255,.82)}
.insc .note{color:rgba(255,255,255,.68)}
.insc h3{font-size:26px;margin-bottom:16px}

/* pratique et partenaires */
.prat{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:3px solid var(--encre)}
.prat div{padding:26px 26px 6px;border-left:1px solid var(--ligne)}
.prat div:first-child{border-left:0;padding-left:0}
.prat h3{font-size:24px;margin-bottom:10px}
.prat p{margin:0 0 10px;font-size:16px;line-height:1.52}
.part{margin-top:88px}
.part h3{font-size:32px}
.part>p{margin:8px 0 22px;color:var(--gris);font-size:16px}
.part ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.part li{padding:11px 16px;background:var(--papier);font-size:15.5px;line-height:1.25}
.part li.inst{background:var(--nuit);color:#fff;font-weight:600}

footer{background:var(--nuit2);color:#fff;padding:64px 0 120px;font-size:15.5px}
footer .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.5fr);gap:48px}
footer h3{font-size:22px;margin-bottom:12px}
footer p{margin:0 0 8px;line-height:1.55}
footer .gros a{font-size:17px;font-weight:600}
footer .small{font-size:13.5px;line-height:1.6;color:rgba(255,255,255,.72)}

@media(max-width:1060px){
 .nav ul{display:none}
 .etapes{grid-template-columns:minmax(0,1fr)}
 .etapes li{padding:0 0 22px 40px}
 .etapes li:not(:last-child)::after{left:9px;right:auto;top:20px;bottom:0;width:2px;height:auto}
 .etapes b{font-size:17px}.etapes span{font-size:15px;margin-top:3px}
 .duo{grid-template-columns:minmax(0,1fr);gap:44px;margin-top:56px}
 .prat{grid-template-columns:repeat(2,minmax(0,1fr))}
 .prat div:nth-child(odd){border-left:0;padding-left:0}
 .prat div:nth-child(n+3){border-top:1px solid var(--ligne)}
 .esprit,.insc .w{grid-template-columns:minmax(0,1fr);gap:44px}
}
@media(max-width:860px){
 .cmp{display:block}
 .tr{display:block;padding:0 22px 10px;border-left:0;margin-bottom:22px;background:var(--papier)}
 .tr>h3{padding-top:22px}
 .we{grid-template-columns:minmax(0,1fr)}
 footer .w{grid-template-columns:minmax(0,1fr);gap:34px}
}
@media(max-width:760px){
 body{font-size:16px}
 .w{padding:0 18px}
 .hero{min-height:calc(100vh - 86px);min-height:calc(100svh - 86px)}
 .hero .ph{object-position:50% 50%}
 .hero::after{background:linear-gradient(180deg,rgba(23,23,26,.86) 0,rgba(23,23,26,.74) 48%,rgba(23,23,26,.08) 82%)}
 .nav{display:none}
 .hero .in{margin:0;padding:34px 0 210px}
 .hero .date{margin-top:20px;font-size:17px}
 .hero .lead{font-size:16.5px;margin:14px 0 22px}
 .hero .row{gap:10px;flex-wrap:nowrap}
 .hero .row .btn{flex:1 1 0;padding:0 6px;font-size:15px;text-align:center}
 .dern p{font-size:16.5px;padding:18px 0}
 .sec{padding:68px 0}
 .sec .intro{font-size:17px;margin:16px 0 34px}
 .volet{padding:32px 18px 34px}
 .volet h3{font-size:34px}
 .hr li{grid-template-columns:86px minmax(0,1fr);gap:12px}
 .hr time{font-size:24px}
 .tr .km b{font-size:76px}
 .faits li{grid-template-columns:minmax(0,1fr);gap:8px}
 .prat{grid-template-columns:minmax(0,1fr)}
 .prat div{border-left:0;padding-left:0;padding-right:0;border-top:1px solid var(--ligne)}
 .prat div:first-child{border-top:0}
 .part{margin-top:60px}
 .palm table{font-size:15px}
 .palm td:first-child{font-size:21px}
 .palm th:first-child{width:60px}.palm th:last-child{width:66px}
 .palm td{padding-right:8px}
 footer{padding:48px 0 116px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

trails = ''
for t in T:
    trails += f'''<article class="tr {t['cls']}" id="{t['id']}">
 <h3>{t['nm']}</h3>
 <p class="km"><b class="num">{t['km']}</b><i>km</i><span class="num">{t['dp']} m de dénivelé positif</span></p>
 <dl><dt>Départ</dt><dd class="fort">{t['dep']}</dd></dl>
 <dl><dt>Le tracé</dt><dd>{t['trace']}</dd></dl>
 <dl><dt>Barrières horaires</dt><dd>{t['bh']}</dd></dl>
 <dl><dt>Ravitaillements</dt><dd>{t['rav']}</dd></dl>
 <dl><dt>Dossard en 2026</dt><dd class="fort">{t['prix']}</dd></dl>
</article>
'''

etapes = ''.join('<li class="%s"><b>%s</b><span>%s</span></li>' % (c, n, d) for n, d, c in ETAPES)
palm = ''.join('<tr><td class="num">%s</td><td>%s<small>%s</small></td><td>%s<small>%s</small></td><td class="num">%s</td></tr>' % p for p in PALM)
parts = ''.join('<li class="inst">%s</li>' % p for p in PARTS_INST) + ''.join('<li>%s</li>' % p for p in PARTS)

BODY = f'''
<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Festival des Hospitaliers. Ce n'est pas le site officiel.</span><a href="{SITE}">Site officiel</a></div>

<header class="hero" id="haut">
 <img class="ph" src="hero.jpg" alt="" onload="this.classList.add('ok')">
 <div class="w">
  <nav class="nav" aria-label="Navigation principale">
   <a class="wm" href="#haut">Festival des Hospitaliers<small>Nant, Aveyron</small></a>
   <ul><li><a href="#week-end">Le week-end</a></li><li><a href="#trails">Les trois trails</a></li><li><a href="#le-76">Le 76 km</a></li><li><a href="#inscriptions">Inscriptions</a></li><li><a href="#contact">Contact</a></li></ul>
  </nav>
  <div class="in">
   <h1>Festival des Hospitaliers</h1>
   <p class="date">Fin octobre 2027 à Nant, dates à confirmer</p>
   <p class="lead">Trois trails au départ du village, entre la vallée de la Dourbie et le causse du Larzac. Le samedi après-midi pour les deux plus courts, le dimanche à 5 h, à la frontale, pour les 76 km.</p>
   <div class="row"><a class="btn" href="#trails">Les trois trails</a><a class="btn vide" href="#inscriptions">Inscriptions 2027</a></div>
  </div>
 </div>
</header>

<div class="dern"><div class="w"><p>Dernière édition, la 17<sup>e</sup> : <b>samedi 24 et dimanche 25 octobre 2026</b>. Plus de 1 300 coureurs sur les trois trails, et un nombre de dossards volontairement limité.</p></div></div>

<section class="sec" id="week-end"><div class="w">
 <h2>Un samedi dans la vallée, un dimanche à la frontale</h2>
 <p class="intro">Le festival tient en deux jours. Tous les départs sont donnés au Claux, au centre de Nant.</p>
 <div class="we">
  <div class="volet jour">
   <h3>Samedi</h3>
   <p class="quand">Les enfants d'abord, puis les deux trails de l'après-midi.</p>
   <ol class="hr">
    <li><time class="num">Le jour</time><span>Retrait des dossards à l'église Saint-Jacques</span></li>
    <li><time class="num">13 h 15</time><span><i class="pt c-e"></i><b>Courses enfants</b> : la Petite Barbaresque, le mini-trail du Durzon et le mini-trail de la Dourbie</span></li>
    <li><time class="num">14 h</time><span><i class="pt c-l"></i><b>Trail Larzac-Dourbie</b>, 29 km</span></li>
    <li><time class="num">14 h 30</time><span><i class="pt c-n"></i><b>La Nantaise</b>, 14 km</span></li>
   </ol>
  </div>
  <div class="volet nuit">
   <h3>Dimanche</h3>
   <p class="quand">Le grand trail part de nuit, bien avant le lever du jour.</p>
   <ol class="hr">
    <li><time class="num">3 h 30</time><span>Derniers dossards au Claux, jusqu'à 4 h 45</span></li>
    <li><time class="num">5 h</time><span><i class="pt c-h"></i><b>Trail des Hospitaliers</b>, 76 km</span></li>
    <li><time class="num">8 h</time><span>Première barrière horaire, à Sauclières</span></li>
    <li><time class="num">19 h</time><span>Dernière barrière, à Cantobre, au km 67</span></li>
   </ol>
  </div>
 </div>
 <p class="note">Horaires de l'édition 2026. Le programme 2027 sera confirmé par l'organisation.</p>
</div></section>

<figure class="bande">
 <img src="dourbie.jpg" alt="Le pont médiéval sur la Dourbie, à Nant" style="object-position:50% 46%" onload="this.classList.add('ok')">
 <div class="w"><p>Nant, au bord de la Dourbie.</p><figcaption>Le pont médiéval sur la Dourbie, à Nant</figcaption></div>
</figure>

<section class="sec" id="trails"><div class="w">
 <h2>Trois trails, trois tracés différents</h2>
 <p class="intro">Les trois courses partent de Nant mais ne passent ni par les mêmes sentiers ni par les mêmes sommets. Elles se courent en semi-autonomie, avec son propre gobelet.</p>
 <div class="cmp">
{trails} </div>
 <p class="note">Distances de l'affiche 2026 ; dénivelés, barrières et ravitaillements de la même édition. Le tarif du 76 km et tous les chiffres de 2027 restent à confirmer par l'organisation.</p>
</div></section>

<figure class="bande">
 <img src="guiral.jpg" alt="Les crêtes boisées vues depuis le rocher de Saint-Guiral" style="object-position:50% 40%" onload="this.classList.add('ok')">
 <div class="w"><p>Le Saint-Guiral, 1 366 m : le point haut des 76 km.</p><figcaption>Vue depuis le rocher de Saint-Guiral</figcaption></div>
</figure>

<section class="sec fil" id="le-76"><div class="w">
 <h2>Le 76 km, étape par étape</h2>
 <p class="intro">Le Trail des Hospitaliers quitte Nant à 5 h, monte jusqu'au Saint-Guiral et redescend par Dourbies, Trèves et Cantobre. Quatre barrières horaires jalonnent la journée.</p>
 <ol class="etapes">{etapes}</ol>
 <ul class="legende"><li><i class="l3"></i>Départ et arrivée</li><li><i class="l1"></i>Barrière horaire</li><li><i class="l2"></i>Point haut</li></ul>
 <div class="duo">
  <figure class="vue">
   <img src="cantobre.jpg" alt="Le village de Cantobre, perché sur son rocher" onload="this.classList.add('ok')">
   <figcaption>Cantobre, au km 67 : la dernière barrière horaire avant Nant.</figcaption>
  </figure>
  <div class="palm">
   <h3>Les cinq derniers vainqueurs</h3>
   <p>Le grand trail est couru depuis 2010.</p>
   <table>
    <thead><tr><th scope="col">Année</th><th scope="col">Hommes</th><th scope="col">Femmes</th><th scope="col">Arrivants</th></tr></thead>
    <tbody>{palm}</tbody>
   </table>
  </div>
 </div>
</div></section>

<section class="sec" id="esprit"><div class="w esprit">
 <div class="txt">
  <h2>Pourquoi les Hospitaliers</h2>
  <p>Au Moyen Âge, les Hospitaliers étaient des religieux qui ouvraient leur porte aux voyageurs et soignaient les malades. Le festival leur a pris son nom, et l'idée qui va avec : recevoir les coureurs plutôt que les compter.</p>
  <p>D'où un rendez-vous à taille humaine, chaque année en octobre, entre le Larzac, les Causses et les Cévennes.</p>
  <p class="devise">« Laissez votre empreinte dans l'histoire. »<small>La devise de l'affiche 2026</small></p>
 </div>
 <ul class="faits">
  <li><b class="num">2009</b><span>Première édition du festival à Nant. Celle de 2026 était la 17<sup>e</sup>.</span></li>
  <li><b class="num">1 €</b><span>Reversé à la Ligue contre le cancer sur chaque inscription, dans le cadre d'Octobre rose.</span></li>
  <li><b class="num">0 gobelet</b><span>Aucun gobelet n'est fourni aux ravitaillements : chacun court avec le sien.</span></li>
  <li><b class="num">6 à 14 ans</b><span>Trois courses enfants le samedi, de 950 m à 2,7 km.</span></li>
 </ul>
</div></section>

<section class="sec insc" id="inscriptions"><div class="w">
 <div class="txt">
  <h2>Inscriptions 2027 : ouverture à confirmer</h2>
  <p>La date d'ouverture n'est pas encore annoncée. En 2025, les inscriptions ont ouvert à la mi-juin et tous les dossards étaient partis en moins de dix jours.</p>
  <p>Pour connaître la date dès qu'elle est fixée, le plus simple est d'écrire à l'organisation.</p>
  <a class="btn" href="{OBJ}">Écrire à l'organisation</a>
  <p class="adr">{MAIL}</p>
 </div>
 <div>
  <h3>Ce que coûtait le dossard en 2026</h3>
  <ul class="tarifs">
   <li><span>Trail des Hospitaliers, 76 km</span><b class="num ac">à confirmer</b></li>
   <li><span>Trail Larzac-Dourbie, 29 km</span><b class="num">33 €</b></li>
   <li><span>La Nantaise, 14 km</span><b class="num">19 €</b></li>
  </ul>
  <p class="note">Tarifs 2027 à confirmer. 1 € par inscription est reversé à la Ligue contre le cancer.</p>
 </div>
</div></section>

<section class="sec" id="pratique"><div class="w">
 <h2>Avant de venir</h2>
 <p class="intro">Ces repères viennent des dernières éditions. Le règlement 2027 fera foi dès sa publication.</p>
 <div class="prat">
  <div><h3>Les départs</h3><p>Au Claux, au centre de Nant, pour les trois trails comme pour les courses enfants.</p></div>
  <div><h3>Dossards</h3><p>Le samedi à l'église Saint-Jacques. Le dimanche avant le départ du 76 km, au Claux, de 3 h 30 à 4 h 45.</p></div>
  <div><h3>Dans le sac</h3><p>Au moins 1 litre d'eau, de quoi manger, une frontale avec des piles de rechange et une couverture de survie. Les bâtons sont tolérés après le 2<sup>e</sup> kilomètre.</p></div>
  <div><h3>Enfants</h3><p>La Petite Barbaresque pour les 6-8 ans, 950 m sans classement. Le mini-trail du Durzon pour les 9-10 ans, 1,7 km. Celui de la Dourbie pour les 11-14 ans, 2,7 km. Autorisation parentale demandée.</p></div>
 </div>
 <div class="part"><h3>Partenaires</h3><p>Ceux de l'édition 2026, d'après l'affiche.</p><ul>{parts}</ul></div>
</div></section>

<footer id="contact"><div class="w">
 <div class="gros"><h3>Nous joindre</h3><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="tel:{TELH}">{TEL}</a></p><p><a href="{FB}">Facebook</a>, <a href="{IG}">Instagram</a></p></div>
 <div><h3>Le festival</h3><p>Festival des Hospitaliers<br>12230 Nant, Aveyron</p><p>Prochaine édition : fin octobre 2027, dates à confirmer.</p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le 5 décembre 2026 sur l'affiche 2026 du festival, sur la fiche de l'événement tenue par l'agence départementale du tourisme, dans les comptes rendus de course d'octobre 2026, sur finishers.com et sur statistik.d-u-v.org. Tout ce qui concerne 2027 est à confirmer par l'organisation.</p><p class="small">Photos Wikimedia Commons, recadrées. Vue générale de Nant : Laurent Hosansky, CC BY-SA 3.0. Pont sur la Dourbie à Nant : Daniel Villafruela, CC BY-SA 4.0. Vue depuis le Saint-Guiral : Pascal Pialot, CC BY-SA 4.0. Cantobre : Jacques Mossot, CC BY-SA 4.0.</p></div>
</div></footer>
'''

# espaces insécables : heures, unités, milliers, ponctuation haute
BODY = re.sub(r'(\d) (h|km|m|min|s|ans)\b', '\\1\u00a0\\2', BODY)
BODY = re.sub(r'(\d) €', '\\1\u00a0€', BODY)
BODY = re.sub(r'\bh (\d\d)\b', 'h\u00a0\\1', BODY)
BODY = re.sub(r'(\d) (\d{3})\b', '\\1\u00a0\\2', BODY)
BODY = re.sub(r'min (\d\d)\b', 'min\u00a0\\1', BODY)
BODY = BODY.replace(' :', '\u00a0:').replace('« ', '«\u00a0').replace(' »', '\u00a0»')

PAGE = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Festival des Hospitaliers, Nant : maquette de site par EventLyx</title>
<link rel="preload" as="image" href="hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap">
<style>{CSS}{chat_css}
/* bulle de l'assistant : le jaune de l'affiche, lisible sur fond clair comme sur fond sombre */
.cb{{background:var(--jaune);color:var(--encre);box-shadow:0 8px 24px rgba(0,0,0,.35)}}
</style></head><body>
{BODY}
{chat_html}
{chat_js}
</body></html>
'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(PAGE)
print(OUT, len(PAGE))
