"""Maquette Ardennes Méga Trail (Athletic Bélair Club, Les Hautes-Rivières) : 5 courses sur 3 jours.
Mise en page propre : noir, orange et jaune de l'affiche de la course, gris de la roche ; tableau des trois jours
(jeudi, vendredi, samedi) avec les départs de nuit sur fond sombre, règle des distances de 15 km à 100 miles,
fiches dépliables. Les dates 2027 n'étant pas confirmées, tout le programme est celui de l'édition 2026 et le dit.
Photos (Wikimedia Commons, FrDr) : hero.jpg, roc.jpg, semoy.jpg, foret.jpg, avec un fond de repli en dégradé.
Usage : python3 _gabarit/sites/ardennes_megatrail.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'ardennes-megatrail')
OUT = os.path.join(DIR, 'index.html')
SITE = 'https://www.ardennes-megatrail.com/'
REG = 'https://www.ardennes-megatrail.com/documents/reglement_2026.pdf'
RESULTATS = 'https://www.ardennes-megatrail.com/documents/resultats/'
LOGER = 'https://www.ardennes-megatrail.com/documents/hebergements.pdf'
LETTRE = 'https://eepurl.com/bHRbWD'
BENEV = 'https://vorg.fr/athleticbelairclub/amt'
IMPACT = 'https://www.ardennes-megatrail.com/documents/impact/amt_en_chiffres.pdf'
ETUDE = 'https://www.ardennes-megatrail.com/documents/impact/etude_impact_economique.pdf'
FB = 'https://www.facebook.com/ArdennesMegaTrail'
IG = 'https://www.instagram.com/ardennesmegatrail'
MAIL = 'contact@ardennes-megatrail.com'
# Ligne de crédit des photos, affichée au pied de page.
WM = 'https://commons.wikimedia.org/wiki/File:'
CREDITS = ('Photos de FrDr, Wikimedia Commons, recadrées : '
           '<a href="' + WM + 'Vall%C3%A9e_de_la_Semoy,_Parc_naturel_r%C3%A9gional_des_Ardennes_03.jpg">vallée de la Semoy</a>, '
           '<a href="' + WM + 'Vall%C3%A9e_de_la_Semoy,_Parc_naturel_r%C3%A9gional_des_Ardennes_01.jpg">prairies de la Semoy</a> et '
           '<a href="' + WM + 'Ruisseau_Saint-Jean,_Vallon_de_Linchamps,_Parc_naturel_r%C3%A9gional_des_Ardennes_06.jpg">ruisseau Saint-Jean</a> '
           '(<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr">CC BY-SA 4.0</a>), '
           '<a href="' + WM + 'Roc_la_Tour,_Parc_naturel_r%C3%A9gional_des_Ardennes_01.jpg">Roc la Tour</a> '
           '(<a href="https://creativecommons.org/licenses/by/4.0/deed.fr">CC BY 4.0</a>).')

# Édition 2026 (18 au 20 juin), relevée le 5 décembre 2026 sur ardennes-megatrail.com et dans le règlement 2026.
C = [
    dict(id='cds', code='CDS', nm='Crêtes de Semoy', km='15 km', kmv=15, dp='500 m', jour='Samedi', h='17 h 00',
         rav='1 point d\'eau, puis l\'arrivée', bh='1', prix='de 18 € à 30 €', utmb='', par='Cuvée d\'Arthur',
         mat='Gobelet, téléphone, couverture de survie, sifflet.', plus='La plus accessible des cinq. Podium le samedi à 20 h 00.'),
    dict(id='lst', code='LST', nm='Le Saut Thibault', km='35 km', kmv=35, dp='1 300 m', jour='Vendredi', h='18 h 00',
         rav='3, dont 2 solides, puis l\'arrivée', bh='2', prix='de 30 € à 60 €', utmb='UTMB Index 20K', par='Crédit Mutuel',
         mat='Gobelet, téléphone, couverture de survie, sifflet, lampe frontale et frontale ou batterie de secours.',
         plus='Départ en fin d\'après-midi, arrivée à la tombée du jour ou à la frontale. Podium le vendredi à 22 h 00.'),
    dict(id='rlt', code='RLT', nm='Roc La Tour', km='55 km', kmv=55, dp='2 300 m', jour='Samedi', h='5 h 00',
         rav='4, dont 2 solides, puis l\'arrivée', bh='4', prix='de 50 € à 80 €', utmb='UTMB Index 50K', par='Ambition Pro',
         mat='Gobelet, téléphone, couverture de survie, sifflet.', plus='Podium le samedi à 13 h 30.'),
    dict(id='amt', code='AMT', nm='Ardennes Méga Trail', km='90 km', kmv=90, dp='4 000 m', jour='Samedi', h='0 h 01',
         rav='8, dont 4 solides, puis l\'arrivée', bh='8', prix='de 85 € à 135 €', utmb='UTMB Index 100K', par='Groupe Coquet',
         mat='Gobelet, téléphone, couverture de survie, sifflet, lampe frontale et frontale ou batterie de secours.',
         plus='La course d\'origine, lancée en 2009. Un sac d\'allègement à la base de la Petite Commune (km 49), seule zone d\'assistance autorisée. '
              'Trophées Stéphane Laidie (premier Ardennais) et Jean-Claude Sant (première Ardennaise). Podium le samedi à 14 h 00.'),
    dict(id='supramt', code='Supr\'AMT', nm='Supr\'AMT, 100 miles', km='160 km', kmv=160, dp='7 000 m', jour='Jeudi', h='23 h 30',
         rav='12, dont 8 solides, puis l\'arrivée', bh='9', prix='de 135 € à 240 €', utmb='', par='Europe',
         mat='Gobelet, téléphone, couverture de survie, sifflet, lampe frontale et frontale ou batterie de secours.',
         plus='Nouveauté 2026, limitée à 160 coureurs. Accueil à la base de Newet à 18 h 00, bus à 19 h 00 vers le fort de Charlemont, à Givet. '
              'Une première partie d\'environ 75 km, non chronométrée, ramène aux Hautes-Rivières (douches, lits de camp, ravitaillement), '
              'puis les coureurs prennent le départ de l\'AMT avec les autres. Deux sacs d\'allègement. Podium le samedi à 14 h 30.'),
]

chat_css, chat_html, chat_js = block(dict(
    acc='#C04428', acc1='#DA6A3C', acc2='#8F2E18', ink='#17191B', bg='#F6F4EF', rgb='192,68,40',
    ini='AMT', font="'Fira Sans',system-ui,sans-serif", bottom=24,
    tz="Une question sur l'Ardennes Méga Trail ?", small='Les Hautes-Rivières, Ardennes', title='Ardennes Méga Trail',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant de l'<strong>Ardennes Méga Trail</strong>.</p><p>Les 5 courses, le déroulé des trois jours, le matériel obligatoire, le retrait des dossards… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question aux bénévoles de l'organisation. En attendant, vous pouvez écrire à contact@ardennes-megatrail.com.",
    Q=[["🏔️ Les courses", "Quelles sont les 5 courses ?"], ["📅 Dates 2027", "Quelles sont les dates en 2027 ?"], ["🌙 Les départs", "À quelle heure partent les courses ?"],
       ["🎽 Dossards", "Où retirer mon dossard ?"], ["🎒 Matériel", "Quel est le matériel obligatoire ?"], ["🧒 Enfants", "Y a-t-il des courses pour les enfants ?"]],
    R=[
        [['annul', 'rembours', 'revente', 'revendre', 'transfert', 'blesse', 'plus courir', 'assurance'], "Règlement 2026 : avec l'assurance prise à l'inscription, remboursement complet hors frais de plateforme. Sans assurance : revente du dossard sur la plateforme (5 €), transfert au retrait des dossards (5 €), ou remboursement de 50 % sur justificatif médical ou professionnel."],
        [['retrait', 'dossard'], "En 2026, les dossards se retiraient au magasin Decathlon de Charleville-Mézières du samedi 13 au jeudi 18 juin, puis à la base de Newet, aux Hautes-Rivières : jeudi de 18 h 00 à 20 h 00 (Supr'AMT seulement), vendredi de 16 h 00 à 22 h 00 et samedi de 15 h 00 à 16 h 45. Pièce d'identité et téléphone portable demandés. Les horaires 2027 sont à confirmer."],
        [['2027', 'prochaine', 'date', 'quel jour', 'quand a lieu', 'c\'est quand'], "Les dates de l'édition 2027 sont à confirmer par l'organisation. La 16e édition s'est courue du jeudi 18 au samedi 20 juin 2026, aux Hautes-Rivières. Le programme affiché sur cette page est celui de 2026."],
        [['tarif', 'prix', 'cout', 'combien', '€'], "Tarifs de l'édition 2026, selon la date d'inscription : CDS de 18 € à 30 €, LST de 30 € à 60 €, RLT de 50 € à 80 €, AMT de 85 € à 135 €, Supr'AMT de 135 € à 240 €. Courses enfants : 5 € ou 8 €. Randonnée : 5 €. Les tarifs 2027 sont à confirmer."],
        [['materiel', 'obligatoire', 'frontale', 'gobelet', 'sifflet'], "Sur toutes les courses : gobelet (aucun n'est fourni aux ravitaillements), téléphone allumé, couverture de survie et sifflet. Sur le LST, l'AMT et le Supr'AMT s'ajoutent la lampe frontale et une frontale ou une batterie de secours. Tout objet manquant vaut une pénalité de temps (règlement 2026)."],
        [['pps', 'certificat', 'licence', 'medical'], "Il faut une licence FFA compétition (ou d'une fédération agréée) ou, pour les majeurs non licenciés, un Parcours Prévention Santé (PPS) fait sur pps.athle.fr. Pour les mineurs non licenciés : le questionnaire de santé FFA."],
        [['enfant', 'kid', 'jeune', 'ado', 'newet', 'hatrelles', 'enfer'], "Trois courses AMT Kids en 2026 : L'Enfer des Kids (3 km, 14 à 17 ans, vendredi à 19 h 30, chronométrée, 8 €), Le P'tit Newet (800 m, moins de 10 ans, samedi à 10 h 00, 5 €) et La Ronde des Hatrelles (1,6 km, 10 à 14 ans, samedi à 10 h 15, 5 €). Une médaille pour chaque enfant."],
        [['rando', 'marche', 'marcher'], "Une randonnée de 10 km et 300 m de dénivelé figurait au règlement 2026 : départ libre entre 9 h 00 et 10 h 00, 5 €."],
        [['heberg', 'dormir', 'loger', 'hotel', 'gite', 'camping'], "L'organisation publie une liste d'hébergements en PDF : le lien est dans la partie « Pratique » de la page."],
        [['benevole', 'aider'], "L'édition 2025 a réuni 370 bénévoles. Pour rejoindre l'équipe, le lien vers la plateforme bénévoles est en bas de la page."],
        [['utmb', 'index', 'itra', 'points'], "Trois courses portent un UTMB Index : le LST (20K), le RLT (50K) et l'AMT (100K)."],
        [['supr', '100 miles', 'miles', '160', 'givet', 'charlemont'], "Le Supr'AMT, nouveauté 2026 : 100 miles (environ 160 km) et 7 000 m de dénivelé, 160 coureurs au plus. Bus à 19 h 00 le jeudi depuis la base de Newet vers le fort de Charlemont, à Givet, départ à 23 h 30. Après environ 75 km non chronométrés jusqu'aux Hautes-Rivières, les coureurs repartent avec l'AMT."],
        [['rlt', 'roc la tour', '55'], "Le Roc La Tour (RLT) : 55 km et 2 300 m de dénivelé. En 2026, départ le samedi à 5 h 00. 4 ravitaillements dont 2 solides, 4 barrières horaires. UTMB Index 50K."],
        [['lst', 'saut thibault', 'thibaut', '35'], "Le Saut Thibault (LST) : 35 km et 1 300 m de dénivelé. En 2026, départ le vendredi à 18 h 00. 3 ravitaillements dont 2 solides, 2 barrières horaires. UTMB Index 20K. Frontale obligatoire."],
        [['cds', 'cretes', 'semoy', '15 km', 'debut', 'accessible', 'facile'], "Les Crêtes de Semoy (CDS) : 15 km et 500 m de dénivelé, la plus accessible. En 2026, départ le samedi à 17 h 00. Un point d'eau sur le parcours, une barrière horaire."],
        [['90', 'amt', 'mega trail', 'ultra'], "L'Ardennes Méga Trail (AMT) : 90 km et 4 000 m de dénivelé. En 2026, départ le samedi à 0 h 01. 8 ravitaillements dont 4 solides, 8 barrières horaires, un sac d'allègement à la Petite Commune (km 49). UTMB Index 100K."],
        [['ravito', 'ravitaill', 'manger', 'boire'], "En 2026 : 1 point d'eau sur le CDS, 3 ravitaillements sur le LST, 4 sur le RLT, 8 sur l'AMT et 12 sur le Supr'AMT, plus celui de l'arrivée. Aucun gobelet n'est fourni : prenez le vôtre."],
        [['barriere', 'temps limite', 'limite'], "En 2026 : 1 barrière horaire sur le CDS, 2 sur le LST, 4 sur le RLT, 8 sur l'AMT et 9 sur le Supr'AMT. Leur détail est dans le règlement, en lien dans la partie « Pratique »."],
        [['parking', 'garer', 'stationn', 'voiture', 'covoit'], "Le règlement 2026 demande de se garer uniquement dans les zones balisées et recommande fortement le covoiturage."],
        [['resultat', 'classement'], "Les classements des éditions passées sont en ligne : le lien « Résultats » est en bas de la page."],
        [['impact', 'chiffre', 'participant', 'combien de coureurs', 'nuitee'], "Plus de 3 000 participants en 2025. L'organisation chiffre l'impact de la course à 1,74 million d'euros pour les Ardennes, avec environ 2 700 nuitées, et 88 % des visiteurs venus d'ailleurs disent vouloir revenir."],
        [['histoire', 'depuis', 'organis', 'belair', 'club', 'association'], "La course est organisée depuis 2009 par l'Athletic Bélair Club, de Charleville-Mézières. La 16e édition s'est courue en juin 2026."],
        [['contact', 'mail', 'telephone', 'joindre', 'appeler', 'ecrire'], "Vous pouvez écrire à contact@ardennes-megatrail.com, ou par courrier : Athletic Bélair Club, BP 10006, 08005 Charleville-Mézières Cedex. L'organisation ne publie pas de numéro de téléphone."],
        [['inscri', 'inscrire', 'ultratiming', 'ouverture'], "La date d'ouverture des inscriptions 2027 n'est pas encore annoncée sur le site. En 2026, elles se faisaient en ligne sur Ultratiming, jusqu'au 7 juin. La lettre d'information de la course permet d'être prévenu."],
        [['heure', 'horaire', 'depart', 'programme', 'partent', 'jeudi', 'vendredi', 'samedi', 'podium'], "Déroulé 2026 : jeudi, Supr'AMT à 23 h 30. Vendredi, LST à 18 h 00 et Enfer des Kids à 19 h 30. Samedi, AMT à 0 h 01, RLT à 5 h 00, courses enfants à 10 h 00 et 10 h 15, CDS à 17 h 00. Le déroulé 2027 est à confirmer."],
        [['ou ', 'lieu', 'venir', 'acces', 'adresse', 'hautes-rivieres', 'village'], "Le village de la course est à la base sportive de Newet, aux Hautes-Rivières (08800), dans la vallée de la Semoy. Le Supr'AMT, lui, part du fort de Charlemont, à Givet."],
        [['course', 'distance', 'parcours', 'epreuve', 'denivel'], "Cinq courses : Crêtes de Semoy (15 km, 500 m D+), Le Saut Thibault (35 km, 1 300 m D+), Roc La Tour (55 km, 2 300 m D+), Ardennes Méga Trail (90 km, 4 000 m D+) et Supr'AMT (100 miles, 7 000 m D+). S'y ajoutent trois courses enfants et une randonnée."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur l'Ardennes Méga Trail."],
    ]))

CSS = r'''
:root{color-scheme:light;--ardoise:#2B2E31;--nuit:#131415;--braise:#CE4E34;--braise2:#B23F27;--jour:#F6EDC6;--clair:#ECE7DA;--pierre:#F4F2ED;--fer:#F2DC4A;--fer2:#E3C92C;--encre:#17191B;--gris:#5E6063;--ligne:rgba(23,25,27,.16);--f:'Fira Sans',system-ui,sans-serif;--ft:'Archivo Black','Arial Black',system-ui,sans-serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--pierre);color:var(--encre);font:17px/1.6 var(--f)}
a{color:inherit}
a:focus-visible,summary:focus-visible,button:focus-visible{outline:3px solid var(--fer);outline-offset:3px}
.w{max-width:1180px;margin:0 auto;padding:0 32px}
h1,h2,h3{font-family:var(--ft);font-weight:400;letter-spacing:-.015em;line-height:1.02;margin:0}
.maq{background:#000;color:#fff;font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--fer)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;background:var(--fer);color:var(--encre);text-decoration:none;font:600 16px/1.2 var(--f);border-radius:3px;transition:background .15s}
.btn:hover{background:var(--fer2)}
.btn.clair{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.7)}
.btn.clair:hover{background:rgba(255,255,255,.12)}
/* en-tête : photo de la vallée, dégradé ardoise et forêt tant que hero.jpg manque */
.hero{position:relative;color:#fff;isolation:isolate;display:flex;flex-direction:column;min-height:min(760px,92vh);
 background:url(hero.jpg) 60% 45%/cover no-repeat,linear-gradient(155deg,#131415 0,#2B2E31 45%,#5A2A1E 100%)}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(15,16,17,.9) 0,rgba(15,16,17,.66) 44%,rgba(15,16,17,.1) 80%),linear-gradient(180deg,rgba(15,16,17,.55) 0,transparent 22%)}
.nav{display:flex;align-items:center;gap:28px;padding:22px 0}
.wm{font:400 19px/1.05 var(--ft);text-decoration:none;letter-spacing:-.01em}
.wm span{display:block;font:500 13.5px/1.2 var(--f);letter-spacing:0;color:var(--clair);margin-top:5px}
.nav ul{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:26px}
.nav ul a{text-decoration:none;font-weight:500;font-size:15.5px}
.nav ul a:hover{color:var(--fer)}
.hero .in{margin:auto 0;padding:44px 0 72px;max-width:700px}
.hero .lieu{margin:0 0 16px;font-weight:500;font-size:17px;color:var(--clair)}
.hero h1{font-size:clamp(50px,8.6vw,124px);line-height:.94}
.hero .lead{font-size:20px;line-height:1.5;margin:24px 0 0;max-width:31em}
.etat{margin:24px 0 30px;padding:14px 18px;border-left:4px solid var(--fer);background:rgba(15,16,17,.7);font-size:16.5px;max-width:34em}
.etat b{font-weight:600;color:var(--fer)}
.hero .row{display:flex;gap:14px;flex-wrap:wrap}
/* sections */
.sec{padding:92px 0}
.sec h2{font-size:clamp(34px,4.6vw,60px)}
.sec .lead{max-width:40em;font-size:18.5px;color:var(--gris);margin:18px 0 44px}
#programme .lead{margin-bottom:22px}
/* les trois jours : une bande par jour, les départs de nuit sur fond sombre */
.jours{display:grid;gap:18px}
.jour{display:grid;grid-template-columns:190px minmax(0,1fr);background:#fff;border-top:6px solid var(--braise)}
.jour header{padding:22px 22px 20px}
.jour h3{font-size:32px}
.jour header p{margin:8px 0 0;font-size:15px;color:var(--gris)}
.jour ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.jour li{padding:20px 20px 22px;border-left:1px solid var(--ligne)}
.jour li:nth-child(n+5){border-top:1px solid var(--ligne)}
.jour time{display:block;font:400 23px/1 var(--ft);white-space:nowrap;margin-bottom:10px}
.jour li span{display:block;font-size:15px;line-height:1.45}
.jour li b{font-weight:600;display:block;font-size:16.5px;line-height:1.3;margin-bottom:3px}
.jour li.dep{background:var(--jour)}
.jour li.nuit{background:var(--nuit);color:#fff}
.jour li.nuit time,.jour li.aube time{color:var(--fer)}
.jour li.aube{background:var(--ardoise);color:#fff}
.legende{display:flex;gap:26px;flex-wrap:wrap;margin:0 0 26px;font-size:14.5px;color:var(--gris)}
.legende span{display:flex;align-items:center;gap:8px}
.legende i{width:16px;height:16px;display:block}
/* règle des distances */
.regle{position:relative;height:92px;margin:0 0 34px}
.regle::before{content:"";position:absolute;left:0;right:0;top:37px;height:4px;background:var(--ardoise)}
.regle a{position:absolute;top:0;transform:translateX(-50%);text-decoration:none;text-align:center;white-space:nowrap}
.regle a b{display:block;font:400 16px/1 var(--ft);height:30px}
.regle a i{display:block;width:18px;height:18px;border-radius:50%;background:var(--fer);box-shadow:0 0 0 3px var(--pierre),0 0 0 5px var(--ardoise);margin:0 auto}
.regle a span{display:block;margin-top:12px;font-size:14.5px;font-weight:500;color:var(--gris)}
.regle a:last-child{transform:translateX(-100%);text-align:right}
.regle a:last-child i{margin-right:0}
.regle a:hover b{color:var(--braise2)}
/* fiches des courses */
.courses{border-top:3px solid var(--ardoise)}
.course{border-bottom:1px solid var(--ligne)}
.course summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:132px minmax(0,1.5fr) 110px 120px minmax(0,1fr) 30px;gap:20px;align-items:center;padding:22px 0}
.course summary::-webkit-details-marker{display:none}
.course .code{font:400 15px/1 var(--ft);background:var(--ardoise);color:#fff;padding:9px 10px;text-align:center;justify-self:start;min-width:74px}
.course .nm{font:400 25px/1.08 var(--ft);letter-spacing:-.015em}
.course .ch{font:400 25px/1 var(--ft);white-space:nowrap}
.course .ch small{display:block;font:500 13.5px/1.2 var(--f);letter-spacing:0;color:var(--gris);margin-top:5px}
.course .quand{font-size:16px;line-height:1.35}
.course .quand b{font-weight:600}
.course .pl{width:30px;height:30px;border-radius:50%;border:2px solid var(--ardoise);display:grid;place-items:center;font:600 19px/1 var(--f);transition:transform .2s}
.course[open] .pl{transform:rotate(45deg);background:var(--ardoise);color:#fff}
.course .det{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:44px;padding:2px 0 34px 152px}
.kv{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 20px;font-size:16px;margin:0}
.kv dt{color:var(--gris)}
.kv dd{margin:0;font-weight:500}
.course .det p{margin:0 0 12px;font-size:16px}
.note{font-size:14.5px;color:var(--gris);margin:20px 0 0;max-width:62em}
/* bandes photo, dégradé de repli */
.band{position:relative;min-height:clamp(280px,38vw,500px);display:flex;align-items:flex-end;color:#fff;isolation:isolate}
.band::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(15,16,17,.86) 0,rgba(15,16,17,.45) 45%,rgba(15,16,17,.05) 80%)}
.band.roc{background:url(roc.jpg) 70% 60%/cover no-repeat,linear-gradient(200deg,#4A4E52 0,#2B2E31 55%,#131415 100%)}
.band.foret{background:url(foret.jpg) center 55%/cover no-repeat,linear-gradient(160deg,#5A2A1E 0,#2B2E31 60%,#131415 100%)}
.band .w{width:100%;padding-top:48px;padding-bottom:40px}
.band p{margin:0;font:400 clamp(26px,3.4vw,44px)/1.1 var(--ft);letter-spacing:-.015em;max-width:21em}
.band p.petit{font:400 17.5px/1.5 var(--f);letter-spacing:0;margin:14px 0 22px;max-width:36em}
/* enfants et randonnée */
.kids{width:100%;border-collapse:collapse;background:#fff;font-size:16px}
.kids th{text-align:left;font-weight:500;color:var(--gris);font-size:14.5px;padding:12px 18px;border-bottom:2px solid var(--ardoise)}
.kids td{padding:15px 18px;border-bottom:1px solid var(--ligne);vertical-align:top}
.kids tr:last-child td{border-bottom:0}
.kids td:first-child{font-weight:600}
/* pratique */
.prat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 44px}
.prat>div{border-top:3px solid var(--ardoise);padding:20px 0 34px}
.prat h3{font-size:21px;margin:0 0 12px}
.prat p{margin:0 0 9px;font-size:16px}
.prat a{font-weight:600}
/* histoire */
.hist{background:#fff}
.hist .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:60px;align-items:center}
.hist p{margin:0 0 14px}
.hist h2{margin-bottom:24px}
.photo{position:relative;aspect-ratio:4/3;display:flex;align-items:flex-end;color:#fff;isolation:isolate;
 background:url(semoy.jpg) center/cover no-repeat,linear-gradient(170deg,#4A4E52 0,#2B2E31 60%,#131415 100%)}
.photo::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(15,16,17,.8) 0,transparent 42%)}
.photo p{margin:0;padding:22px 24px;font-size:15.5px;font-weight:500}
/* l'effet AMT */
.effet{background:var(--ardoise);color:#fff}
.effet .lead{color:rgba(255,255,255,.78)}
.chif{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px;margin:0}
.chif div{border-top:3px solid var(--fer);padding-top:18px}
.chif dt{font:400 clamp(40px,5vw,64px)/1 var(--ft);letter-spacing:-.02em;color:var(--fer)}
.chif dd{margin:12px 0 0;font-size:16.5px;line-height:1.45;max-width:20em}
.effet .liens{margin:38px 0 0;font-size:15.5px}
.effet .liens a{font-weight:600;margin-right:22px;display:inline-block;margin-bottom:6px}
/* partenaires */
.parts h3{font:500 15px/1.2 var(--f);letter-spacing:0;color:var(--gris);margin:0 0 12px}
.parts ul{list-style:none;margin:0 0 34px;padding:0;display:flex;flex-wrap:wrap;gap:8px 10px}
.parts li{background:#fff;padding:9px 14px;font-weight:500;font-size:15px;box-shadow:inset 0 0 0 1px var(--ligne)}
.parts ul.inst li{background:var(--ardoise);color:#fff;box-shadow:none}
.parts li small{font-size:13.5px;font-weight:400;color:var(--gris);margin-left:6px}
/* pied */
footer{background:var(--nuit);color:#fff;padding:64px 0 116px;font-size:16px}
footer .w{display:grid;grid-template-columns:1.1fr 1fr 1.1fr;gap:44px}
footer h3{font-size:19px;color:var(--fer);margin:0 0 14px}
footer p{margin:0 0 9px}
footer .small{font-size:13.5px;opacity:.72}
@media(max-width:1020px){
 .nav ul{display:none}
 .jour{grid-template-columns:minmax(0,1fr)}
 .jour header{border-bottom:1px solid var(--ligne);padding:18px 22px 16px}
 .jour ol{grid-template-columns:minmax(0,1fr)}
 .jour li{display:grid;grid-template-columns:96px minmax(0,1fr);gap:14px;align-items:baseline;padding:14px 22px;border-left:0;border-top:1px solid var(--ligne)}
 .jour li:first-child{border-top:0}
 .jour time{margin:0;font-size:20px}
 .course summary{grid-template-columns:auto minmax(0,1fr) 30px;gap:12px 16px}
 .course .ch{grid-row:2}
 .course .ch.km{grid-column:1}
 .course .ch.dp{grid-column:2}
 .course .quand{grid-column:1/-1;grid-row:3}
 .course .pl{grid-column:3;grid-row:1}
 .course .det{grid-template-columns:minmax(0,1fr);gap:22px;padding-left:0}
 .hist .w{grid-template-columns:minmax(0,1fr);gap:32px}
 .prat{grid-template-columns:repeat(2,minmax(0,1fr))}
 .chif{gap:24px}
}
@media(max-width:760px){
 body{font-size:16px}
 .w{padding:0 18px}
 .hero{min-height:0;background:url(hero.jpg) 66% top/auto 430px no-repeat,var(--nuit)}
 .hero::before{background:linear-gradient(180deg,rgba(19,20,21,.5) 0,rgba(19,20,21,.12) 96px,rgba(19,20,21,.3) 240px,rgba(19,20,21,1) 428px)}
 .hero .in{padding:158px 0 48px}
 .hero .lead{font-size:18px}
 .sec{padding:60px 0}
 .sec .lead{margin-bottom:32px}
 .jour li{grid-template-columns:80px minmax(0,1fr);gap:10px;padding:13px 16px}
 .jour header{padding:16px 16px 14px}
 .jour h3{font-size:28px}
 .jour time{font-size:18px}
 .regle a b{font-size:13px}
 .regle a span{font-size:13px}
 .course .nm{font-size:21px}
 .course .ch{font-size:21px}
 .kids thead{display:none}
 .kids,.kids tbody,.kids tr,.kids td{display:block}
 .kids tr{padding:14px 16px;border-bottom:1px solid var(--ligne)}
 .kids tr:last-child{border-bottom:0}
 .kids td{padding:0;border:0}
 .kids td:first-child{font-size:17px;margin-bottom:3px}
 .prat{grid-template-columns:minmax(0,1fr)}
 .chif{grid-template-columns:minmax(0,1fr)}
 .band{min-height:440px}
 .band::before{background:linear-gradient(0deg,rgba(15,16,17,.92) 0,rgba(15,16,17,.72) 46%,rgba(15,16,17,.08) 86%)}
 .band .w{padding-bottom:30px}
 .band.foret{background-position:30% 55%,center}
 footer .w{grid-template-columns:minmax(0,1fr);gap:30px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

# --- les trois jours (déroulé de l'édition 2026) : (heure, texte, classe)
J = [
    ('Jeudi', '18 juin 2026', [
        ('18 h 00', '<b>Accueil du Supr\'AMT</b>Base de Newet, retrait des dossards jusqu\'à 20 h 00', ''),
        ('19 h 00', '<b>Départ du bus</b>Direction le fort de Charlemont, à Givet', ''),
        ('23 h 30', '<b>Départ du Supr\'AMT</b>100 miles, 7 000 m de dénivelé', 'nuit'),
    ]),
    ('Vendredi', '19 juin 2026', [
        ('16 h 00', '<b>Retrait des dossards</b>Base de Newet, jusqu\'à 22 h 00', ''),
        ('18 h 00', '<b>Départ du Saut Thibault</b>LST, 35 km', 'dep'),
        ('19 h 30', '<b>L\'Enfer des Kids</b>3 km chronométrés, 14 à 17 ans', 'dep'),
        ('22 h 00', '<b>Podium du LST</b>', ''),
    ]),
    ('Samedi', '20 juin 2026', [
        ('0 h 01', '<b>Départ de l\'Ardennes Méga Trail</b>AMT, 90 km, avec les coureurs du Supr\'AMT', 'nuit'),
        ('5 h 00', '<b>Départ du Roc La Tour</b>RLT, 55 km', 'aube'),
        ('10 h 00', '<b>Le P\'tit Newet</b>800 m, moins de 10 ans', 'dep'),
        ('10 h 15', '<b>La Ronde des Hatrelles</b>1,6 km, 10 à 14 ans', 'dep'),
        ('13 h 30', '<b>Podiums</b>RLT à 13 h 30, AMT à 14 h 00, Supr\'AMT à 14 h 30', ''),
        ('15 h 00', '<b>Retrait des dossards</b>Base de Newet, jusqu\'à 16 h 45', ''),
        ('17 h 00', '<b>Départ des Crêtes de Semoy</b>CDS, 15 km', 'dep'),
        ('20 h 00', '<b>Podium du CDS</b>', ''),
    ]),
]
jours = ''
for nom, date, items in J:
    lis = ''.join('<li class="%s"><time>%s</time><span>%s</span></li>' % (c, h, t) for h, t, c in items)
    jours += '<section class="jour"><header><h3>%s</h3><p>%s</p></header><ol>%s</ol></section>\n' % (nom, date, lis)

# --- règle des distances, de 15 km à 100 miles (160 km)
regle = ''.join('<a href="#%s" style="left:%s%%"><b>%s</b><i></i><span>%s</span></a>' % (c['id'], round(c['kmv'] / 160 * 100, 1), c['code'], c['km']) for c in C)

courses = ''
for c in C:
    utmb = ('<dt>Classement</dt><dd>%s</dd>' % c['utmb']) if c['utmb'] else ''
    courses += f'''<details class="course" id="{c['id']}">
 <summary>
  <span class="code">{c['code']}</span>
  <span class="nm">{c['nm']}</span>
  <span class="ch km">{c['km']}<small>distance</small></span>
  <span class="ch dp">{c['dp']}<small>dénivelé positif</small></span>
  <span class="quand"><b>{c['jour']}, {c['h']}</b><br>en 2026</span>
  <span class="pl" aria-hidden="true">+</span>
 </summary>
 <div class="det">
  <dl class="kv"><dt>Départ 2026</dt><dd>{c['jour']} à {c['h']}</dd><dt>Ravitaillements</dt><dd>{c['rav']}</dd><dt>Barrières horaires</dt><dd>{c['bh']}</dd>{utmb}<dt>Tarif 2026</dt><dd>{c['prix']}, selon la date d'inscription</dd><dt>Course parrainée par</dt><dd>{c['par']}</dd></dl>
  <div><p>{c['plus']}</p><p><b>Matériel obligatoire.</b> {c['mat']}</p></div>
 </div>
</details>
'''

INST = ['Région Grand Est', 'Département des Ardennes', 'Parc naturel régional des Ardennes', 'Ardenne Métropole',
        'Communauté de communes Vallées et Plateau d\'Ardenne', 'Commune des Hautes-Rivières', 'Ville de Charleville-Mézières']
COMMUNES = ['Bogny-sur-Meuse', 'Monthermé', 'Deville', 'Laifour', 'Tournavaux', 'Thilay', 'Haulmé', 'Les Mazures', 'Revin', 'Givet', 'Fumay', 'Haybes',
            'Fépin', 'Foisches', 'Hierges', 'Montigny', 'Vireux-Molhain']
PARR = [('Cuvée d\'Arthur', 'CDS'), ('Crédit Mutuel', 'LST'), ('Ambition Pro', 'RLT'), ('Groupe Coquet', 'AMT'), ('Europe', 'Supr\'AMT'), ('Concept Structure', 'AMT Kids')]
AUTRES = ['Décathlon', 'Carrefour La Croisette', 'France 3 Grand Est', 'Harmonie Mutuelle', 'Orange', 'Crédit Agricole Nord Est', 'Pharmasanté', 'Nutri-Bay',
          'Bodycross', 'Ulysse Transport', 'Habitat 08', 'Loxam', 'Perrier', 'Cristaline', 'ADRASEC 08', 'Isics']
li = lambda xs: ''.join('<li>%s</li>' % x for x in xs)
parts = ('<h3>Institutions</h3><ul class="inst">%s</ul>' % li(INST)
         + '<h3>Une course, un parrain</h3><ul>%s</ul>' % ''.join('<li>%s<small>%s</small></li>' % p for p in PARR)
         + '<h3>Communes partenaires</h3><ul>%s</ul>' % li(COMMUNES)
         + '<h3>Entreprises et associations (extrait)</h3><ul>%s</ul>' % li(AUTRES))

credits = (' ' + CREDITS) if CREDITS else ''

PAGE = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Ardennes Méga Trail : maquette de site par EventLyx</title>
<link rel="preload" as="image" href="hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Fira+Sans:wght@400;500;600&display=swap">
<style>{CSS}{chat_css}</style></head><body>
'''

BODY = f'''
<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour l'Ardennes Méga Trail. Ce n'est pas le site officiel.</span><a href="{SITE}">Site officiel</a></div>

<header class="hero" id="haut" aria-label="La vallée de la Semoy et ses villages, vus des hauteurs"><div class="w" style="width:100%;display:flex;flex-direction:column;flex:1">
 <nav class="nav" aria-label="Navigation principale">
  <a class="wm" href="#haut">Ardennes Méga Trail<span>Athletic Bélair Club, depuis 2009</span></a>
  <ul><li><a href="#programme">Les trois jours</a></li><li><a href="#courses">Les courses</a></li><li><a href="#jeunes">Enfants</a></li><li><a href="#pratique">Pratique</a></li><li><a href="#partenaires">Partenaires</a></li><li><a href="#contact">Contact</a></li></ul>
 </nav>
 <div class="in">
  <p class="lieu">Les Hautes-Rivières, vallée de la Semoy</p>
  <h1>Ardennes Méga Trail</h1>
  <p class="lead">Cinq courses, de 15 km à 100 miles, du jeudi soir au samedi soir, sur les sentiers des vallées de la Meuse et de la Semoy.</p>
  <p class="etat"><b>Édition 2027 : dates à confirmer.</b> La 16<sup>e</sup> édition s'est courue du 18 au 20 juin 2026. Le programme de cette page est le sien.</p>
  <div class="row"><a class="btn" href="#courses">Voir les 5 courses</a><a class="btn clair" href="{LETTRE}">Recevoir la lettre d'information</a></div>
 </div>
</div></header>

<section class="sec" id="programme"><div class="w">
 <h2>Trois jours, cinq départs</h2>
 <p class="lead">Le déroulé de l'édition 2026, à la base de Newet. Deux courses partent en pleine nuit, une troisième au petit jour.</p>
 <p class="legende"><span><i style="background:var(--nuit)"></i>Départ de nuit</span><span><i style="background:var(--ardoise)"></i>Départ à l'aube</span><span><i style="background:var(--jour);box-shadow:inset 0 0 0 1px var(--ligne)"></i>Départ de jour</span></p>
 <div class="jours">
{jours} </div>
</div></section>

<section class="sec" id="courses" style="padding-top:0"><div class="w">
 <h2>Les 5 courses</h2>
 <p class="lead">De la plus accessible à la plus exigeante. Ouvrez une course pour voir ses ravitaillements, ses barrières horaires et son matériel obligatoire.</p>
 <div class="regle" aria-label="Les cinq distances, de 15 à 160 km">{regle}</div>
 <div class="courses">
{courses} </div>
 <p class="note">Distances, dénivelés, horaires et tarifs de l'édition 2026, relevés sur le site officiel et dans le <a href="{REG}">règlement 2026</a>. Ceux de 2027 sont à confirmer.</p>
</div></section>

<div class="band roc" role="img" aria-label="Les rochers du Roc la Tour au-dessus de la forêt d'Ardenne, en automne"><div class="w"><p>Le Roc la Tour, les Dames de Meuse, la côte de Madagascar : les parcours passent par les hauts lieux du massif.</p></div></div>

<section class="sec" id="jeunes"><div class="w">
 <div>
  <h2>AMT Kids et randonnée</h2>
  <p class="lead">Trois courses pour les enfants et les adolescents, et 10 km à marcher pour ceux qui les accompagnent. Déguisements bienvenus, ravitaillement et médaille pour chaque enfant, passage dans l'eau si la météo le permet.</p>
 </div>
 <div>
  <table class="kids">
   <thead><tr><th>Épreuve</th><th>Pour qui</th><th>En 2026</th><th>Tarif 2026</th></tr></thead>
   <tbody>
    <tr><td>Le P'tit Newet, 800 m</td><td>Moins de 10 ans, un adulte peut accompagner</td><td>Samedi, 10 h 00</td><td>5 €, 7 € sur place</td></tr>
    <tr><td>La Ronde des Hatrelles, 1,6 km</td><td>10 à 14 ans</td><td>Samedi, 10 h 15</td><td>5 €, 7 € sur place</td></tr>
    <tr><td>L'Enfer des Kids, 3 km</td><td>14 à 17 ans, course chronométrée</td><td>Vendredi, 19 h 30</td><td>8 €</td></tr>
    <tr><td>Randonnée, 10 km</td><td>Tous, 300 m de dénivelé</td><td>Départ libre de 9 h 00 à 10 h 00</td><td>5 €</td></tr>
   </tbody>
  </table>
  <p class="note">Décharge parentale à remplir en ligne. Pour L'Enfer des Kids, le questionnaire de santé de la FFA est obligatoire.</p>
 </div>
</div></section>

<section class="sec" id="pratique" style="padding-top:0"><div class="w">
 <h2>Pratique</h2>
 <p class="lead">Ce que prévoyait le règlement 2026. Celui de 2027 fera foi dès sa publication.</p>
 <div class="prat">
  <div><h3>Retrait des dossards</h3><p>Chez Decathlon, à Charleville-Mézières (55 route de Prix), du samedi 13 au jeudi 18 juin 2026.</p><p>À la base de Newet : jeudi de 18 h 00 à 20 h 00 (Supr'AMT), vendredi de 16 h 00 à 22 h 00, samedi de 15 h 00 à 16 h 45.</p><p>Pièce d'identité et téléphone portable demandés.</p></div>
  <div><h3>Licence ou PPS</h3><p>Licence FFA compétition, ou d'une fédération agréée.</p><p>Majeurs non licenciés : Parcours Prévention Santé sur <a href="https://pps.athle.fr/">pps.athle.fr</a>.</p><p>Mineurs non licenciés : questionnaire de santé FFA.</p></div>
  <div><h3>Matériel obligatoire</h3><p>Partout : gobelet, téléphone allumé, couverture de survie, sifflet.</p><p>LST, AMT et Supr'AMT : lampe frontale, et une frontale ou une batterie de secours.</p><p>Aucun gobelet n'est fourni aux ravitaillements.</p></div>
  <div><h3>Annulation et revente</h3><p>Avec l'assurance prise à l'inscription : remboursement complet, hors frais de plateforme.</p><p>Sans assurance : revente sur la plateforme ou transfert au retrait des dossards (5 €), ou 50 % remboursés sur justificatif médical ou professionnel.</p></div>
  <div><h3>Venir et dormir</h3><p>Stationnement dans les zones balisées uniquement. Le covoiturage est fortement recommandé.</p><p><a href="{LOGER}">La liste des hébergements (PDF)</a></p></div>
  <div><h3>Résultats et règlement</h3><p><a href="{RESULTATS}">Les classements des éditions passées</a></p><p><a href="{REG}">Le règlement 2026 (PDF)</a></p></div>
 </div>
</div></section>

<section class="sec hist"><div class="w">
 <div>
  <h2>Depuis 2009</h2>
  <p>En 2009, des coureurs de l'Athletic Bélair Club, à Charleville-Mézières, se lancent dans l'organisation d'un trail de plus de 80 km et 4 000 m de dénivelé dans le massif des Ardennes françaises. La 16<sup>e</sup> édition s'est courue en 2026. La course compte aujourd'hui cinq distances et a réuni plus de 3 000 participants en 2025.</p>
  <p>Les parcours suivent les chemins forestiers et les sentiers étroits des vallées de la Meuse et de la Semoy. Ils font aussi découvrir le patrimoine industriel et les légendes du pays : un atelier de forge, le Roc la Tour, les Quatre Fils Aymon.</p>
  <p>Chaque année, la course soutient une structure d'aide à la personne : 1 300 € remis à l'Armée du Salut en 2025, puis Coureurs du Cœur et l'AFMF en 2026.</p>
 </div>
 <div class="photo" role="img" aria-label="Prairies et versants boisés de la vallée de la Semoy, en automne"><p>La vallée de la Semoy, dans le Parc naturel régional des Ardennes.</p></div>
</div></section>

<section class="sec effet" id="effet"><div class="w">
 <h2>L'effet AMT</h2>
 <p class="lead">Ce que la course apporte au territoire, d'après l'étude d'impact publiée par l'organisation.</p>
 <dl class="chif">
  <div><dt>1,74 M€</dt><dd>d'impact économique sur les Ardennes</dd></div>
  <div><dt>2 700</dt><dd>nuitées environ, générées par les coureurs venus d'ailleurs</dd></div>
  <div><dt>88 %</dt><dd>des visiteurs extérieurs disent vouloir revenir</dd></div>
 </dl>
 <p class="liens"><a href="{IMPACT}">L'AMT en chiffres (PDF)</a><a href="{ETUDE}">L'étude d'impact économique (PDF)</a></p>
</div></section>

<div class="band foret" role="img" aria-label="Le ruisseau Saint-Jean en sous-bois, dans le vallon de Linchamps, aux Hautes-Rivières"><div class="w"><p>370 bénévoles en 2025.</p><p class="petit">Signaleurs, chauffeurs, équipes de la base et des ravitaillements : la course tient grâce à eux, avec les associations locales et les équipes d'insertion.</p><a class="btn" href="{BENEV}">Devenir bénévole</a></div></div>

<section class="sec parts" id="partenaires"><div class="w">
 <h2>Partenaires</h2>
 <p class="lead">Une partie de ceux qui ont soutenu l'édition 2026.</p>
 {parts}
</div></section>

<footer id="contact"><div class="w">
 <div><h3>Nous écrire</h3><p><a href="mailto:{MAIL}">{MAIL}</a></p><p>Athletic Bélair Club, Ardennes Méga Trail Organisation<br>BP 10006, 08005 Charleville-Mézières Cedex</p></div>
 <div><h3>Suivre la course</h3><p><a href="{FB}">Facebook</a>, <a href="{IG}">Instagram</a></p><p><a href="{LETTRE}">S'abonner à la lettre d'information</a></p><p><a href="{RESULTATS}">Résultats</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le 5 décembre 2026 sur ardennes-megatrail.com et dans le règlement 2026 : elles décrivent l'édition 2026, les dates et le programme 2027 restant à confirmer.{credits}</p></div>
</div></footer>
'''


def nb(t):
    """Espaces insécables : heures, unités, milliers et ponctuation double."""
    t = re.sub(r'(\d) (?=(?:h|km|m|ans|miles|M€)\b|€|%)', '\\1\u00a0', t)
    t = re.sub(r'\bh (\d\d)\b', 'h\u00a0\\1', t)
    t = re.sub(r'(\d) (\d{3})\b', '\\1\u00a0\\2', t)
    return re.sub(r' ([:;?!])', '\u00a0\\1', t)


PAGE = PAGE + nb(BODY) + chat_html + chat_js + '\n</body></html>\n'

os.makedirs(DIR, exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(PAGE)
print(OUT, len(PAGE))
