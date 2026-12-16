"""Maquette Trail des Callunes (Ban-de-Sapt, Vosges) : trail hivernal et nocturne, édition du samedi 6 février 2027.
Vrai site à quatre pages : accueil (index.html), les courses (courses.html), infos pratiques et inscriptions (infos.html),
contact (contact.html). En-tête, pied de page, bandeau maquette et assistant identiques sur chaque page.
Mise en page propre : site de nuit (bleu nuit, crème, vert sauge de l'affiche 2027), une couleur par format reprise de l'affiche,
titres en Barlow Condensed. L'accueil suit la soirée heure par heure, du retrait des dossards aux trois départs à la frontale.
Sources, relevées le 16 décembre 2026 : affiche 2027 publiée sur le blog du trail, fiche du calendrier FFA 2027,
fiche et formulaire d'inscription Le-Sportif.com. Le règlement 2027 n'est pas publié : ce qui vient du règlement 2025 est signalé comme tel.
Photos : Wikimedia Commons (crédits dans le pied de page). Les affiches du trail ne sont pas reprises comme photos.
Usage : python3 _gabarit/sites/trail_des_callunes.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'trail-des-callunes')
BLOG = 'http://traildescallunes.canalblog.com/'
SIGN = 'https://www.le-sportif.com/calendrier/228246/trail-des-callunes-2027-ban-de-sapt/trail-course-nature'
FFA = 'https://www.athle.fr/competitions/trail-des-callunes-88210-ban-de-sapt/356653'
MAIL = 'traildescallunes@gmail.com'
RELEVE = '16 décembre 2026'

# Les quatre formats, dans l'ordre des départs du soir (la rando part l'après-midi). col = couleur du format sur l'affiche 2027.
F = [
    dict(id='fortiche', nm="La Fort'iche", genre='Trail nocturne', km='27', dp='999 m', h='18 h 00', age="Né(e)s en 2007 et avant", cat='Espoirs à masters',
         eur='27 €', col='#8DB7EE', etat='Complet', etat2="liste d'attente ouverte", ok=False,
         txt="La grande boucle de la soirée, et le premier départ : 27 km et 999 m de dénivelé positif, entièrement à la frontale."),
    dict(id='callunette', nm='La Callunette', genre='Trail nocturne', km='15', dp='550 m', h='18 h 30', age="Né(e)s en 2009 et avant", cat='Juniors à masters',
         eur='15 €', col='#EE7FA6', etat='Complet', etat2="liste d'attente ouverte", ok=False,
         txt="Le format intermédiaire : 15 km et 550 m de dénivelé positif, départ une demi-heure après la Fort'iche."),
    dict(id='ouf', nm='La Ouf', genre='Trail nocturne', km='7', dp='180 m', h='18 h 35', age="Né(e)s en 2011 et avant", cat='Cadets à masters',
         eur='8 €', col='#A8CC97', etat='Complet', etat2="liste d'attente ouverte", ok=False,
         txt="Le format court, pour goûter à la nuit en forêt : 7 km et 180 m de dénivelé positif. Elle apparaît aussi sous le nom de Callun'Ouf."),
    dict(id='rando', nm='La rando', genre='Randonnée', km='10', dp='à confirmer', h='13 h 00', age='À confirmer', cat='',
         eur='5 €', col='#F2B955', etat='Ouverte', etat2="jusqu'au 4 février, 9 h 35", ok=True,
         txt="Dix kilomètres à marcher l'après-midi, avant les départs du soir. Le dénivelé n'est pas annoncé."),
]

chat_css, chat_html, chat_js = block(dict(
    acc='#2F6B4A', acc1='#4E8F68', acc2='#17402B', ink='#0E1A2B', bg='#F3F6F1', rgb='47,107,74',
    ini='TDC', font="'Barlow',system-ui,sans-serif", bottom=24,
    tz='Une question sur le trail ?', small='Samedi 6 février 2027', title='Trail des Callunes',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail des Callunes</strong>.</p><p>Date, formats, inscriptions, retrait des dossards, matériel… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'organisation. En attendant, vous pouvez écrire à " + MAIL + ".",
    Q=[["📅 Date", "C'est quand ?"], ["🏃 Les courses", "Quelles sont les courses ?"], ["📝 Inscriptions", "Comment s'inscrire ?"],
       ["🎽 Dossards", "Où retirer mon dossard ?"], ["🔦 Matériel", "Quel matériel faut-il ?"], ["💶 Tarifs", "Quels sont les tarifs ?"], ["🥾 Rando", "Et la randonnée ?"]],
    R=[
        [['tarif', 'prix', 'cout', '€', 'euro', 'payer', 'paiement'], "Tarifs 2027 affichés sur la page d'inscription : Fort'iche 27 km : 27 € · Callunette 15 km : 15 € · Ouf 7 km : 8 € · rando 10 km : 5 €. Paiement par carte bancaire. Majoration de 2 € le jour J, dans la limite des places restantes."],
        [['complet', 'attente', 'place'], "Au " + RELEVE + ", les trois trails affichent complet sur la page d'inscription, avec une liste d'attente ouverte. La rando de 10 km reste ouverte."],
        [['inscri', 'sportif', 'registration', 'engag'], "Les inscriptions se font en ligne sur Le-Sportif.com. Au " + RELEVE + " : les trois trails affichent complet, avec une liste d'attente ; la rando de 10 km est ouverte jusqu'au 4 février 2027 à 9 h 35."],
        [['retrait', 'dossard'], "Retrait des dossards : vendredi 5 février 2027 chez Decathlon Saint-Dié, de 16 h 30 à 19 h 00, ou samedi 6 février à la salle des fêtes de Ban-de-Sapt, de 16 h 30 à 17 h 50 au plus tard. Une pièce d'identité est obligatoire."],
        [['pps', 'certificat', 'licence', 'medical', 'identite', 'papier', 'document'], "Le PPS (Parcours de Prévention Santé, à faire en ligne sur pps.athle.fr) est obligatoire, et une pièce d'identité est demandée au retrait du dossard."],
        [['frontale', 'lampe', 'materiel', 'equipement', 'sifflet', 'couverture'], "La lampe frontale est obligatoire : les trails se courent de nuit. En 2025, le règlement demandait aussi un sifflet et une couverture de survie sur la grande distance ; c'est à confirmer pour 2027."],
        [['quel age', 'age min', 'mineur', 'enfant', 'categorie', 'naissance', 'jeune'], "Années de naissance admises : Fort'iche, 2007 et avant ; Callunette, 2009 et avant ; Ouf, 2011 et avant."],
        [['ravit', 'manger', 'boire', 'repas', 'buffet'], "Les ravitaillements 2027 sont à confirmer. En 2025, les courses se faisaient en autosuffisance, avec un buffet à l'arrivée."],
        [['parking', 'garer', 'stationn', 'douche', 'vestiaire'], "Je n'ai pas cette information pour 2027 : elle est à confirmer auprès de l'organisation, " + MAIL + "."],
        [['quand', 'date', '2027', 'quel jour', 'prochaine', 'edition'], "Le Trail des Callunes a lieu le samedi 6 février 2027 à Ban-de-Sapt, dans les Vosges. La rando part à 13 h 00, puis les trails à 18 h 00, 18 h 30 et 18 h 35."],
        [['heure', 'horaire', 'depart', 'programme'], "Samedi 6 février 2027 : rando à 13 h 00, Fort'iche (27 km) à 18 h 00, Callunette (15 km) à 18 h 30, Ouf (7 km) à 18 h 35."],
        [['rando', 'marche'], "La rando fait 10 km, départ à 13 h 00 le samedi 6 février 2027. 5 €, inscription en ligne ouverte jusqu'au 4 février à 9 h 35."],
        [['fort', '27', 'grande', 'long'], "La Fort'iche : 27 km, 999 m de dénivelé positif, départ à 18 h 00. Né(e)s en 2007 et avant. 27 €. Complet au " + RELEVE + ", liste d'attente ouverte."],
        [['callunette', '15'], "La Callunette : 15 km, 550 m de dénivelé positif, départ à 18 h 30. Né(e)s en 2009 et avant. 15 €. Complet au " + RELEVE + ", liste d'attente ouverte."],
        [['ouf', '7 km', '7km', 'petit', 'court'], "La Ouf : 7 km, 180 m de dénivelé positif, départ à 18 h 35. Né(e)s en 2011 et avant. 8 €. Complet au " + RELEVE + ", liste d'attente ouverte."],
        [['parcours', 'trace', 'gpx', 'denivele', 'balis', 'neige'], "Les parcours 2027 ne sont pas encore publiés. Dénivelés annoncés : 999 m pour le 27 km, 550 m pour le 15 km, 180 m pour le 7 km. Pendant les épreuves, le circuit est fermé à toute circulation."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'], "Trois trails nocturnes et une rando : la Fort'iche (27 km, 999 m D+), la Callunette (15 km, 550 m D+), la Ouf (7 km, 180 m D+) et une rando de 10 km l'après-midi."],
        [['resultat', 'classement'], "Les résultats des éditions précédentes sont publiés sur le blog du trail, traildescallunes.canalblog.com."],
        [["c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'adresse', 'sapt', 'salle', 'venir', 'acces'], "Le trail se court à Ban-de-Sapt, dans les Vosges (88210). Le samedi, les dossards se retirent à la salle des fêtes du village."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler', 'organisat'], "Vous pouvez écrire à l'organisation : " + MAIL + " (Richard Garnier)."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail des Callunes."],
    ]))

CSS = r'''
:root{color-scheme:dark;--nuit:#0A1322;--nuit2:#111D33;--nuit3:#182744;--creme:#F2EBDD;--brume:#A9B6C9;--sauge:#A8CC97;--lampe:#FFD98A;--trait:rgba(242,235,221,.14);--f:'Barlow',system-ui,sans-serif;--ft:'Barlow Condensed','Barlow',system-ui,sans-serif}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--nuit);color:var(--creme);font:18px/1.6 var(--f)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--ft);font-weight:800;text-transform:uppercase;letter-spacing:.01em;line-height:.98;margin:0}
.w{max-width:1180px;margin:0 auto;padding:0 32px}
.maq{background:#05090F;color:var(--creme);font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--sauge)}
/* en-tête */
.top{position:sticky;top:0;z-index:15;background:rgba(10,19,34,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--trait)}
.top .w{display:flex;align-items:center;gap:28px;min-height:70px}
.logo{text-decoration:none;display:flex;flex-direction:column;line-height:1}
.logo b{font:800 25px/1 var(--ft);text-transform:uppercase;letter-spacing:.02em}
.logo b i{font-style:normal;color:var(--sauge)}
.logo small{font:500 12.5px/1.4 var(--f);color:var(--brume);letter-spacing:.06em;text-transform:uppercase;margin-top:3px}
.nav{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:6px}
.nav a{display:block;text-decoration:none;font:600 16px/1 var(--f);padding:11px 14px;border-radius:999px;white-space:nowrap}
.nav a:hover{background:var(--nuit3)}
.nav a[aria-current=page]{background:var(--creme);color:var(--nuit)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 24px;border-radius:999px;background:var(--sauge);color:var(--nuit);text-decoration:none;font:700 17px/1 var(--f);border:0;transition:filter .15s}
.btn:hover{filter:brightness(1.08)}
.btn.l{background:transparent;color:var(--creme);box-shadow:inset 0 0 0 2px rgba(242,235,221,.55)}
.btn.l:hover{background:rgba(242,235,221,.1);filter:none}
/* accueil : héros */
.hero{position:relative;background:#0A1322 url(hero.jpg) 60% 45%/cover no-repeat}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,15,28,.93) 0%,rgba(8,15,28,.74) 46%,rgba(8,15,28,.28) 100%),linear-gradient(0deg,#0A1322 0%,rgba(10,19,34,0) 34%)}
.hero .w{position:relative;padding-top:92px;padding-bottom:84px;min-height:620px;display:flex;flex-direction:column;justify-content:center}
.kick{font:600 15px/1.3 var(--f);letter-spacing:.16em;text-transform:uppercase;color:var(--sauge);margin:0 0 18px}
.hero h1{font-size:clamp(64px,10.4vw,148px);font-weight:800}
.hero h1 span{display:block;color:var(--lampe)}
.hero .date{font:700 clamp(26px,3.2vw,40px)/1.1 var(--ft);text-transform:uppercase;letter-spacing:.03em;margin:22px 0 10px}
.hero .lead{font-size:20px;max-width:30em;margin:0 0 30px;color:#DCE3EE}
.acts{display:flex;gap:12px;flex-wrap:wrap}
.count{margin-top:38px;display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.count p{margin:0;font:600 14px/1.35 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--brume);max-width:11em}
.count div{display:flex;gap:10px}
.count span{min-width:82px;padding:10px 8px 8px;border-radius:12px;background:rgba(10,19,34,.72);box-shadow:inset 0 0 0 1px var(--trait);text-align:center;font:500 12.5px/1.2 var(--f);color:var(--brume);text-transform:uppercase;letter-spacing:.08em}
.count b{display:block;font:800 40px/1 var(--ft);color:var(--creme);letter-spacing:0}
/* bandeau d'état */
.etat{background:var(--nuit2);border-top:1px solid var(--trait);border-bottom:1px solid var(--trait)}
.etat .w{display:flex;align-items:center;gap:18px 28px;flex-wrap:wrap;padding-top:20px;padding-bottom:20px}
.etat p{margin:0;flex:1;min-width:260px}
.etat p small{display:block;color:var(--brume);font-size:14.5px}
.pst{display:inline-flex;align-items:center;gap:8px;font:700 13px/1 var(--f);letter-spacing:.08em;text-transform:uppercase;padding:8px 12px;border-radius:999px;background:rgba(242,235,221,.1);white-space:nowrap}
.pst::before{content:"";width:9px;height:9px;border-radius:50%;background:#E2685C}
.pst.ok::before{background:#5FD08A}
/* sections */
.sec{padding:92px 0}
.sec.alt{background:var(--nuit2)}
.sh{display:flex;justify-content:space-between;align-items:end;gap:20px 40px;flex-wrap:wrap;margin-bottom:40px}
.sh h2{font-size:clamp(40px,5vw,68px)}
.sh p{margin:0;max-width:32em;color:var(--brume)}
/* accueil : les formats */
.fmts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.fmt{display:flex;flex-direction:column;background:var(--nuit2);border-radius:18px;padding:22px 22px 20px;text-decoration:none;border-top:5px solid var(--c);transition:transform .15s,background .15s}
.sec.alt .fmt{background:var(--nuit)}
.fmt:hover{transform:translateY(-3px);background:var(--nuit3)}
.fmt .g{font:600 12.5px/1 var(--f);letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
.fmt h3{font-size:30px;margin:10px 0 14px}
.fmt .km{font:800 78px/.86 var(--ft);color:var(--c)}
.fmt .km small{font:700 22px/1 var(--ft);margin-left:6px;color:var(--creme)}
.fmt ul{list-style:none;margin:18px 0 18px;padding:0;display:grid;gap:7px;font-size:16px}
.fmt li{display:flex;justify-content:space-between;gap:10px;border-bottom:1px solid var(--trait);padding-bottom:7px}
.fmt li span{color:var(--brume)}
.fmt .pst{margin-top:auto;align-self:flex-start}
/* accueil : la soirée heure par heure */
.soir{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:56px;align-items:start}
.soir figure{margin:0;position:sticky;top:96px}
.soir figure img{border-radius:20px;aspect-ratio:4/5;object-fit:cover;width:100%}
.soir figcaption{font-size:14px;color:var(--brume);margin-top:10px}
.jour{font:700 15px/1 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--sauge);margin:0 0 14px}
.jour+.rail{margin-bottom:38px}
.rail{list-style:none;margin:0;padding:0;position:relative}
.rail::before{content:"";position:absolute;left:119px;top:14px;bottom:14px;width:2px;background:var(--trait)}
.rail li{display:grid;grid-template-columns:100px 40px minmax(0,1fr);align-items:start;padding:11px 0}
.rail .t{font:800 30px/1 var(--ft);text-align:right;white-space:nowrap}
.rail .d{width:14px;height:14px;border-radius:50%;background:var(--c,var(--brume));margin:8px auto 0;position:relative;box-shadow:0 0 0 5px var(--bg,var(--nuit))}
.rail .x b{display:block;font:700 19px/1.25 var(--f)}
.rail .x span{color:var(--brume);font-size:16px}
/* bandeau « à la frontale » */
.band{position:relative;background:#0A1322 url(nuit.jpg) center 58%/cover no-repeat}
.band::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,19,34,.82),rgba(10,19,34,.5) 50%,rgba(10,19,34,.9))}
.band .w{position:relative;padding-top:110px;padding-bottom:110px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}
.band h2{font-size:clamp(44px,6vw,84px)}
.band h2 span{display:block;color:var(--lampe)}
.trio{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.trio li{background:rgba(10,19,34,.78);box-shadow:inset 0 0 0 1px var(--trait);border-radius:16px;padding:16px 18px}
.trio b{display:block;font:700 19px/1.25 var(--f)}
.trio span{color:var(--brume);font-size:16px}
/* en-tête des pages intérieures */
.ph{position:relative;background:#0A1322 center/cover no-repeat}
.ph::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,15,28,.92),rgba(8,15,28,.6) 60%,rgba(8,15,28,.35)),linear-gradient(0deg,#0A1322 0%,rgba(10,19,34,0) 45%)}
.ph .w{position:relative;padding-top:86px;padding-bottom:64px}
.ph h1{font-size:clamp(54px,8vw,108px)}
.ph p{margin:16px 0 0;max-width:34em;font-size:20px;color:#DCE3EE}
/* les courses : fiches */
.fiche{display:grid;grid-template-columns:300px minmax(0,1fr);border-radius:22px;overflow:hidden;background:var(--nuit2);margin-bottom:22px;scroll-margin-top:96px}
.fiche .c{background:var(--c);color:var(--nuit);padding:28px 26px;display:flex;flex-direction:column}
.fiche .c .g{font:700 13px/1 var(--f);letter-spacing:.12em;text-transform:uppercase}
.fiche .c .km{font:800 150px/.8 var(--ft);margin:auto 0 0;padding-top:26px}
.fiche .c .km small{font:800 34px/1 var(--ft);margin-left:6px}
.fiche .b{padding:30px 32px 28px}
.fiche h2{font-size:clamp(36px,4vw,52px)}
.fiche .b>p{margin:12px 0 22px;color:#DCE3EE;max-width:36em}
.dl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--trait);border-radius:14px;overflow:hidden;margin:0 0 20px}
.dl div{background:var(--nuit2);padding:14px 16px}
.dl dt{font:600 12.5px/1.2 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--brume)}
.dl dd{margin:6px 0 0;font:800 27px/1.05 var(--ft)}
.dl dd small{display:block;font:500 14.5px/1.3 var(--f);color:var(--brume);margin-top:4px}
.fiche .ft{display:flex;align-items:center;gap:12px 18px;flex-wrap:wrap}
.fiche .ft a{font-weight:700}
.tbw{overflow-x:auto;border-radius:16px;box-shadow:inset 0 0 0 1px var(--trait)}
.tb{width:100%;border-collapse:collapse;font-size:16.5px;min-width:620px}
.tb th{text-align:left;font:600 12.5px/1.2 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--brume);padding:14px 16px;border-bottom:1px solid var(--trait)}
.tb td{padding:14px 16px;border-bottom:1px solid var(--trait);vertical-align:middle}
.tb tr:last-child td{border-bottom:0}
.tb td b{font:800 21px/1 var(--ft);text-transform:uppercase;letter-spacing:.02em}
.tb td i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:10px}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.box{background:var(--nuit2);border-radius:18px;padding:26px 26px 24px}
.sec.alt .box{background:var(--nuit)}
.box h3{font-size:28px;margin-bottom:12px}
.box p{margin:0 0 10px}
.box ul{margin:0;padding-left:20px}
.box li{margin-bottom:8px}
.box li::marker{color:var(--sauge)}
.conf{color:var(--lampe);font-weight:600}
.note{font-size:15px;color:var(--brume);margin:18px 0 0}
/* infos : inscriptions et dossards */
.insc{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:40px;align-items:start}
.lig{list-style:none;margin:0;padding:0;border-radius:18px;overflow:hidden;background:var(--trait);display:grid;gap:1px}
.lig li{background:var(--nuit2);padding:16px 20px;display:flex;align-items:center;gap:12px 16px;flex-wrap:wrap}
.sec.alt .lig li{background:var(--nuit)}
.lig i{width:12px;height:12px;border-radius:50%;flex:none}
.lig b{font:800 24px/1 var(--ft);text-transform:uppercase;flex:1;min-width:150px}
.lig b small{font:500 15px/1 var(--f);text-transform:none;color:var(--brume);margin-left:8px;white-space:nowrap}
.lig em{font-style:normal;color:var(--brume);font-size:15.5px}
.cta{background:var(--nuit3);border-radius:18px;padding:26px}
.cta h3{font-size:30px;margin-bottom:10px}
.cta p{margin:0 0 16px}
.cta .btn{width:100%}
.dos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.dos article{border-radius:18px;padding:26px;background:var(--nuit);box-shadow:inset 0 0 0 1px var(--trait)}
.dos .j{font:600 14px/1 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--sauge);margin:0 0 12px}
.dos .hh{font:800 clamp(38px,4.4vw,56px)/1 var(--ft);margin:0 0 10px}
.dos p{margin:0}
.dos .hh~p+p{color:var(--brume);font-size:16px;margin-top:6px}
.chk{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.chk div{border-radius:18px;padding:22px;background:var(--nuit2);border-left:4px solid var(--lampe)}
.chk b{display:block;font:800 26px/1.05 var(--ft);text-transform:uppercase;margin-bottom:8px}
.chk span{color:#DCE3EE;font-size:16.5px}
.vil{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}
.vil img{border-radius:20px;width:100%;aspect-ratio:4/3;object-fit:cover}
.vil figure{margin:0}
.vil figcaption{font-size:14px;color:var(--brume);margin-top:10px}
/* contact */
.ct{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:48px;align-items:start}
.carte{background:var(--creme);color:var(--nuit);border-radius:24px;padding:36px 34px}
.carte .k{font:700 13.5px/1 var(--f);letter-spacing:.14em;text-transform:uppercase;color:#2F6B4A;margin:0 0 14px}
.carte h2{font-size:clamp(34px,4vw,50px)}
.carte .ml{display:inline-block;font:800 clamp(24px,3.1vw,38px)/1.1 var(--ft);margin:18px 0 6px;word-break:break-word}
.carte p{margin:8px 0 0}
.carte .btn{background:var(--nuit);color:var(--creme);margin-top:22px}
.qr{display:grid;gap:12px}
.qr a{display:block;text-decoration:none;background:var(--nuit2);border-radius:16px;padding:18px 20px;transition:background .15s}
.qr a:hover{background:var(--nuit3)}
.qr b{display:block;font:700 19px/1.25 var(--f)}
.qr span{color:var(--brume);font-size:16px}
/* pied */
footer{background:#05090F;padding:64px 0 112px;font-size:16px;border-top:1px solid var(--trait)}
footer .w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}
footer h3{font:700 15px/1 var(--f);letter-spacing:.12em;color:var(--sauge);margin:0 0 14px}
footer p{margin:0 0 8px}
footer .small{font-size:13.5px;color:var(--brume);line-height:1.55}
@media(max-width:1020px){
 .fmts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .soir,.band .w,.insc,.vil,.ct{grid-template-columns:minmax(0,1fr);gap:34px}
 .soir figure{position:static}
 .soir figure img{aspect-ratio:16/9}
 .fiche{grid-template-columns:220px minmax(0,1fr)}
 .fiche .c .km{font-size:118px}
 .dl{grid-template-columns:repeat(2,minmax(0,1fr))}
 .chk{grid-template-columns:minmax(0,1fr)}
}
@media(max-width:760px){
 body{font-size:17px}
 .w{padding:0 18px}
 .top .w{flex-wrap:wrap;gap:8px 16px;min-height:0;padding-top:12px;padding-bottom:10px}
 .logo b{font-size:22px}
 .nav{margin:0 -18px;padding:0 18px;width:calc(100% + 36px);overflow-x:auto;scrollbar-width:none;gap:4px}
 .nav::-webkit-scrollbar{display:none}
 .nav a{font-size:15px;padding:9px 12px}
 .nav a span{display:none}
 .hero{background-position:64% 40%}
 .hero::before{background:linear-gradient(180deg,rgba(8,15,28,.62) 0%,rgba(8,15,28,.86) 60%,#0A1322 100%)}
 .hero .w{padding-top:56px;padding-bottom:56px;min-height:0}
 .hero .lead{font-size:18px}
 .acts .btn{flex:1;min-width:200px}
 .count{gap:14px}
 .count p{max-width:none;width:100%}
 .count span{min-width:74px}
 .count b{font-size:34px}
 .sec{padding:60px 0}
 .sh{margin-bottom:28px}
 .fmts{grid-template-columns:minmax(0,1fr)}
 .fmt .km{font-size:64px}
 .rail::before{left:95px}
 .rail li{grid-template-columns:78px 36px minmax(0,1fr)}
 .rail .t{font-size:25px}
 .band .w{padding-top:70px;padding-bottom:70px}
 .ph .w{padding-top:54px;padding-bottom:44px}
 .ph p{font-size:18px}
 .fiche{grid-template-columns:minmax(0,1fr)}
 .fiche .c{flex-direction:row;align-items:flex-end;justify-content:space-between;padding:20px 22px}
 .fiche .c .km{font-size:86px;margin:0;padding:0}
 .fiche .b{padding:24px 22px}
 .two,.dos{grid-template-columns:minmax(0,1fr)}
 .lig b small{display:block;margin:5px 0 0}
 .carte{padding:28px 22px}
 footer .w{grid-template-columns:minmax(0,1fr);gap:28px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

NAV = [('index.html', 'Accueil'), ('courses.html', 'Les courses'), ('infos.html', 'Infos<span> et inscriptions</span>'), ('contact.html', 'Contact')]

COUNT_JS = '''<script>
{
 const T=Date.parse('2027-02-06T18:00:00+01:00');
 const tick=()=>{let s=Math.max(0,Math.floor((T-Date.now())/1000));
  document.getElementById('cj').textContent=Math.floor(s/86400);
  document.getElementById('ch').textContent=Math.floor(s%86400/3600);
  document.getElementById('cm').textContent=Math.floor(s%3600/60)};
 tick();setInterval(tick,30000);
}
</script>'''


def pastille(v):
    return '<span class="pst%s">%s</span>' % (' ok' if v['ok'] else '', v['etat'])


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    return '''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>%(titre)s · Trail des Callunes 2027 : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700;800&display=swap">
<style>%(css)s%(chat_css)s</style></head><body>

<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Trail des Callunes. Ce n'est pas le site officiel.</span><a href="%(blog)s">Site actuel du trail</a></div>

<header class="top"><div class="w">
 <a class="logo" href="index.html"><b>Trail des <i>Callunes</i></b><small>Ban-de-Sapt · Vosges</small></a>
 <ul class="nav">%(nav)s</ul>
</div></header>
%(corps)s
<footer><div class="w">
 <div><h3>L'organisation</h3><p>Trail des Callunes, Ban-de-Sapt (Vosges)</p><p>Richard Garnier</p><p><a href="mailto:%(mail)s">%(mail)s</a></p></div>
 <div><h3>Liens officiels</h3><p><a href="%(sign)s">Inscriptions sur Le-Sportif.com</a></p><p><a href="%(ffa)s">Fiche du calendrier FFA</a></p><p><a href="%(blog)s">Blog actuel du trail</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le %(releve)s sur l'affiche 2027 publiée par le trail, la fiche du calendrier FFA et la page d'inscription Le-Sportif.com.</p>
 <p class="small">Photos, Wikimedia Commons : forêt et chemin enneigés à Ban-sur-Meurthe-Clefcy, Valentin F.R. et Jérémy Duquesne (CC0) ; ciel étoilé dans les Vosges, Nicoleon (CC BY-SA 4.0) ; Ban-de-Sapt en hiver, Jl staub (CC BY-SA 3.0).</p></div>
</div></footer>
%(chat_html)s
%(extra_js)s
%(chat_js)s
</body></html>
''' % dict(titre=titre, css=CSS, chat_css=chat_css, blog=BLOG, nav=nav, corps=corps, mail=MAIL, sign=SIGN, ffa=FFA,
           releve=RELEVE, chat_html=chat_html, extra_js=extra_js, chat_js=chat_js)


# ---------- accueil ----------
fmts = ''.join('''<a class="fmt" href="courses.html#%(id)s" style="--c:%(col)s">
 <span class="g">%(genre)s</span><h3>%(nm)s</h3>
 <span class="km">%(km)s<small>km</small></span>
 <ul><li><span>Départ</span>%(h)s</li><li><span>Dénivelé +</span>%(dp)s</li><li><span>Tarif</span>%(eur)s</li></ul>
 %(pst)s</a>
''' % dict(v, pst=pastille(v)) for v in F)

ACCUEIL = '''
<section class="hero"><div class="w">
 <p class="kick">Trail hivernal et nocturne · Ban-de-Sapt, Vosges</p>
 <h1>Trail des <span>Callunes</span></h1>
 <p class="date">Samedi 6 février 2027</p>
 <p class="lead">Trois trails à courir de nuit, à la frontale, et une randonnée de 10 km l'après-midi, au départ de Ban-de-Sapt.</p>
 <div class="acts"><a class="btn" href="courses.html">Voir les courses</a><a class="btn l" href="infos.html">Infos et inscriptions</a></div>
 <div class="count" aria-label="Temps restant avant le premier départ du soir">
  <p>Premier départ du soir, 18 h 00</p>
  <div><span><b id="cj">–</b>jours</span><span><b id="ch">–</b>heures</span><span><b id="cm">–</b>min</span></div>
 </div>
</div></section>

<div class="etat"><div class="w">
 <span class="pst">Trails complets</span>
 <p>Les trois trails affichent complet, avec une liste d'attente ouverte. La rando de 10 km reste ouverte.<small>État relevé le %(releve)s sur la page d'inscription.</small></p>
 <a class="btn l" href="infos.html#inscriptions">Voir les inscriptions</a>
</div></div>

<section class="sec"><div class="w">
 <div class="sh"><h2>Quatre formats</h2><p>Chaque format garde sa couleur, celle de l'affiche 2027. Les trois trails partent à la nuit tombée, la rando en début d'après-midi.</p></div>
 <div class="fmts">
%(fmts)s </div>
</div></section>

<section class="sec alt"><div class="w">
 <div class="sh"><h2>La soirée, heure par heure</h2><p>Du retrait des dossards au dernier départ : tout se joue en quelques heures, à Ban-de-Sapt.</p></div>
 <div class="soir">
  <figure><img src="chemin.jpg" alt="Un chemin forestier sous la neige, entre sapins et bouleaux givrés" width="1800" height="850"><figcaption>Un chemin forestier vosgien sous la neige.</figcaption></figure>
  <div style="--bg:var(--nuit2)">
   <p class="jour">Vendredi 5 février</p>
   <ul class="rail">
    <li><span class="t">16 h 30</span><span class="d"></span><span class="x"><b>Retrait des dossards, la veille</b><span>Chez Decathlon Saint-Dié, jusqu'à 19 h 00.</span></span></li>
   </ul>
   <p class="jour">Samedi 6 février</p>
   <ul class="rail">
    <li style="--c:#F2B955"><span class="t">13 h 00</span><span class="d"></span><span class="x"><b>Départ de la rando</b><span>10 km à marcher.</span></span></li>
    <li><span class="t">16 h 30</span><span class="d"></span><span class="x"><b>Retrait des dossards sur place</b><span>À la salle des fêtes de Ban-de-Sapt, jusqu'à 17 h 50 au plus tard.</span></span></li>
    <li style="--c:#8DB7EE"><span class="t">18 h 00</span><span class="d"></span><span class="x"><b>Départ de la Fort'iche</b><span>27 km · 999 m de dénivelé positif.</span></span></li>
    <li style="--c:#EE7FA6"><span class="t">18 h 30</span><span class="d"></span><span class="x"><b>Départ de la Callunette</b><span>15 km · 550 m de dénivelé positif.</span></span></li>
    <li style="--c:#A8CC97"><span class="t">18 h 35</span><span class="d"></span><span class="x"><b>Départ de la Ouf</b><span>7 km · 180 m de dénivelé positif.</span></span></li>
   </ul>
  </div>
 </div>
</div></section>

<section class="band"><div class="w">
 <h2>Tout se court <span>à la frontale</span></h2>
 <ul class="trio">
  <li><b>Lampe frontale obligatoire</b><span>Les épreuves se déroulent de nuit, sur un circuit fermé à toute circulation.</span></li>
  <li><b>PPS obligatoire</b><span>Le Parcours de Prévention Santé de la FFA, à faire en ligne avant de venir.</span></li>
  <li><b>Pièce d'identité au retrait</b><span>Elle est demandée pour récupérer son dossard.</span></li>
 </ul>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Une question ?</h2><p>L'assistant en bas à droite répond tout de suite. Pour le reste, l'organisation répond par mail.</p></div>
 <div class="acts"><a class="btn" href="contact.html">Contacter l'organisation</a><a class="btn l" href="infos.html">Lire les infos pratiques</a></div>
</div></section>
''' % dict(releve=RELEVE, fmts=fmts)

# ---------- les courses ----------
lignes = ''.join('<tr><td><i style="background:%(col)s"></i><b>%(nm)s</b></td><td>%(km)s km</td><td>%(dp)s</td><td>%(h)s</td><td>%(eur)s</td><td>%(pst)s</td></tr>'
                 % dict(v, pst=pastille(v)) for v in F)
fiches = ''.join('''<article class="fiche" id="%(id)s" style="--c:%(col)s">
 <div class="c"><span class="g">%(genre)s</span><span class="km">%(km)s<small>km</small></span></div>
 <div class="b">
  <h2>%(nm)s</h2>
  <p>%(txt)s</p>
  <dl class="dl">
   <div><dt>Départ</dt><dd>%(h)s<small>samedi 6 février</small></dd></div>
   <div><dt>Dénivelé +</dt><dd>%(dp)s</dd></div>
   <div><dt>Qui peut partir</dt><dd>%(agec)s<small>%(ages)s</small></dd></div>
   <div><dt>Tarif en ligne</dt><dd>%(eur)s<small>+ 2 € le jour J</small></dd></div>
  </dl>
  <div class="ft">%(pst)s<span>%(etat2)s</span><a href="infos.html#inscriptions">Inscriptions →</a></div>
 </div>
</article>
''' % dict(v, pst=pastille(v),
           agec=(v['age'].replace("Né(e)s en ", '').replace(' et avant', '') + ' et avant') if v['cat'] else 'À confirmer',
           ages=(v['cat'] + ' (année de naissance)') if v['cat'] else "Âge minimum non précisé") for v in F)

COURSES = '''
<section class="ph" style="background-image:url(nuit.jpg);background-position:center 36%%"><div class="w">
 <p class="kick">Samedi 6 février 2027 · Ban-de-Sapt</p>
 <h1>Les courses</h1>
 <p>Trois trails nocturnes de 7, 15 et 27 km, ouverts aux licenciés comme aux non-licenciés, et une rando de 10 km dans l'après-midi.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>En un coup d'œil</h2><p>Distances, dénivelés, horaires et tarifs de l'édition 2027.</p></div>
 <div class="tbw"><table class="tb">
  <tr><th>Format</th><th>Distance</th><th>Dénivelé +</th><th>Départ</th><th>Tarif</th><th>Inscriptions</th></tr>
  %(lignes)s
 </table></div>
 <p class="note">État des inscriptions relevé le %(releve)s. Majoration de 2 € pour une inscription le jour J, dans la limite des places restantes.</p>
</div></section>

<section class="sec alt"><div class="w">
 <div class="sh"><h2>Format par format</h2><p>Les départs sont donnés dans cet ordre le samedi soir ; la rando, elle, part à 13 h 00.</p></div>
%(fiches)s</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Sur les trois trails</h2><p>Ce qui est annoncé pour 2027, et ce qui reste à confirmer tant que le règlement de l'édition n'est pas publié.</p></div>
 <div class="two">
  <div class="box"><h3>Annoncé pour 2027</h3><ul>
   <li>Lampe frontale obligatoire.</li>
   <li>Épreuves de nuit, sur un circuit fermé à toute circulation.</li>
   <li>PPS obligatoire, pièce d'identité au retrait du dossard.</li>
   <li>Trails inscrits au calendrier de la FFA, niveau départemental.</li>
  </ul></div>
  <div class="box"><h3>À confirmer</h3><ul>
   <li><span class="conf">Matériel sur le 27 km.</span> En 2025, le règlement demandait un sifflet et une couverture de survie sur la grande distance.</li>
   <li><span class="conf">Ravitaillements.</span> En 2025 : course en autosuffisance, buffet à l'arrivée.</li>
   <li><span class="conf">Récompenses.</span> En 2025 : les trois premiers et les trois premières de chaque course.</li>
   <li><span class="conf">Parcours.</span> Les tracés 2027 ne sont pas encore publiés.</li>
  </ul></div>
 </div>
</div></section>
''' % dict(lignes=lignes, fiches=fiches, releve=RELEVE)

# ---------- infos pratiques et inscriptions ----------
etats = ''.join('<li><i style="background:%(col)s"></i><b>%(nm)s<small>%(km)s km · %(eur)s</small></b>%(pst)s<em>%(etat2)s</em></li>'
                % dict(v, pst=pastille(v)) for v in F)

INFOS = '''
<section class="ph" style="background-image:url(sapins.jpg);background-position:center 40%%"><div class="w">
 <p class="kick">Avant de venir</p>
 <h1>Infos pratiques et inscriptions</h1>
 <p>Où en sont les inscriptions, où et quand retirer son dossard, et ce qu'il faut avoir sur soi le soir de la course.</p>
</div></section>

<section class="sec" id="inscriptions"><div class="w">
 <div class="sh"><h2>Inscriptions</h2><p>Elles se font en ligne, sur Le-Sportif.com. État relevé le %(releve)s.</p></div>
 <div class="insc">
  <ul class="lig">%(etats)s</ul>
  <div class="cta">
   <h3>S'inscrire ou rejoindre la liste d'attente</h3>
   <p>Tout se passe sur la page de l'événement, chez Le-Sportif.com. Paiement par carte bancaire.</p>
   <a class="btn" href="%(sign)s">Ouvrir la page d'inscription</a>
   <p class="note">Majoration de 2 € pour une inscription le jour J, dans la limite des places restantes.</p>
  </div>
 </div>
</div></section>

<section class="sec alt"><div class="w">
 <div class="sh"><h2>Retrait des dossards</h2><p>Deux créneaux, la veille en ville ou le jour même au village. Pièce d'identité obligatoire.</p></div>
 <div class="dos">
  <article><p class="j">Vendredi 5 février 2027</p><p class="hh">16 h 30 – 19 h 00</p><p>Chez Decathlon Saint-Dié.</p><p>Pour arriver l'esprit libre le samedi.</p></article>
  <article><p class="j">Samedi 6 février 2027</p><p class="hh">16 h 30 – 17 h 50</p><p>À la salle des fêtes de Ban-de-Sapt.</p><p>17 h 50 au plus tard : le premier départ est donné à 18 h 00.</p></article>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>À avoir avec soi</h2><p>Trois choses annoncées comme obligatoires pour l'édition 2027.</p></div>
 <div class="chk">
  <div><b>Une pièce d'identité</b><span>À présenter pour retirer son dossard.</span></div>
  <div><b>Son PPS</b><span>Le Parcours de Prévention Santé de la FFA, à faire en ligne sur <a href="https://pps.athle.fr">pps.athle.fr</a>.</span></div>
  <div><b>Une lampe frontale</b><span>Les trois trails se courent de nuit.</span></div>
 </div>
</div></section>

<section class="sec alt"><div class="w">
 <div class="vil">
  <figure><img src="village.jpg" alt="La campagne de Ban-de-Sapt sous la neige, un arbre nu devant un ciel d'hiver doré" width="1600" height="1199"><figcaption>Ban-de-Sapt en hiver.</figcaption></figure>
  <div>
   <h2 style="font-size:clamp(40px,5vw,64px);margin-bottom:18px">Venir à Ban-de-Sapt</h2>
   <p>Le trail se court à Ban-de-Sapt (88210), dans les Vosges. Le samedi, le retrait des dossards se fait à la salle des fêtes du village.</p>
   <p>Pendant les épreuves, le circuit est fermé à toute circulation.</p>
   <p class="conf">À confirmer pour 2027 : stationnement, vestiaires et douches, ravitaillements, tracés des parcours.</p>
   <p class="note">Le règlement de l'édition 2027 n'est pas encore publié. En cas de doute, écrivez à l'organisation.</p>
   <div class="acts" style="margin-top:22px"><a class="btn l" href="contact.html">Poser une question</a></div>
  </div>
 </div>
</div></section>
''' % dict(releve=RELEVE, etats=etats, sign=SIGN)

# ---------- contact ----------
CONTACT = '''
<section class="ph" style="background-image:url(hero.jpg);background-position:60%% 40%%"><div class="w">
 <p class="kick">L'organisation</p>
 <h1>Contact</h1>
 <p>Une question sur votre inscription, votre dossard ou la soirée du 6 février ? L'organisation répond par mail.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="ct">
  <div class="carte">
   <p class="k">Écrire à l'organisation</p>
   <h2>Richard Garnier</h2>
   <a class="ml" href="mailto:%(mail)s">%(mail)s</a>
   <p>Trail des Callunes, Ban-de-Sapt (Vosges).</p>
   <a class="btn" href="mailto:%(mail)s?subject=Trail%%20des%%20Callunes%%202027">Envoyer un mail</a>
  </div>
  <div>
   <p class="jour">La réponse est peut-être déjà là</p>
   <div class="qr">
    <a href="infos.html#inscriptions"><b>Reste-t-il des places ?</b><span>L'état des inscriptions, format par format.</span></a>
    <a href="infos.html"><b>Où et quand retirer mon dossard ?</b><span>Vendredi à Saint-Dié ou samedi à Ban-de-Sapt.</span></a>
    <a href="courses.html"><b>Quelle distance choisir ?</b><span>Les quatre formats, avec horaires et tarifs.</span></a>
   </div>
  </div>
 </div>
</div></section>

<section class="sec alt"><div class="w">
 <div class="sh"><h2>Les pages officielles</h2><p>Pour s'inscrire, vérifier la fiche de la compétition ou retrouver les résultats des éditions passées.</p></div>
 <div class="two">
  <div class="box"><h3>Inscriptions</h3><p>La page de l'événement sur Le-Sportif.com, avec le formulaire et la liste d'attente.</p><p><a href="%(sign)s">Ouvrir Le-Sportif.com →</a></p></div>
  <div class="box"><h3>Calendrier FFA</h3><p>La fiche de la compétition sur le site de la Fédération Française d'Athlétisme.</p><p><a href="%(ffa)s">Ouvrir la fiche FFA →</a></p></div>
 </div>
 <p class="note">Les annonces et les résultats des éditions précédentes sont publiés sur le <a href="%(blog)s">blog actuel du trail</a>.</p>
</div></section>
''' % dict(mail=MAIL, sign=SIGN, ffa=FFA, blog=BLOG)

PAGES = [('index.html', 'Accueil', ACCUEIL, COUNT_JS), ('courses.html', 'Les courses', COURSES, ''),
         ('infos.html', 'Infos pratiques et inscriptions', INFOS, ''), ('contact.html', 'Contact', CONTACT, '')]
os.makedirs(DIR, exist_ok=True)
for fichier, titre, corps, js in PAGES:
    out = page(fichier, titre, corps, js)
    open(os.path.join(DIR, fichier), 'w', encoding='utf-8').write(out)
    print(os.path.join(DIR, fichier), len(out))
