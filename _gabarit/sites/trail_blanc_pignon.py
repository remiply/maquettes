"""Maquette Trail du Blanc Pignon (La Calotterie, Pas-de-Calais) : 18e édition, dimanche 21 février 2027.
Vrai site à six pages : accueil (index.html), les trois trails (trails.html), les marches (marches.html),
infos pratiques et inscriptions (infos.html), le club (club.html), contact (contact.html).
En-tête, pied de page, bandeau maquette et assistant identiques sur chaque page.
Mise en page propre : verts de l'affiche 2027 sur fond craie, motif du pignon (le triangle du logo et des titres),
titres en Archivo étroit. L'accueil s'ouvre sur le tableau des départs du dimanche matin ; chaque trail a sa fiche avec son plan.
Sources, relevées le 21 décembre 2026 : page d'inscription officielle Adeorun (épreuves, horaires, tarifs, documents),
règlement 2027 (PDF publié sur cette page), fiche GoTrail, fiche FFA pour le contact.
Photos : village, étang et église de La Calotterie sur Wikimedia Commons ; peloton : photo publiée par l'organisation ;
plans des parcours : documents de l'organisation (crédits dans le pied de page).
Usage : python3 _gabarit/sites/trail_blanc_pignon.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'trail-blanc-pignon')
ADEO = 'https://trail-du-blanc-pignon2027.adeorun.com'
SIGN = ADEO + '/inscription'
REGL = ADEO + '/media/event/cmh3gsk9a0h7zp9evvcg6zwoa/reglement.pdf'
DOCS = ADEO + '/media/event/documents/'
CHRONO = 'https://chronopale.fr/'
PPS = 'https://pps.athle.fr/'
MAIL = 'tdelplanque@wanadoo.fr'
RELEVE = '21 décembre 2026'

NAV = [('index.html', 'Accueil'), ('trails.html', 'Les trails'), ('marches.html', 'Les marches'),
       ('infos.html', 'Infos pratiques'), ('club.html', 'Le club'), ('contact.html', 'Contact')]

# Les trois trails, dans l'ordre des départs. p1 = tarif jusqu'au 14 février, p2 = du 15 au 20 février.
T = [
    dict(id='grand-pignon', nm='Le Grand Pignon', km='30', dp='600', h='8 h 45', age='20 ans', cat='Seniors et masters',
         p1='15 €', p2='20 €', img='parcours-30km.jpg', pdf=DOCS + 'cml4ss8uj09ucyfp9bpczhe7r-Parcours%2030km.pdf',
         txt="Le grand tour, et le premier départ de la matinée. Trente kilomètres et 600 m de dénivelé positif, à boucler en quatre heures.",
         plus=["Temps maximum : 4 h 00. Passé ce délai, le dossard et la puce sont retirés.",
               "Réserve d'eau de 0,5 litre minimum (poche à eau ou gourde) et réserve alimentaire obligatoires.",
               "Deux postes de ravitaillement solide et liquide, un point sucre et eau vers le km 26, et un ravitaillement à l'arrivée."]),
    dict(id='blanc-pignon', nm='Le Blanc Pignon', km='15', dp='280', h='9 h 30', age='16 ans', cat='Cadets à masters',
         p1='13 €', p2='18 €', img='parcours-15km.jpg', pdf=DOCS + 'cml4sso9t09uiyfp9f2qyf9aw-Parcours%2015km.pdf',
         txt="La distance qui porte le nom de la course. Quinze kilomètres et 280 m de dénivelé positif, ouverts dès la catégorie cadets.",
         plus=["Deux postes de ravitaillement et de contrôle sur le parcours, un ravitaillement à l'arrivée.",
               "Fin de course fixée à 12 h 45 pour toutes les épreuves."]),
    dict(id='petit-pignon', nm='Le Petit Pignon', km='10', dp='200', h='9 h 30', age='16 ans', cat='Cadets à masters',
         p1='10 €', p2='15 €', img='parcours-10km.jpg', pdf=DOCS + 'cml4sti5t09unyfp922g7h8el-Parcours%2010Km.pdf',
         txt="Dix kilomètres et 200 m de dénivelé positif : le format pour découvrir les chemins du Blanc Pignon, départ commun avec le 15 km.",
         plus=["Ravitaillement fourni par l'organisation sur le parcours et à l'arrivée ; le ravitaillement personnel est autorisé.",
               "Fin de course fixée à 12 h 45 pour toutes les épreuves."]),
]
PDF_MARCHE = DOCS + 'cml4stx4o09uoyfp94kw2g6w2-Parcours%20marche.pdf'

chat_css, chat_html, chat_js = block(dict(
    acc='#17794C', acc1='#22A267', acc2='#0F4A30', ink='#17231C', bg='#F5F2E9', rgb='23,121,76',
    ini='TBP', font="'Archivo',system-ui,sans-serif", bottom=24,
    tz='Une question sur le trail ?', small='Dimanche 21 février 2027', title='Trail du Blanc Pignon',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail du Blanc Pignon</strong>.</p><p>Date, parcours, tarifs, inscription, retrait des dossards… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'organisation. En attendant, vous pouvez écrire à " + MAIL + ".",
    Q=[["📅 Date", "C'est quand ?"], ["🏃 Les courses", "Quelles sont les courses ?"], ["💶 Tarifs", "Quels sont les tarifs ?"],
       ["📝 Inscription", "Comment s'inscrire ?"], ["🎽 Dossards", "Où retirer mon dossard ?"], ["🥾 Marche nordique", "Et la marche nordique ?"],
       ["🩺 PPS", "Faut-il un certificat médical ?"]],
    R=[
        [['tarif', 'prix', 'cout', '€', 'euro', 'payer', 'combien'], "Jusqu'au 14 février 2027 : 30 km à 15 €, 15 km à 13 €, 10 km à 10 €. Du 15 au 20 février : 20 €, 18 € et 15 €. La marche et la marche nordique sont à 2 €."],
        [['rembours', 'annul', 'report', 'forfait', 'blesse'], "Il n'y a pas de remboursement en cas de forfait. L'organisation propose le report de l'inscription à l'année suivante, sur certificat médical, pour une demande faite au moins 6 jours avant l'épreuve."],
        [['sur place', 'jour j', 'le jour'], "Pas d'inscription sur place pour les trails. C'est possible uniquement pour la marche et la marche nordique."],
        [['inscri', 'adeorun', 'engag', 'place', 'limite', 'complet'], "Les inscriptions se font uniquement en ligne, sur Adeorun, jusqu'au 20 février 2027 à 23 h 59. Les trois trails sont limités à 500 inscrits au total. Pas d'inscription sur place, sauf pour les marches."],
        [['retrait', 'dossard'], "Le retrait des dossards se fait uniquement le dimanche matin, à partir de 7 h 45 et au plus tard 30 minutes avant votre départ, à la salle des Associations, place de l'Église, à côté de l'école. Une pièce d'identité est demandée."],
        [['pps', 'certificat', 'licence', 'medical'], "Pour les trails : une licence FFA en cours de validité (Athlé Compétition, Athlé Entreprise, Athlé Running ou Pass' Running) ou un PPS, le Parcours Prévention Santé, fait sur pps.athle.fr dans les trois mois avant la course. Pour la marche, ni PPS ni licence."],
        [['materiel', 'equipement', 'sifflet', 'couverture', 'veste', 'gourde', 'eau'], "Sur le 30 km, une réserve d'eau de 0,5 litre minimum et une réserve alimentaire sont obligatoires. Le règlement cite aussi la couverture de survie, le sifflet, la veste imperméable, le téléphone et des vêtements chauds."],
        [['ravit', 'manger', 'boire'], "Deux postes de ravitaillement solide et liquide sur le parcours, un ravitaillement à l'arrivée, et un point sucre et eau vers le km 26 du 30 km. Le ravitaillement personnel est autorisé."],
        [['quel age', 'age min', 'mineur', 'enfant', 'categorie', 'cadet', 'junior'], "30 km : 20 ans minimum, seniors et masters. 15 km et 10 km : 16 ans minimum, cadets à masters. Marche nordique : 16 ans. Marche famille : 7 ans le jour de l'événement."],
        [['nordique', 'baton'], "La Nordique Blanc Pignon : 10 km de marche nordique, départ à 9 h 45, à partir de 16 ans, 2 €. L'inscription sur place est possible."],
        [['marche', 'famille', 'rando', 'poussette'], "Le Blanc Pignon en Marche : une marche famille de 10 km, départ à 9 h 45, à partir de 7 ans, 2 €. Ni PPS ni licence, pas de classement. L'inscription sur place est possible."],
        [['chrono', 'resultat', 'classement', 'puce'], "Le chronométrage est assuré par ChronOpale, avec une puce collée au dossard. Les classements sont publiés sur chronopale.fr."],
        [['recompense', 'podium', 'remise', 'lot', 'cadeau'], "Un lot technique est remis à chaque inscrit présent au retrait de son dossard. La remise des prix a lieu à la salle du Domaine du Blanc Pignon à partir de 12 h 30."],
        [['barriere', 'temps max', 'limite horaire', 'delai'], "Le temps maximum du 30 km est de 4 h 00. La fin de course est fixée à 12 h 45."],
        [['heure', 'horaire', 'depart', 'programme'], "Dimanche 21 février 2027 : retrait des dossards dès 7 h 45, départ du 30 km à 8 h 45, du 15 km et du 10 km à 9 h 30, des marches à 9 h 45. Remise des prix à partir de 12 h 30."],
        [['quand', 'date', '2027', 'quel jour', 'prochaine', 'edition'], "La 18e édition du Trail du Blanc Pignon a lieu le dimanche 21 février 2027 à La Calotterie, dans le Pas-de-Calais."],
        [['30', 'grand', 'long'], "Le Grand Pignon : 30 km, 600 m de dénivelé positif, départ à 8 h 45. 20 ans minimum. 15 € jusqu'au 14 février, puis 20 €. Temps maximum : 4 h 00."],
        [['15'], "Le Blanc Pignon : 15 km, 280 m de dénivelé positif, départ à 9 h 30. 16 ans minimum. 13 € jusqu'au 14 février, puis 18 €."],
        [['10', 'petit', 'court'], "Le Petit Pignon : 10 km, 200 m de dénivelé positif, départ à 9 h 30. 16 ans minimum. 10 € jusqu'au 14 février, puis 15 €."],
        [['parcours', 'trace', 'plan', 'denivele', 'balis', 'chemin'], "Les plans des quatre parcours sont sur les pages « Les trails » et « Les marches ». Le trail traverse des bois et des propriétés privées, ouvertes le jour de la course seulement : aucun kilométrage n'est affiché, il faut suivre le balisage."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'], "Trois trails : le Grand Pignon (30 km, 600 m D+), le Blanc Pignon (15 km, 280 m D+) et le Petit Pignon (10 km, 200 m D+). Et deux marches de 10 km : la marche famille et la marche nordique."],
        [['chien', 'animal', 'animaux'], "Les animaux ne sont pas admis sur les parcours."],
        [["c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'adresse', 'calotterie', 'salle', 'venir', 'acces'], "Le trail se court à La Calotterie (62170), dans le Pas-de-Calais. Les dossards se retirent à la salle des Associations, place de l'Église, à côté de l'école."],
        [['secours', 'medecin', 'assurance', 'securite'], "L'assistance médicale est confiée à Opale Secourisme, avec un PC course près de l'arrivée. L'organisation est assurée en responsabilité civile ; les non-licenciés doivent avoir leur propre assurance individuelle accident."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler', 'organisat', 'club'], "Le trail est organisé par l'Omnisport de La Calotterie. Vous pouvez écrire à " + MAIL + " (Thierry Delplanque)."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail du Blanc Pignon."],
    ]))

CSS = r'''
:root{--sapin:#10382A;--sapin2:#0B2A1F;--vert:#17794C;--vif:#22A267;--craie:#F5F2E9;--blanc:#FFFDF8;--mousse:#E2EAD9;--encre:#17231C;--gris:#56635B;--trait:#D9D5C6;--ocre:#B5621E;--f:'Archivo',system-ui,sans-serif}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--craie);color:var(--encre);font:17px/1.6 var(--f)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--f);font-stretch:75%;font-weight:800;line-height:1;margin:0;letter-spacing:-.005em}
p{margin:0 0 14px}
.w{max-width:1160px;margin:0 auto;padding:0 28px}
.maq{background:var(--encre);color:#E9E6DA;font-size:13.5px;padding:8px 28px;display:flex;gap:8px 20px;justify-content:center;flex-wrap:wrap;text-align:center}
.maq a{color:#fff;font-weight:600}
/* en-tête */
.top{background:var(--blanc);border-bottom:1px solid var(--trait);position:sticky;top:0;z-index:20}
.top .w{display:flex;align-items:center;gap:22px;min-height:68px}
.logo{display:flex;align-items:center;gap:11px;text-decoration:none;flex:none}
.logo svg{width:38px;height:38px;flex:none}
.logo b{display:block;font-stretch:75%;font-weight:800;font-size:21px;line-height:1;text-transform:uppercase;letter-spacing:.01em}
.logo small{display:block;font-size:12px;color:var(--gris);letter-spacing:.04em;margin-top:3px}
.nav{list-style:none;display:flex;gap:2px;margin:0 0 0 auto;padding:0}
.nav a{display:block;padding:9px 12px;text-decoration:none;font-weight:600;font-size:15.5px;border-radius:6px;white-space:nowrap}
.nav a:hover{background:var(--mousse)}
.nav a[aria-current]{color:var(--vert);box-shadow:inset 0 -3px 0 var(--vif);border-radius:0}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--vert);color:#fff;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:6px;font-size:16.5px;line-height:1.2;border:2px solid var(--vert)}
.btn:hover{background:var(--sapin);border-color:var(--sapin)}
.btn.c{background:transparent;color:#fff;border-color:rgba(255,255,255,.7)}
.btn.c:hover{background:rgba(255,255,255,.14)}
.btn.l{background:transparent;color:var(--vert)}
.btn.l:hover{background:var(--mousse);color:var(--sapin);border-color:var(--vert)}
.top .btn{padding:9px 16px;font-size:15px;flex:none}
/* accueil : ouverture */
.hero{position:relative;background:var(--sapin2);color:#fff;overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 45%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,32,23,.9) 0,rgba(8,32,23,.72) 42%,rgba(8,32,23,.18) 100%)}
.hero .w{position:relative;z-index:1;padding-top:76px;padding-bottom:118px}
.sur{font-weight:700;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:#BFE6CF;margin-bottom:16px}
.hero h1{font-size:clamp(50px,8.4vw,112px);text-transform:uppercase;line-height:.9;max-width:9em}
.hero h1 span{display:block;color:#fff}
.hero .lead{font-size:20px;max-width:30em;margin:22px 0 28px;color:#EEF3EC}
.acts{display:flex;flex-wrap:wrap;gap:12px}
.cd{display:flex;gap:26px;margin-top:38px;align-items:flex-end}
.cd div{font-stretch:75%;font-weight:800;font-size:44px;line-height:1}
.cd div small{display:block;font-stretch:100%;font-weight:500;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#BFE6CF;margin-top:6px}
.cd p{margin:0;font-size:14.5px;color:#D7E4DA;max-width:11em;line-height:1.35}
.hero .pignon{position:absolute;left:0;right:0;bottom:-1px;z-index:1;width:100%;height:54px;display:block}
.cred{position:absolute;right:100px;bottom:62px;z-index:1;font-size:11.5px;color:rgba(255,255,255,.75)}
/* tableau des départs */
.dep{margin-top:-6px;padding:34px 0 70px}
.tete{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-bottom:22px}
.tete h2,.sec h2{font-size:clamp(34px,4.6vw,54px);text-transform:uppercase}
.tete p{margin:0;color:var(--gris);max-width:28em}
.tab{background:var(--blanc);border:1px solid var(--trait);border-radius:10px;overflow:hidden}
.lg{display:grid;grid-template-columns:118px 1.5fr 1fr 1fr auto;gap:18px;align-items:center;padding:20px 26px;border-top:1px solid var(--trait);text-decoration:none}
.lg:first-child{border-top:0}
.lg:hover{background:#FBF9F1}
.lg .h{font-stretch:75%;font-weight:800;font-size:34px;line-height:1;color:var(--vert)}
.lg .n b{display:block;font-stretch:75%;font-weight:800;font-size:25px;line-height:1.05;text-transform:uppercase}
.lg .n span,.lg .d span{display:block;font-size:14.5px;color:var(--gris)}
.lg .d b{display:block;font-weight:700;font-size:19px;line-height:1.2}
.lg .go{font-weight:700;color:var(--vert);white-space:nowrap}
.note{font-size:14.5px;color:var(--gris);margin:14px 2px 0}
/* sections */
.sec{padding:74px 0}
.sec.b{background:var(--blanc);border-top:1px solid var(--trait);border-bottom:1px solid var(--trait)}
.sec.s{background:var(--sapin);color:#F1F5EE}
.sec.s .eti{color:#9FD8B8}
.sec.s a{color:#fff}
.eti{font-weight:700;font-size:13.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--vert);margin-bottom:12px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.duo h2{margin-bottom:18px}
.ph{border-radius:8px;overflow:hidden;background:var(--mousse)}
.ph img{width:100%}
figure{margin:0}
figcaption{font-size:13px;color:var(--gris);margin-top:8px}
.sec.s figcaption{color:#B9CFC1}
/* matinée */
.mat{display:grid;grid-template-columns:repeat(6,1fr);gap:0;margin-top:34px;border-top:3px solid rgba(255,255,255,.22)}
.mat div{padding:20px 18px 0 0;position:relative}
.mat div::before{content:"";position:absolute;top:-10px;left:0;border-left:9px solid transparent;border-right:9px solid transparent;border-bottom:9px solid #9FD8B8}
.mat b{display:block;font-stretch:75%;font-weight:800;font-size:32px;line-height:1}
.mat span{display:block;font-size:15px;margin-top:8px;color:#D9E7DD;line-height:1.4}
/* tarifs */
.prix{display:grid;grid-template-columns:repeat(2,1fr);gap:22px;margin-top:30px}
.prix>div{background:var(--blanc);border:1px solid var(--trait);border-radius:10px;padding:26px 28px}
.prix>div.now{border:2px solid var(--vert)}
.prix h3{font-size:25px;text-transform:uppercase;margin-bottom:4px}
.prix .q{font-size:14.5px;color:var(--gris);margin-bottom:16px}
.prix ul{list-style:none;margin:0;padding:0}
.prix li{display:flex;justify-content:space-between;gap:16px;padding:10px 0;border-top:1px solid var(--trait);font-size:16.5px}
.prix li b{font-stretch:75%;font-weight:800;font-size:23px;line-height:1.1}
/* bandeau d'appel */
.cta{background:var(--vert);color:#fff;padding:54px 0}
.cta .w{display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.cta h2{font-size:clamp(30px,4vw,46px);text-transform:uppercase}
.cta p{margin:8px 0 0;color:#E3F3EA}
.cta .btn{background:#fff;color:var(--sapin);border-color:#fff}
.cta .btn:hover{background:var(--craie)}
/* en-tête de page intérieure */
.ent{background:var(--sapin);color:#fff;padding:54px 0 78px;position:relative;overflow:hidden}
.ent h1{font-size:clamp(44px,6.6vw,84px);text-transform:uppercase}
.ent p{font-size:19px;max-width:36em;margin:16px 0 0;color:#DCE9E0}
.ent .pignon{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:40px}
.ent .sur{margin-bottom:12px}
/* fiches trail */
.som{display:flex;gap:10px;flex-wrap:wrap;margin:-22px 0 0;position:relative;z-index:2}
.som a{background:var(--blanc);border:1px solid var(--trait);border-radius:6px;padding:10px 16px;text-decoration:none;font-weight:600;font-size:15.5px}
.som a:hover{border-color:var(--vert);color:var(--vert)}
.fiche{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:52px;padding:66px 0;border-top:1px solid var(--trait);align-items:start;scroll-margin-top:80px}
.fiche:first-of-type{border-top:0}
.gros{display:flex;align-items:baseline;gap:12px;font-stretch:75%;font-weight:800;line-height:.85;color:var(--vert)}
.gros b{font-size:clamp(88px,12vw,150px);font-weight:800;letter-spacing:-.02em}
.gros span{font-size:34px;text-transform:uppercase}
.fiche h2{font-size:clamp(32px,4vw,46px);text-transform:uppercase;margin:10px 0 14px}
.faits{display:grid;grid-template-columns:repeat(2,1fr);gap:0 26px;margin:22px 0 20px;padding:0;list-style:none}
.faits li{padding:12px 0;border-top:1px solid var(--trait)}
.faits small{display:block;font-size:12.5px;letter-spacing:.09em;text-transform:uppercase;color:var(--gris)}
.faits b{font-weight:700;font-size:18.5px}
.pts{margin:0 0 24px;padding:0 0 0 20px}
.pts li{margin-bottom:7px}
.plan{background:var(--blanc);border:1px solid var(--trait);border-radius:10px;padding:10px}
.plan img{border-radius:5px;width:100%}
.plan figcaption{padding:4px 6px 2px}
/* infos */
.cols{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.bloc{background:var(--blanc);border:1px solid var(--trait);border-radius:10px;padding:28px 30px;scroll-margin-top:84px}
.bloc h2{font-size:29px;text-transform:uppercase;margin-bottom:14px}
.bloc h2::before{content:"";display:inline-block;border-left:9px solid transparent;border-right:9px solid transparent;border-bottom:13px solid var(--vif);margin-right:11px}
.bloc ul{margin:0 0 12px;padding-left:20px}
.bloc li{margin-bottom:7px}
.bloc p:last-child,.bloc ul:last-child{margin-bottom:0}
.bloc.large{grid-column:1/-1}
.lien{font-weight:700;color:var(--vert)}
table{width:100%;border-collapse:collapse;font-size:16.5px}
th,td{text-align:left;padding:11px 10px 11px 0;border-top:1px solid var(--trait)}
thead th{border-top:0;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--gris);font-weight:600}
td b{font-weight:700}
.docs{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}
.docs a{border:1px solid var(--trait);border-radius:6px;padding:9px 14px;text-decoration:none;font-weight:600;font-size:15.5px;background:var(--craie)}
.docs a:hover{border-color:var(--vert);color:var(--vert)}
/* club */
.chif{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:36px;border-top:1px solid var(--trait)}
.chif div{padding:22px 18px 0 0}
.chif b{display:block;font-stretch:75%;font-weight:800;font-size:58px;line-height:.95;color:var(--vert)}
.chif span{display:block;font-size:15px;color:var(--gris);margin-top:6px}
.regles{columns:2;column-gap:44px;margin:22px 0 0;padding-left:20px}
.regles li{margin-bottom:9px;break-inside:avoid}
.trio{display:grid;grid-template-columns:1.25fr 1fr;gap:22px;margin-top:8px}
.trio img{width:100%;height:100%;object-fit:cover}
.trio .ph{height:340px}
/* contact */
.ctc{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.ctc .bloc p{margin-bottom:10px}
.gd{font-stretch:75%;font-weight:800;font-size:25px;line-height:1.15;word-break:break-word}
footer{background:var(--sapin2);color:#C9D8CE;padding:54px 0 96px;font-size:15.5px}
footer .w{display:grid;grid-template-columns:1fr 1fr 1.5fr;gap:44px}
footer h3{font-size:19px;text-transform:uppercase;color:#fff;margin-bottom:12px;letter-spacing:.02em}
footer p{margin:0 0 7px}
footer .small{font-size:13.5px;line-height:1.5;color:#A9BDB0}
@media (max-width:1060px){
 .top .w{flex-wrap:wrap;gap:8px 16px;padding-top:10px}
 .top .btn{margin-left:auto}
 .nav{order:3;width:100%;margin:0 -28px;padding:0 20px;width:calc(100% + 56px);overflow-x:auto;scrollbar-width:none}
 .nav::-webkit-scrollbar{display:none}
 .nav a{padding:10px 10px}
 .lg{grid-template-columns:100px 1.4fr 1fr 1fr}
 .lg .go{display:none}
 .mat{grid-template-columns:repeat(3,1fr);row-gap:26px;border-top:0}
 .mat div{border-top:3px solid rgba(255,255,255,.22)}
 .mat div::before{top:-10px}
}
@media (max-width:820px){
 body{font-size:16.5px}
 .w{padding:0 20px}
 .maq{padding:8px 16px;font-size:12.5px}
 .nav{margin:0 -20px;padding:0 12px;width:calc(100% + 40px)}
 .logo{flex:1 1 0;min-width:0}.logo b{font-size:17.5px}.logo small{display:none}.logo svg{width:32px;height:32px}
 .top .btn{padding:8px 13px;font-size:14.5px}
 .hero .w{padding-top:48px;padding-bottom:96px}
 .hero::after{background:linear-gradient(180deg,rgba(8,32,23,.82),rgba(8,32,23,.7))}
 .hero .lead{font-size:18px}
 .cd{gap:18px;flex-wrap:wrap}.cd div{font-size:36px}.cd p{max-width:none;width:100%}
 .cred{display:none}
 .dep{padding-bottom:52px}
 .lg{grid-template-columns:76px 1fr;gap:6px 14px;padding:18px 18px}
 .lg .h{font-size:27px;grid-row:1/4}
 .lg .d{grid-column:2}
 .lg .d b{font-size:16.5px;display:inline}.lg .d span{display:inline;margin-left:6px}
 .sec{padding:52px 0}
 .duo,.fiche,.cols,.prix,.ctc,.trio{grid-template-columns:1fr;gap:26px}
 .fiche{padding:46px 0}
 .mat{grid-template-columns:repeat(2,1fr)}
 .chif{grid-template-columns:repeat(2,1fr)}
 .chif b{font-size:46px}
 .regles{columns:1}
 .trio .ph{height:auto}
 .bloc{padding:22px 20px}
 .ent{padding:40px 0 64px}
 .som{margin-top:-18px}
 footer .w{grid-template-columns:1fr;gap:28px}
 table{font-size:15px}
 th:nth-child(2),td:nth-child(2){display:none}
 td:first-child{width:46%}
}
'''

PIGNON = '<svg class="pignon" viewBox="0 0 1200 54" preserveAspectRatio="none" aria-hidden="true"><path fill="%s" d="M0 54V40L150 8l150 32 120-26 180 40 200-48 170 42 110-22 120 28v0z"/></svg>'
LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="6" fill="#17794C"/><path fill="#fff" d="M20 7 33 19v14H7V19z"/><path fill="#17794C" d="M17 24h6v9h-6z"/></svg>'

COMPTE = '''<script>
{const D=new Date('2027-02-21T08:45:00+01:00'),g=i=>document.getElementById(i);
 const tick=()=>{let s=Math.max(0,Math.floor((D-new Date())/1000));
  g('cj').textContent=Math.floor(s/86400);g('ch').textContent=Math.floor(s%86400/3600);g('cm').textContent=Math.floor(s%3600/60)};
 tick();setInterval(tick,30000);}
</script>'''


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    corps = re.sub(r'(\d) (km|€|h \d\d|h<|ans|m D\+|m de|litre|dossards|février|minutes)', lambda m: m.group(1) + '\u00a0' + m.group(2).replace(' ', '\u00a0'), corps)
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{titre} · Trail du Blanc Pignon 2027 : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap">
<style>{CSS}{chat_css}</style></head><body>

<div class="maq"><span>Maquette de site réalisée par EventLyx pour le Trail du Blanc Pignon. Ce n'est pas le site officiel.</span><a href="{ADEO}">Page d'inscription officielle</a></div>

<header class="top"><div class="w">
 <a class="logo" href="index.html">{LOGO}<span><b>Trail du Blanc Pignon</b><small>La Calotterie · Pas-de-Calais</small></span></a>
 <ul class="nav">{nav}</ul>
 <a class="btn" href="{SIGN}">S'inscrire</a>
</div></header>
{corps}
<footer><div class="w">
 <div><h3>L'organisation</h3><p>Omnisport de La Calotterie</p><p>Association loi 1901, siège en mairie de La Calotterie (62170)</p><p><a href="mailto:{MAIL}">{MAIL}</a></p></div>
 <div><h3>Liens officiels</h3><p><a href="{SIGN}">Inscriptions sur Adeorun</a></p><p><a href="{REGL}">Règlement 2027 (PDF)</a></p><p><a href="{CHRONO}">Résultats sur ChronOpale</a></p><p><a href="{PPS}">Parcours Prévention Santé</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le {RELEVE} sur la page d'inscription officielle du trail (Adeorun), son règlement 2027 et la fiche GoTrail.</p>
 <p class="small">Photos, Wikimedia Commons : le village de La Calotterie, Dguendel (CC BY 4.0) ; l'étang et l'église de La Calotterie, Jacques Rocquet (CC BY-SA 4.0). Photo du peloton : publiée par l'organisation. Plans des parcours : documents de l'organisation, fond de carte OpenRunner, Thunderforest, © contributeurs OpenStreetMap.</p></div>
</div></footer>
{chat_html}
{extra_js}
{chat_js}
</body></html>
'''


def entete(sur, h1, p):
    return f'<section class="ent"><div class="w"><p class="sur">{sur}</p><h1>{h1}</h1><p>{p}</p></div>{PIGNON % "#F5F2E9"}</section>'


CTA = f'''<section class="cta"><div class="w">
 <div><h2>Rendez-vous le 21 février</h2><p>Inscriptions en ligne jusqu'au samedi 20 février 2027 à 23 h 59, dans la limite de 500 dossards sur les trois trails.</p></div>
 <a class="btn" href="{SIGN}">S'inscrire sur Adeorun</a>
</div></section>'''

# ---------- Accueil ----------
lignes = ''.join(f'''<a class="lg" href="trails.html#{t['id']}">
 <div class="h">{t['h']}</div>
 <div class="n"><b>{t['nm']}</b><span>Trail · à partir de {t['age']}</span></div>
 <div class="d"><b>{t['km']} km</b><span>{t['dp']} m D+</span></div>
 <div class="d"><b>{t['p1']}</b><span>jusqu'au 14 février</span></div>
 <div class="go">La fiche →</div></a>''' for t in T)
lignes += '''<a class="lg" href="marches.html">
 <div class="h">9 h 45</div>
 <div class="n"><b>Les marches</b><span>Marche nordique · marche famille</span></div>
 <div class="d"><b>10 km</b><span>sans classement</span></div>
 <div class="d"><b>2 €</b><span>inscription sur place possible</span></div>
 <div class="go">La page →</div></a>'''

index = f'''<section class="hero">
 <img src="hero.jpg" alt="Le village de La Calotterie au milieu des bois" width="1600" height="900">
 <div class="w">
  <p class="sur">18e édition · La Calotterie (62)</p>
  <h1>Trail du <span>Blanc Pignon</span></h1>
  <p class="lead">Dimanche 21 février 2027. Trois trails de 10, 15 et 30 km dans les bois de La Calotterie, une marche et une marche nordique de 10 km.</p>
  <div class="acts"><a class="btn" href="{SIGN}">S'inscrire</a><a class="btn c" href="trails.html">Voir les parcours</a></div>
  <div class="cd" aria-label="Compte à rebours avant le premier départ">
   <div><span id="cj">–</span><small>jours</small></div><div><span id="ch">–</span><small>heures</small></div><div><span id="cm">–</span><small>minutes</small></div>
   <p>avant le départ du 30 km, à 8 h 45</p>
  </div>
 </div>
 <span class="cred">Photo : Dguendel, CC BY 4.0</span>
 {PIGNON % "#F5F2E9"}
</section>

<section class="dep"><div class="w">
 <div class="tete"><h2>Les départs du dimanche</h2><p>Quatre départs entre 8 h 45 et 9 h 45, une seule matinée. Les tarifs affichés sont ceux en vigueur jusqu'au 14 février.</p></div>
 <div class="tab">{lignes}</div>
 <p class="note">Âges minimums calculés au 31 décembre 2027 pour les trails et la marche nordique, au jour de l'événement pour la marche famille.</p>
</div></section>

<section class="sec b"><div class="w duo">
 <div>
  <p class="eti">Le terrain</p>
  <h2>Des chemins ouverts ce jour-là seulement</h2>
  <p>Le trail emprunte des zones boisées et des propriétés privées. Leurs propriétaires autorisent le passage des coureurs le jour de la course, et uniquement ce jour-là.</p>
  <p>Aucun kilométrage n'est affiché sur le parcours : on suit le balisage. Les commissaires et les bénévoles des ravitaillements peuvent vous donner votre position kilométrique.</p>
  <p><a class="lien" href="trails.html">Les trois parcours et leurs plans →</a></p>
 </div>
 <figure><div class="ph"><img src="peloton.jpg" alt="Un groupe de coureurs du Trail du Blanc Pignon en sous-bois" width="744" height="473" loading="lazy"></div><figcaption>Le peloton du Trail du Blanc Pignon. Photo publiée par l'organisation.</figcaption></figure>
</div></section>

<section class="sec s"><div class="w">
 <p class="eti">Dimanche 21 février 2027</p>
 <h2>La matinée, heure par heure</h2>
 <div class="mat">
  <div><b>7 h 45</b><span>Ouverture du retrait des dossards, salle des Associations, place de l'Église</span></div>
  <div><b>8 h 45</b><span>Départ du Grand Pignon, 30 km</span></div>
  <div><b>9 h 30</b><span>Départ du Blanc Pignon, 15 km, et du Petit Pignon, 10 km</span></div>
  <div><b>9 h 45</b><span>Départ de la marche et de la marche nordique</span></div>
  <div><b>12 h 30</b><span>Remise des prix, salle du Domaine du Blanc Pignon</span></div>
  <div><b>12 h 45</b><span>Fin de course</span></div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="tete"><h2>Les tarifs</h2><p>Les inscriptions se font uniquement en ligne. Pas d'inscription sur place pour les trails.</p></div>
 <div class="prix">
  <div class="now"><h3>Jusqu'au 14 février</h3><p class="q">Tarif en cours</p>
   <ul><li><span>Le Grand Pignon, 30 km</span><b>15 €</b></li><li><span>Le Blanc Pignon, 15 km</span><b>13 €</b></li><li><span>Le Petit Pignon, 10 km</span><b>10 €</b></li><li><span>Marche et marche nordique</span><b>2 €</b></li></ul></div>
  <div><h3>Du 15 au 20 février</h3><p class="q">Clôture le samedi 20 février à 23 h 59</p>
   <ul><li><span>Le Grand Pignon, 30 km</span><b>20 €</b></li><li><span>Le Blanc Pignon, 15 km</span><b>18 €</b></li><li><span>Le Petit Pignon, 10 km</span><b>15 €</b></li><li><span>Marche et marche nordique</span><b>2 €</b></li></ul></div>
 </div>
 <p class="note">Un lot technique est remis à chaque inscrit présent au retrait de son dossard. <a class="lien" href="infos.html">Toutes les infos pratiques →</a></p>
</div></section>
{CTA}'''

# ---------- Les trails ----------
fiches = ''
for t in T:
    pts = ''.join(f'<li>{x}</li>' for x in t['plus'])
    fiches += f'''<article class="fiche" id="{t['id']}">
 <div>
  <div class="gros"><b>{t['km']}</b><span>km</span></div>
  <h2>{t['nm']}</h2>
  <p>{t['txt']}</p>
  <ul class="faits">
   <li><small>Départ</small><b>Dimanche, {t['h']}</b></li>
   <li><small>Dénivelé positif</small><b>{t['dp']} m</b></li>
   <li><small>Âge minimum</small><b>{t['age']} au 31 décembre 2027</b></li>
   <li><small>Catégories</small><b>{t['cat']}</b></li>
   <li><small>Jusqu'au 14 février</small><b>{t['p1']}</b></li>
   <li><small>Du 15 au 20 février</small><b>{t['p2']}</b></li>
  </ul>
  <ul class="pts">{pts}</ul>
  <div class="acts"><a class="btn" href="{SIGN}">S'inscrire au {t['km']} km</a><a class="btn l" href="{t['pdf']}">Le plan en PDF</a></div>
 </div>
 <figure class="plan"><img src="{t['img']}" alt="Plan du parcours de {t['km']} km autour de La Calotterie" width="1100" height="1632" loading="lazy"><figcaption>Parcours du {t['km']} km. Document de l'organisation.</figcaption></figure>
</article>'''

trails = entete('Trois distances · dimanche 21 février 2027', 'Les trails',
                "Le Grand Pignon, le Blanc Pignon et le Petit Pignon : 30, 15 et 10 km en sous-bois, chronométrés, limités à 500 dossards au total.") + f'''
<div class="w"><nav class="som" aria-label="Aller à une distance">{''.join(f'<a href="#{t["id"]}">{t["km"]} km · {t["nm"]}</a>' for t in T)}</nav></div>
<div class="w">{fiches}</div>
<section class="sec b"><div class="w cols">
 <div class="bloc"><h2>Pour prendre le départ</h2>
  <ul><li>Une licence FFA en cours de validité (Athlé Compétition, Athlé Entreprise, Athlé Running ou Pass' Running), ou un PPS de moins de trois mois.</li>
  <li>Le dossard épinglé sur la poitrine, entièrement lisible : la puce de chronométrage y est collée.</li>
  <li>Pas de bâtons de marche nordique en course, pas d'accompagnateur sans dossard, pas d'animaux.</li></ul>
  <p><a class="lien" href="infos.html#pps">Le PPS, mode d'emploi →</a></p></div>
 <div class="bloc"><h2>Matériel de sécurité</h2>
  <p>Le règlement (article 4) cite notamment :</p>
  <ul><li>un système d'hydratation de 0,5 litre minimum ;</li><li>une couverture de survie et un sifflet ;</li><li>une veste imperméable et coupe-vent, des vêtements chauds ;</li><li>un téléphone portable en état de marche.</li></ul>
  <p><a class="lien" href="{REGL}">Lire le règlement complet (PDF) →</a></p></div>
</div></section>
{CTA}'''

# ---------- Les marches ----------
marches = entete('10 km · départ à 9 h 45', 'Les marches',
                 "La Nordique Blanc Pignon et le Blanc Pignon en Marche partent ensemble, un quart d'heure après les trails. Sans chrono ni classement.") + f'''
<section class="sec"><div class="w duo" style="align-items:start">
 <div>
  <div class="bloc" id="nordique" style="margin-bottom:22px"><p class="eti">Marche nordique</p><h2>La Nordique Blanc Pignon</h2>
   <ul class="faits"><li><small>Distance</small><b>10 km</b></li><li><small>Départ</small><b>Dimanche, 9 h 45</b></li><li><small>Âge minimum</small><b>16 ans au 31 décembre 2027</b></li><li><small>Tarif</small><b>2 €</b></li></ul>
   <div class="acts"><a class="btn" href="{SIGN}">S'inscrire à la marche nordique</a></div></div>
  <div class="bloc" id="famille"><p class="eti">Marche famille</p><h2>Le Blanc Pignon en Marche</h2>
   <ul class="faits"><li><small>Distance</small><b>10 km</b></li><li><small>Départ</small><b>Dimanche, 9 h 45</b></li><li><small>Âge minimum</small><b>7 ans le jour de l'événement</b></li><li><small>Tarif</small><b>2 €</b></li></ul>
   <div class="acts"><a class="btn" href="{SIGN}">S'inscrire à la marche</a></div></div>
 </div>
 <figure class="plan"><img src="parcours-marche.jpg" alt="Plan du parcours de la marche de 10 km autour de La Calotterie" width="1100" height="1632" loading="lazy"><figcaption>Parcours de la marche. Document de l'organisation. <a class="lien" href="{PDF_MARCHE}">Le plan en PDF</a></figcaption></figure>
</div></section>
<section class="sec b"><div class="w duo">
 <figure><div class="ph"><img src="etang.jpg" alt="Un étang bordé d'arbres à La Calotterie" width="1200" height="800" loading="lazy"></div><figcaption>L'étang de La Calotterie. Photo : Jacques Rocquet, CC BY-SA 4.0.</figcaption></figure>
 <div>
  <p class="eti">Bon à savoir</p>
  <h2>Venir marcher, tout simplement</h2>
  <ul class="pts">
   <li>Pour la marche, ni PPS ni licence : il n'y a pas de classement.</li>
   <li>L'inscription est possible en ligne, ou sur place le dimanche matin : c'est la seule épreuve dans ce cas.</li>
   <li>Retrait à la salle des Associations, place de l'Église, à partir de 7 h 45.</li>
   <li>Les animaux ne sont pas admis sur les parcours.</li>
   <li>Comme pour les trails, on ne revient pas sur les chemins privés avant ou après la date.</li>
  </ul>
 </div>
</div></section>
{CTA}'''

# ---------- Infos pratiques ----------
infos = entete('Inscriptions · dossards · règlement', 'Infos pratiques',
               "Tout ce qu'il faut savoir avant de venir à La Calotterie le dimanche 21 février 2027.") + f'''
<section class="sec"><div class="w cols">
 <div class="bloc large" id="inscriptions"><h2>Inscriptions et tarifs</h2>
  <p>Les inscriptions se font uniquement par internet, sur Adeorun, jusqu'au samedi 20 février 2027 à 23 h 59. Les trois trails sont limités aux 500 premiers inscrits, toutes distances confondues, et l'organisation peut clôturer à tout moment. Aucune inscription sur place le jour de la course, sauf pour la marche et la marche nordique.</p>
  <table><thead><tr><th>Épreuve</th><th>Départ</th><th>Jusqu'au 14 février</th><th>Du 15 au 20 février</th></tr></thead><tbody>
   <tr><td><b>Le Grand Pignon</b>, 30 km</td><td>8 h 45</td><td>15 €</td><td>20 €</td></tr>
   <tr><td><b>Le Blanc Pignon</b>, 15 km</td><td>9 h 30</td><td>13 €</td><td>18 €</td></tr>
   <tr><td><b>Le Petit Pignon</b>, 10 km</td><td>9 h 30</td><td>10 €</td><td>15 €</td></tr>
   <tr><td><b>Marche</b> et <b>marche nordique</b>, 10 km</td><td>9 h 45</td><td>2 €</td><td>2 €</td></tr>
  </tbody></table>
  <p style="margin-top:18px"><a class="btn" href="{SIGN}">S'inscrire sur Adeorun</a></p></div>

 <div class="bloc" id="pps"><h2>Licence ou PPS</h2>
  <p>Pour les trois trails, il faut présenter :</p>
  <ul><li>soit une licence Athlé Compétition, Athlé Entreprise, Athlé Running ou un Pass' Running de la FFA, en cours de validité le jour de la course ;</li>
  <li>soit un PPS, le Parcours Prévention Santé, réalisé au maximum trois mois avant la course.</li></ul>
  <p>Aucun autre document n'est accepté. Pour la marche, ni PPS ni licence.</p>
  <p><a class="lien" href="{PPS}">Faire son PPS sur pps.athle.fr →</a></p></div>

 <div class="bloc" id="dossards"><h2>Retrait des dossards</h2>
  <p>Uniquement le dimanche matin, à partir de 7 h 45 et au plus tard 30 minutes avant votre départ.</p>
  <ul><li>Salle des Associations, place de l'Église, à côté de l'école de La Calotterie.</li>
  <li>Une pièce d'identité est demandée, ou des copies pour retirer les dossards d'une équipe.</li>
  <li>Pas de cession de dossard sans accord de l'organisation.</li></ul></div>

 <div class="bloc" id="chrono"><h2>Chronométrage</h2>
  <p>Le chronométrage est assuré par ChronOpale, avec une puce collée au dossard. Le dossard se porte sur la poitrine, visible : ni plié, ni roulé, ni dans une poche.</p>
  <p>Le classement est établi sur le temps officiel, au coup de pistolet. Les résultats sont publiés sur le site de ChronOpale.</p>
  <p><a class="lien" href="{CHRONO}">chronopale.fr →</a></p></div>

 <div class="bloc" id="ravitaillements"><h2>Ravitaillements</h2>
  <ul><li>Deux postes de ravitaillement et de contrôle sur le parcours, solide et liquide.</li>
  <li>Un troisième point, sucre et eau, sur le 30 km, vers le km 26.</li>
  <li>Un ravitaillement à l'arrivée.</li></ul>
  <p>Le ravitaillement personnel est autorisé. Sur le 30 km, une réserve d'eau de 0,5 litre minimum et une réserve alimentaire sont obligatoires.</p></div>

 <div class="bloc" id="recompenses"><h2>Récompenses</h2>
  <p>Un lot technique est remis à chaque concurrent inscrit et présent au retrait de son dossard.</p>
  <p>La remise des prix a lieu à la salle du Domaine du Blanc Pignon, à partir de 12 h 30. La présence est obligatoire pour recevoir son prix.</p></div>

 <div class="bloc" id="secours"><h2>Secours et assurance</h2>
  <p>L'assistance médicale est confiée à Opale Secourisme, avec un PC course placé près de l'arrivée.</p>
  <p>L'organisation est couverte en responsabilité civile. Les licenciés sont assurés par leur licence ; les autres participants doivent avoir leur propre assurance individuelle accident.</p></div>

 <div class="bloc" id="annulation"><h2>Forfait, annulation</h2>
  <p>Pas de remboursement en cas de forfait. L'organisation propose le report de l'inscription à l'année suivante, sur présentation d'un certificat médical, pour toute demande faite au moins 6 jours avant l'épreuve.</p>
  <p>En cas de force majeure ou de conditions mettant en danger les concurrents, l'organisation peut annuler ou neutraliser une épreuve, sans remboursement.</p></div>

 <div class="bloc" id="documents"><h2>Documents</h2>
  <div class="docs"><a href="{REGL}">Règlement 2027</a><a href="{T[0]['pdf']}">Parcours 30 km</a><a href="{T[1]['pdf']}">Parcours 15 km</a><a href="{T[2]['pdf']}">Parcours 10 km</a><a href="{PDF_MARCHE}">Parcours marche</a></div></div>
</div></section>
<section class="sec b"><div class="w duo">
 <div>
  <p class="eti">Le dimanche matin</p>
  <h2>Rendez-vous place de l'Église</h2>
  <p>Les dossards se retirent à la salle des Associations, place de l'Église, à côté de l'école. Prévoyez d'arriver au moins une demi-heure avant votre départ.</p>
  <p><a class="lien" href="https://www.openstreetmap.org/?mlat=50.4754&amp;mlon=1.7262#map=15/50.4754/1.7262">Voir La Calotterie sur la carte →</a></p>
 </div>
 <figure><div class="ph"><img src="eglise.jpg" alt="L'église de La Calotterie" width="1200" height="800" loading="lazy"></div><figcaption>L'église de La Calotterie. Photo : Jacques Rocquet, CC BY-SA 4.0.</figcaption></figure>
</div></section>
{CTA}'''

# ---------- Le club ----------
club = entete('Association loi 1901 · La Calotterie', 'Le club',
              "Le Trail du Blanc Pignon est organisé par l'Omnisport de La Calotterie, dont le siège est en mairie.") + f'''
<section class="sec"><div class="w">
 <div class="duo">
  <div>
   <p class="eti">L'organisateur</p>
   <h2>L'Omnisport de La Calotterie</h2>
   <p>L'Omnisport de La Calotterie est une association loi 1901. Elle organise chaque hiver le Trail du Blanc Pignon, qui en sera à sa 18e édition le dimanche 21 février 2027.</p>
   <p>Le jour de la course, ses bénévoles tiennent le retrait des dossards, les ravitaillements et les postes de signaleurs tout au long des parcours.</p>
  </div>
  <figure><div class="ph"><img src="peloton.jpg" alt="Des coureurs du Trail du Blanc Pignon" width="744" height="473" loading="lazy"></div><figcaption>Photo publiée par l'organisation.</figcaption></figure>
 </div>
 <div class="chif">
  <div><b>18e</b><span>édition en 2027</span></div>
  <div><b>361</b><span>participants en 2026</span></div>
  <div><b>5</b><span>épreuves : trois trails, deux marches</span></div>
  <div><b>500</b><span>dossards au maximum sur les trails</span></div>
 </div>
</div></section>
<section class="sec s"><div class="w">
 <p class="eti">L'esprit de la course</p>
 <h2>Des bois privés, à respecter</h2>
 <p style="max-width:44em;margin-top:18px">Les parcours traversent des sites privés, parfois protégés. Les propriétaires les ouvrent le jour de la course, et uniquement ce jour-là. En s'inscrivant, chaque participant s'engage à :</p>
 <ul class="regles">
  <li>respecter strictement l'itinéraire et le balisage ;</li>
  <li>ne pas retourner sur les propriétés privées avant ou après la course ;</li>
  <li>respecter les signaleurs et les organisateurs ;</li>
  <li>ne rien jeter dans la nature : un déchet abandonné hors des zones de ravitaillement, c'est la mise hors course ;</li>
  <li>ne pas courir avec des bâtons de marche nordique ;</li>
  <li>venir sans animal de compagnie.</li>
 </ul>
</div></section>
<section class="sec"><div class="w">
 <div class="tete"><h2>La Calotterie</h2><p>Un village du Pas-de-Calais, entouré de bois et d'étangs.</p></div>
 <div class="trio">
  <figure><div class="ph"><img src="hero.jpg" alt="Le village de La Calotterie vu des hauteurs" width="1600" height="900" loading="lazy"></div><figcaption>Le village. Photo : Dguendel, CC BY 4.0.</figcaption></figure>
  <figure><div class="ph"><img src="etang.jpg" alt="L'étang de La Calotterie" width="1200" height="800" loading="lazy"></div><figcaption>L'étang. Photo : Jacques Rocquet, CC BY-SA 4.0.</figcaption></figure>
 </div>
 <div class="bloc" style="margin-top:34px"><h2>Partenaires</h2><p>Le chronométrage et les résultats sont assurés par <a class="lien" href="{CHRONO}">ChronOpale</a>. L'assistance médicale est confiée à Opale Secourisme.</p></div>
</div></section>
{CTA}'''

# ---------- Contact ----------
contact = entete('Une question avant le 21 février ?', 'Contact',
                 "L'organisation répond par mail. Pour une question simple, l'assistant en bas à droite a déjà la plupart des réponses.") + f'''
<section class="sec"><div class="w">
 <div class="ctc">
  <div class="bloc"><h2>L'organisation</h2><p>Thierry Delplanque, Omnisport de La Calotterie</p><p class="gd"><a href="mailto:{MAIL}">{MAIL}</a></p><p><a class="btn" href="mailto:{MAIL}?subject=Trail%20du%20Blanc%20Pignon%202027">Écrire à l'organisation</a></p></div>
  <div class="bloc"><h2>Inscriptions</h2><p>Les inscriptions, la liste des participants et les documents de course sont sur la page Adeorun du trail.</p><p><a class="btn l" href="{SIGN}">Ouvrir la page d'inscription</a></p></div>
  <div class="bloc"><h2>Résultats</h2><p>Les classements sont publiés par le chronométreur, ChronOpale, après la course.</p><p><a class="btn l" href="{CHRONO}">chronopale.fr</a></p></div>
 </div>
 <div class="cols" style="margin-top:22px">
  <div class="bloc"><h2>Le jour de la course</h2><p>Retrait des dossards à partir de 7 h 45 : salle des Associations, place de l'Église, à côté de l'école, 62170 La Calotterie.</p><p>Remise des prix à partir de 12 h 30 : salle du Domaine du Blanc Pignon.</p></div>
  <div class="bloc"><h2>Le siège</h2><p>Omnisport de La Calotterie<br>Association loi 1901<br>Mairie de La Calotterie, 62170 La Calotterie</p></div>
 </div>
</div></section>
{CTA}'''

os.makedirs(DIR, exist_ok=True)
for fichier, titre, corps, js in [('index.html', 'Accueil', index, COMPTE), ('trails.html', 'Les trails', trails, ''),
                                  ('marches.html', 'Les marches', marches, ''), ('infos.html', 'Infos pratiques', infos, ''),
                                  ('club.html', 'Le club', club, ''), ('contact.html', 'Contact', contact, '')]:
    with open(os.path.join(DIR, fichier), 'w', encoding='utf-8') as f:
        f.write(page(fichier, titre, corps, js))
    print('écrit', fichier)
