"""Maquette Trail du Porteur d'Eau (Coureurs d'Extrême, Thorigné-Fouillard) : édition du dimanche 6 décembre 2026.
Mise en page propre : bordeaux et jaune des panneaux de l'affiche du trail (jaune du logo du club) sur fond crème, titres en Bitter.
La page suit la matinée : quatre départs échelonnés de 8 h 00 à 10 h 00, puis les fiches, le week-end et l'arrivée.
Elle reste juste après la course : la ligne d'état du haut de page bascule seule, et l'édition 2027 est « à confirmer ».
Photos : hero.jpg, foret.jpg, sentier.jpg (forêt de Rennes, Wikimedia Commons). Si un fichier manque, un fond bordeaux le remplace.
Usage : python3 _gabarit/sites/trail_porteur_deau.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'trail-porteur-deau', 'index.html')
SITE = 'https://www.coureursdextreme.fr/trail-du-porteur-d-eau.php'
KLIK = 'https://www.klikego.com/inscription/trail-du-porteur-deau-2026/course-a-pied-running/1380671358520-19'
KLIK25 = 'https://www.klikego.com/event/1380671358520-18'
FORM = 'https://www.coureursdextreme.fr/contact.php'
ADH = 'https://www.coureursdextreme.fr/l-adhesion.php'
ENTR = 'https://www.coureursdextreme.fr/les-entrainements.php'
FB = 'https://www.facebook.com/TrailPorteurdEau/'
IG = 'https://www.instagram.com/coureursdextreme/'
STRAVA = 'https://www.strava.com/clubs/127640'
MAIL = 'coureursdextreme@laposte.net'
# Ligne de crédit des photos, affichée dans le pied de page.
CREDIT = 'Photos de la forêt de Rennes : Sylenius, Wikimedia Commons, licence CC BY-SA 3.0, recadrées.'

# Relevé le 5 décembre 2026 sur la page Klikego de l'édition 2026 (épreuves, horaires, tarifs, ravitaillements).
C = [
    dict(id='c37', km=37, nm='Trail long', h='8 h 00', rav=3, prix=[('Solo', '22 €')],
         txt='Le plus long tour en forêt, et le premier à partir.'),
    dict(id='c27', km=27, nm='Trail court', h='8 h 30', rav=2, prix=[('Solo', '18 €'), ('Duo « Elle en double »', '20 €')],
         txt='En solo, ou à deux en duo féminin, « Elle en double ».'),
    dict(id='c18', km=18, nm='Trail découverte', h='9 h 15', rav=1, prix=[('Solo', '15 €')],
         txt='Pour un premier trail en forêt.'),
    dict(id='c10', km=10, nm='Course nature', h='10 h 00', rav=0, prix=[('Solo', '11 €'), ('Duo « Elle & Lui »', '14 €')],
         txt='En solo, ou en équipe mixte de deux, « Elle & Lui ». Course en autonomie.'),
]

chat_css, chat_html, chat_js = block(dict(
    acc='#A61236', acc1='#C8364E', acc2='#601228', ink='#25141A', bg='#F8F1EA', rgb='166,18,54',
    ini='TPE', font="'Fira Sans',system-ui,sans-serif", bottom=24,
    tz="Une question sur le trail ?", small='Dimanche 6 décembre 2026', title="Trail du Porteur d'Eau",
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail du Porteur d'Eau</strong>.</p><p>Les quatre courses, les horaires, le retrait des dossards, les ravitaillements… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question aux bénévoles du club. En attendant, vous pouvez écrire à coureursdextreme@laposte.net.",
    Q=[["🍂 Les courses", "Quelles sont les courses ?"], ["⏱️ Horaires", "À quelle heure sont les départs ?"], ["🎽 Dossards", "Où retirer mon dossard ?"],
       ["💧 Ravitaillements", "Y a-t-il des ravitaillements ?"], ["💶 Tarifs", "Quels sont les tarifs ?"], ["📍 Départ", "Où est le départ ?"]],
    R=[
        [['2027', 'prochaine', 'an prochain', 'annee prochaine'], "La date de l'édition 2027 n'est pas encore annoncée : elle est à confirmer. Pour l'édition 2026, les inscriptions avaient ouvert le vendredi 2 octobre à 18 h 00 sur Klikego."],
        [['resultat', 'classement', 'chrono'], "Les résultats sont publiés sur Klikego, à la page de l'édition. Breizh Chrono, partenaire de la course, assure le chronométrage. En 2025, 1 107 coureurs avaient passé la ligne d'arrivée."],
        [['benevole', 'aider'], "En 2025, 75 bénévoles ont fait tourner la course. Pour proposer votre aide, écrivez au club : coureursdextreme@laposte.net."],
        [['retrait', 'dossard'], "Retrait des dossards le samedi 5 décembre de 14 h 30 à 19 h 30 chez Decathlon Rennes Betton (Village La Forme), ou le dimanche sur le site de départ à partir de 7 h 00."],
        [['ravit', 'gobelet', 'boire', 'manger', 'galette', 'vin chaud', 'repas'], "Sur le parcours : 3 ravitaillements pour le 37 km, 2 pour le 27 km, 1 pour le 18 km, aucun pour le 10 km qui se court en autonomie. Il n'y a pas de gobelet aux ravitaillements : apportez le vôtre. À l'arrivée, ravitaillement complet pour tout le monde, avec galette-saucisse et vin chaud offerts à tous les participants."],
        [['participant', 'arrivant', 'combien de coureurs', 'combien de monde', 'finisher'], "En 2025, 1 107 coureurs ont passé la ligne d'arrivée, encadrés par 75 bénévoles."],
        [['duo', 'equipe', 'binome', 'a deux', 'elle et lui', 'elle & lui', 'elle en double'], "Deux formules en duo : « Elle & Lui », le 10 km en équipe mixte de deux coureurs (14 €), et « Elle en double », le 27 km en duo féminin (20 €). Le fonctionnement des duos est précisé dans le règlement, sur la page Klikego de la course."],
        [['tarif', 'prix', 'cout', 'combien', '€', 'euro'], "10 km en solo : 11 € · 10 km en duo mixte : 14 € · 18 km : 15 € · 27 km : 18 € · 27 km en duo féminin : 20 € · 37 km : 22 €."],
        [['inscri', 'klikego', 'complet'], "Les inscriptions se faisaient en ligne sur Klikego. Elles sont closes depuis le vendredi 4 décembre à minuit. Elles avaient ouvert le vendredi 2 octobre à 18 h 00."],
        [['douche', 'vestiaire', 'consigne', 'sac', 'toilette', 'sanitaire'], "À la salle des Blanchets : quelques vestiaires, sanitaires et douches, en nombre réduit, et une consigne pour les sacs."],
        [['adresse', 'blanchets', 'salle', 'jutauderie', 'parking', 'garer', 'stationn', 'velo', 'covoit', 'venir', 'acces', 'ou est', 'ou se', 'ou a lieu', "c'est ou"], "Le départ est donné à la salle des Blanchets, route de la Jutauderie, 35235 Thorigné-Fouillard. Un stationnement vélo est prévu sur place, et l'organisation encourage le covoiturage et les mobilités douces. Le stationnement des voitures n'est pas détaillé sur la page de la course."],
        [['parcours', 'terrain', 'foret', 'boue', 'gras', 'gliss', 'chaussure', 'trace', 'gpx', 'denivele', 'balis'], "Les parcours sont roulants et entièrement en forêt de Rennes : tracés VTT, allées cavalières et sentiers du GR. En décembre, les sols sont souvent gras et glissants. Les dénivelés et les traces ne sont pas publiés sur la page de la course."],
        [['quelles courses', 'les courses', 'format', 'distance', 'epreuve'], "Quatre courses le dimanche 6 décembre 2026 : trail long 37 km (8 h 00), trail court 27 km (8 h 30, solo ou duo féminin), trail découverte 18 km (9 h 15) et course nature 10 km (10 h 00, solo ou duo mixte)."],
        [['37', 'trail long'], "Trail long 37 km : départ à 8 h 00, 3 ravitaillements sur le parcours, 22 €."],
        [['27', 'trail court'], "Trail court 27 km : départ à 8 h 30, 2 ravitaillements sur le parcours. 18 € en solo, 20 € en duo féminin."],
        [['18', 'decouverte'], "Trail découverte 18 km : départ à 9 h 15, 1 ravitaillement sur le parcours, 15 €."],
        [['10 km', '10km', '10 k', 'le 10', 'nature', 'dix km'], "Course nature 10 km : départ à 10 h 00, en autonomie (pas de ravitaillement sur le parcours). 11 € en solo, 14 € en équipe mixte de deux."],
        [['heure', 'horaire', 'depart', 'quand', 'date', 'programme'], "Dimanche 6 décembre 2026, à la salle des Blanchets : 37 km à 8 h 00, 27 km à 8 h 30, 18 km à 9 h 15 et 10 km à 10 h 00. Retrait des dossards sur place à partir de 7 h 00."],
        [['certificat', 'pps', 'licence', 'medical', 'quel age', 'age min', 'mineur', 'enfant', 'reglement'], "Les conditions de participation (âge, licence ou justificatif médical) sont dans le règlement 2026, à télécharger sur la page Klikego de la course."],
        [['photo'], "Les photos de l'édition 2025, dont celles d'Alexandre (Tame The World), sont en lien sur le site des Coureurs d'Extrême."],
        [['partenaire', 'sponsor'], "La course est soutenue par la ville de Thorigné-Fouillard. Les partenaires cités par le club : Trail Runner Foundation, l'Office national des forêts, Breizh Chrono, La Douceur des Fleurs, Céramique Sandrine Hamel, Boulangerie Kergourlay, Vergers la Réauté, Blot Immobilier et Le Carafon."],
        [['club', 'adher', 'entrainement', 'association', "coureurs d'extreme"], "Le trail est organisé par les Coureurs d'Extrême, club de course à pied de Thorigné-Fouillard affilié à la FFA. Entraînements le mardi et le jeudi à 18 h 30 à Cesson-Sévigné, renforcement le mercredi soir à Thorigné-Fouillard, sortie longue le week-end à 9 h 00. Les adhésions 2026-2027 sont ouvertes."],
        [['telephone', 'appeler', 'numero'], "Le club n'affiche pas de numéro de téléphone. Le plus simple est d'écrire à coureursdextreme@laposte.net ou de passer par le formulaire de contact du site."],
        [['contact', 'mail', 'joindre', 'ecrire', 'organisateur'], "Vous pouvez écrire au club à coureursdextreme@laposte.net, ou passer par le formulaire de contact du site. Pour une question d'inscription, Yolande, Jean-Pierre ou Tony répondent via le formulaire de la page Klikego."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail du Porteur d'Eau."],
    ]))

CSS = r'''
:root{color-scheme:light;--vin:#5A0F26;--vin2:#3B0817;--carmin:#A61236;--creme:#F8F1EA;--papier:#FFFCF8;--jaune:#F3B02C;--encre:#25141A;--gris:#6A575C;--ligne:rgba(37,20,26,.16);
 --f:'Fira Sans',system-ui,sans-serif;--ft:'Bitter',Georgia,serif;
 --troncs:repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 10px,transparent 10px 58px,rgba(0,0,0,.1) 58px 66px,transparent 66px 150px,rgba(255,255,255,.03) 150px 154px,transparent 154px 210px)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--creme);color:var(--encre);font:17px/1.6 var(--f)}
a{color:inherit}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--jaune);outline-offset:3px}
.w{max-width:1180px;margin:0 auto;padding:0 32px}
h1,h2,h3{font-family:var(--ft);font-weight:800;line-height:1.05;margin:0;letter-spacing:-.01em}
h2{font-size:clamp(34px,4.2vw,54px)}
h3{font-size:23px;line-height:1.2}
p{margin:0 0 .8em}
.maq{background:var(--encre);color:#fff;font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--jaune)}
/* en-tête */
.top{background:var(--papier);border-bottom:1px solid var(--ligne)}
.top .w{display:flex;align-items:center;gap:28px;padding-top:16px;padding-bottom:16px}
.wm{font:800 21px/1.1 var(--ft);text-decoration:none;color:var(--vin)}
.wm small{display:block;font:500 13.5px/1.3 var(--f);color:var(--gris);margin-top:3px}
.top nav{margin-left:auto}
.top ul{list-style:none;margin:0;padding:0;display:flex;gap:26px}
.top ul a{text-decoration:none;font-weight:500;font-size:16px}
.top ul a:hover{color:var(--carmin);text-decoration:underline;text-underline-offset:5px}
/* photos : la photo recouvre le fond ; tant que le fichier manque, le vert reste visible */
.ph{background-color:var(--vin);background-image:var(--img),var(--troncs),linear-gradient(170deg,#8E1B3C 0%,#6A122C 45%,#4A0C1F 100%);background-size:cover,auto,cover;background-position:var(--pos,center),0 0,center;background-repeat:no-repeat,repeat,no-repeat}
/* haut de page */
.hero{background:var(--vin);color:#fff}
.hero .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:520px}
.hero .ph{--pos:center 62%}
.hero .t{padding:48px 56px 48px max(32px,calc((100vw - 1180px)/2 + 32px));display:flex;flex-direction:column;justify-content:center}
.hero h1{font-size:clamp(42px,5.3vw,70px);line-height:1}
.nb{white-space:nowrap}
.hero .date{font:600 clamp(21px,2.1vw,27px)/1.25 var(--ft);color:var(--jaune);margin:22px 0 0}
.hero .lead{font-size:18.5px;max-width:30em;margin:16px 0 0;color:rgba(255,255,255,.9)}
.etat{margin:26px 0 0;padding:12px 16px;border-left:4px solid var(--jaune);background:rgba(255,255,255,.07);font-size:16.5px;max-width:30em}
.etat b{font-weight:600}
.row{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 22px;background:var(--jaune);color:var(--encre);text-decoration:none;font:600 16px/1.1 var(--f);border-radius:6px}
.btn:hover{background:#F7C355}
.btn.l{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.6)}
.btn.l:hover{background:rgba(255,255,255,.1)}
.btn.v{background:var(--vin);color:#fff}
.btn.v:hover{background:var(--carmin)}
/* les quatre départs de la matinée */
.matin{background:var(--papier);border-bottom:1px solid var(--ligne)}
.matin ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.matin li{border-left:1px solid var(--ligne)}
.matin li:first-child{border-left:0}
.matin a{display:block;height:100%;padding:22px 22px 20px;text-decoration:none}
.matin li:first-child a{padding-left:0}
.matin a:hover{background:rgba(166,18,54,.06)}
.matin time{display:block;font:800 clamp(30px,3.4vw,46px)/1 var(--ft);color:var(--vin)}
.matin span{display:block;margin-top:8px;font-weight:600;font-size:17px}
.matin small{display:block;font-size:14.5px;color:var(--gris)}
/* sections */
.sec{padding:88px 0}
.sec>.w>.lead{max-width:40em;font-size:18.5px;color:var(--gris);margin:14px 0 40px}
/* fiches des courses */
.courses{border-top:3px solid var(--vin)}
.c{display:grid;grid-template-columns:170px minmax(0,1.4fr) minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:start;padding:28px 0;border-bottom:1px solid var(--ligne);scroll-margin-top:20px}
.c .km{display:inline-block;font:800 44px/1 var(--ft);color:var(--encre);background:var(--jaune);padding:9px 34px 10px 14px;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%)}
.c .km small{font:700 19px/1 var(--ft);margin-left:5px}
.c .dep{display:block}
.c .dep{margin-top:10px;font-weight:600;color:var(--carmin)}
.c h3{font-size:27px}
.c p{margin:6px 0 0;color:var(--gris)}
.c dt{font-size:14.5px;color:var(--gris);margin-bottom:6px}
.c dl,.c dd{margin:0}
.gouttes{display:flex;gap:5px;margin-bottom:6px}
.gouttes svg{width:20px;height:26px;fill:#4E9AA6}
.gouttes svg.n{fill:none;stroke:rgba(37,20,26,.3);stroke-width:1.6}
.c .rav dd{font-weight:500}
.prix{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 16px;font-size:17px}
.prix b{font:700 20px/1.3 var(--ft)}
.note{font-size:15px;color:var(--gris);margin:22px 0 0;max-width:62em}
.note a{color:var(--carmin);font-weight:600}
/* bandeau forêt */
.band{position:relative;min-height:460px;display:flex;align-items:flex-end;color:#fff;--pos:center}
.band::before{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(28,8,14,.86) 0,rgba(28,8,14,.35) 55%,rgba(28,8,14,0) 85%)}
.band .w{position:relative;width:100%;padding-top:120px;padding-bottom:44px}
.band p{font:600 clamp(23px,2.7vw,34px)/1.25 var(--ft);max-width:24em;margin:0}
.band small{display:block;margin-top:12px;font:400 16.5px/1.5 var(--f);color:rgba(255,255,255,.88);max-width:36em}
/* le week-end */
.we{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px}
.we>div{border-top:3px solid var(--vin);padding-top:18px}
.we .j{font-size:15px;color:var(--carmin);font-weight:600;margin:0 0 4px}
.we ul{list-style:none;margin:14px 0 0;padding:0}
.we li{padding:10px 0;border-top:1px solid var(--ligne)}
.we li b{font-weight:600}
/* gobelet */
.eau{background:var(--vin);color:#fff}
.eau .g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:0;align-items:stretch}
.eau .ph{min-height:460px;--pos:50% 60%}
.eau .t{padding:80px max(32px,calc((100vw - 1180px)/2 + 32px)) 80px 64px}
.eau p{color:rgba(255,255,255,.88);max-width:33em}
.eau h2{margin-bottom:18px}
.eau ul{list-style:none;margin:26px 0 0;padding:0;max-width:34em}
.eau li{padding:13px 0;border-top:1px solid rgba(255,255,255,.18)}
.eau li b{color:var(--jaune);font-weight:600}
/* éditions */
.ed{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:64px;align-items:end}
.chif{display:flex;gap:44px;margin:22px 0 22px}
.chif b{display:block;font:800 52px/1 var(--ft);color:var(--vin)}
.chif span{font-size:15.5px;color:var(--gris)}
.suite{padding:26px 28px;background:var(--papier);border-left:5px solid var(--jaune)}
.suite h3{margin-bottom:10px}
.suite p{margin:0 0 .7em}
.suite p:last-child{margin:0}
.s{color:var(--carmin);font-weight:600;text-underline-offset:4px}
/* club */
.club{background:var(--papier);border-top:1px solid var(--ligne);border-bottom:1px solid var(--ligne)}
.club .g{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:64px}
.club p{max-width:34em}
.sem{list-style:none;margin:0;padding:0;border-top:3px solid var(--vin)}
.sem li{display:grid;grid-template-columns:150px minmax(0,1fr);gap:16px;padding:14px 0;border-bottom:1px solid var(--ligne)}
.sem b{font:700 18px/1.3 var(--ft)}
.sem span{color:var(--gris)}
/* partenaires */
.parts{list-style:none;margin:0;padding:0;columns:3;column-gap:36px}
.parts li{padding:11px 0;border-bottom:1px solid var(--ligne);break-inside:avoid;font-weight:500}
.parts small{display:block;color:var(--gris);font-weight:400;font-size:14.5px}
/* pied de page */
footer{background:var(--vin2);color:rgba(255,255,255,.86);padding:60px 0 110px;font-size:16px}
footer .w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:44px}
footer h3{color:#fff;font-size:19px;margin-bottom:12px}
footer p{margin:0 0 8px}
footer a{color:#fff;text-underline-offset:4px}
footer .small{font-size:14.5px;color:rgba(255,255,255,.7)}
@media(max-width:980px){
 .hero .g{grid-template-columns:minmax(0,1fr)}
 .hero .ph{min-height:260px}
 .hero .t{padding:40px 32px 44px}
 .c{grid-template-columns:170px minmax(0,1fr) minmax(0,1fr)}
 .c .tar{grid-column:2/-1}
 .we{grid-template-columns:minmax(0,1fr);gap:30px}
 .eau .g{grid-template-columns:minmax(0,1fr)}
 .eau .ph{min-height:280px}
 .eau .t{padding:56px 32px}
 .ed,.club .g{grid-template-columns:minmax(0,1fr);gap:36px}
 .parts{columns:2}
 footer .w{grid-template-columns:minmax(0,1fr);gap:30px}
}
@media(max-width:700px){
 body{font-size:16.5px}
 .w{padding:0 20px}
 .maq{font-size:12px;padding:6px 12px}
 .top .w{flex-direction:column;align-items:flex-start;gap:10px;padding-top:14px;padding-bottom:12px}
 .top nav{margin:0}
 .top ul{gap:20px}
 .top ul a{font-size:15.5px}
 .hero .ph{min-height:210px}
 .hero .t{padding:24px 20px 32px}
 .hero .date{margin-top:16px}
 .etat{margin-top:18px}
 .row{margin-top:18px;gap:10px}
 .row .btn{min-height:48px;padding:0 16px;font-size:15.5px}
 .hero .lead{font-size:17.5px}
 .matin ol{grid-template-columns:repeat(2,minmax(0,1fr))}
 .matin li{border-left:0;border-top:1px solid var(--ligne)}
 .matin li:nth-child(-n+2){border-top:0}
 .matin li:nth-child(even){border-left:1px solid var(--ligne)}
 .matin a,.matin li:first-child a{padding:16px 14px 14px 0}
 .matin li:nth-child(even) a{padding-left:16px}
 .sec{padding:60px 0}
 .sec>.w>.lead{font-size:17.5px;margin-bottom:28px}
 .c{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px 20px;padding:24px 0}
 .c .tete{grid-column:1/-1;display:flex;align-items:center;gap:14px}
 .c .km{font-size:38px}
 .c .dep{margin:0}
 .c .txt{grid-column:1/-1}
 .c .tar{grid-column:auto}
 .band{min-height:380px}
 .band .w{padding-bottom:32px}
 .eau .t{padding:44px 20px 48px}
 .chif{gap:28px}
 .chif b{font-size:44px}
 .sem li{grid-template-columns:104px minmax(0,1fr)}
 .parts{columns:1}
 footer{padding:44px 0 110px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

GOUTTE = '<svg viewBox="0 0 20 26" class="%s" aria-hidden="true"><path d="M10 1.5C7 6.8 2.5 11.3 2.5 16.3a7.5 7.5 0 0015 0C17.5 11.3 13 6.8 10 1.5z"/></svg>'
RAV = {0: 'Aucun : course en autonomie', 1: '1 ravitaillement', 2: '2 ravitaillements', 3: '3 ravitaillements'}

matin = ''.join(
    f'''<li><a href="#{c['id']}"><time>{c['h']}</time><span>{c['nm']} {c['km']} km</span><small>{RAV[c['rav']] if c['rav'] else 'En autonomie'}</small></a></li>'''
    for c in C)

courses = ''
for c in C:
    gouttes = ''.join(GOUTTE % ('' if i < c['rav'] else 'n') for i in range(3))
    prix = ''.join(f'<span>{k}</span><b>{v}</b>'.replace('&', '&amp;') for k, v in c['prix'])
    courses += f'''<article class="c" id="{c['id']}">
 <div class="tete"><div class="km">{c['km']}<small>km</small></div><span class="dep">Départ à {c['h']}</span></div>
 <div class="txt"><h3>{c['nm']}</h3><p>{c['txt'].replace('&', '&amp;')}</p></div>
 <dl class="rav"><dt>Ravitaillements sur le parcours</dt><dd><div class="gouttes">{gouttes}</div>{RAV[c['rav']]}</dd></dl>
 <dl class="tar"><dt>Tarif 2026</dt><dd class="prix">{prix}</dd></dl>
</article>
'''

PARTS = [('Ville de Thorigné-Fouillard', 'Soutien de la course'), ('Trail Runner Foundation', 'Label auquel adhère la course'), ('Office national des forêts', ''), ('Breizh Chrono', 'Chronométrage'),
         ('La Douceur des Fleurs', ''), ('Céramique Sandrine Hamel', ''), ('Boulangerie Kergourlay', ''), ('Vergers la Réauté', ''),
         ('Blot Immobilier', ''), ('Le Carafon', '')]
parts = ''.join('<li>%s%s</li>' % (n, ('<small>%s</small>' % d) if d else '') for n, d in PARTS)
credit = ('<p class="small">%s</p>' % CREDIT) if CREDIT else ''

PAGE = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Trail du Porteur d'Eau 2026 : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bitter:wght@600;700;800&family=Fira+Sans:wght@400;500;600&display=swap">
<style>{CSS}{chat_css}</style></head><body>

<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Trail du Porteur d'Eau. Ce n'est pas le site officiel.</span><a href="{SITE}">Site officiel</a></div>

<header class="top" id="haut"><div class="w">
 <a class="wm" href="#haut">Trail du Porteur d'Eau<small>Coureurs d'Extrême, Thorigné-Fouillard</small></a>
 <nav aria-label="Navigation principale"><ul><li><a href="#courses">Courses</a></li><li><a href="#pratique">Pratique</a></li><li><a href="#club">Le club</a></li><li><a href="#contact">Contact</a></li></ul></nav>
</div></header>

<main>
<section class="hero"><div class="g">
 <div class="t">
  <h1>Trail du<br><span class="nb">Porteur d'Eau</span></h1>
  <p class="date">Dimanche 6 décembre 2026, à <span class="nb">Thorigné-Fouillard</span></p>
  <p class="lead">Quatre courses de 10 à 37 km, entièrement en forêt de Rennes. Départ de la salle des Blanchets.</p>
  <p class="etat" id="etat">Premier départ à <b>8 h 00</b>. Inscriptions closes depuis le vendredi 4 décembre.</p>
  <div class="row"><a class="btn" href="#courses">Voir les courses</a><a class="btn l" href="#pratique">Retirer son dossard</a></div>
 </div>
 <div class="ph" style="--img:url(hero.jpg)" role="img" aria-label="Une allée de la forêt de Rennes en décembre : arbres nus et tapis de feuilles rousses"></div>
</div></section>

<nav class="matin" aria-label="Les quatre départs du dimanche matin"><div class="w"><ol>{matin}</ol></div></nav>

<section class="sec" id="courses"><div class="w">
 <h2>Quatre courses, un même départ</h2>
 <p class="lead">Toutes partent de la salle des Blanchets, de la plus longue à la plus courte. Plus la distance est grande, plus il y a de ravitaillements sur le parcours.</p>
 <div class="courses">
{courses} </div>
 <p class="note">Épreuves, horaires et tarifs de l'édition 2026, relevés sur Klikego. Les inscriptions sont closes depuis le vendredi 4 décembre à minuit. Le règlement et les conditions de participation sont sur <a href="{KLIK}">la page Klikego de la course</a>.</p>
</div></section>

<div class="band ph" style="--img:url(foret.jpg)" role="img" aria-label="Un chemin couvert de feuilles sous les arbres de la forêt de Rennes"><div class="w">
 <p>Des parcours roulants, sur les tracés VTT, les allées cavalières et les sentiers du GR.</p>
 <small>En décembre, les sols sont souvent gras et glissants. La forêt de Rennes couvre près de 3 000 hectares de hêtres, de chênes et de pins, gérés par l'Office national des forêts.</small>
</div></div>

<section class="sec" id="pratique"><div class="w">
 <h2>Le week-end de la course</h2>
 <p class="lead">Le dossard se retire la veille à Betton ou le matin même sur place. Tout le reste se passe à la salle des Blanchets, route de la Jutauderie.</p>
 <div class="we">
  <div><p class="j">Samedi 5 décembre 2026</p><h3>Retrait des dossards</h3>
   <ul><li><b>De 14 h 30 à 19 h 30</b></li><li>Chez Decathlon Rennes Betton, au Village La Forme</li></ul></div>
  <div><p class="j">Dimanche 6 décembre 2026</p><h3>Le matin, sur place</h3>
   <ul><li><b>Dès 7 h 00</b> : retrait des dossards sur le site de départ</li><li><b>8 h 00, 8 h 30, 9 h 15, 10 h 00</b> : les quatre départs</li><li>Consigne pour les sacs, stationnement vélo</li></ul></div>
  <div><p class="j">Dimanche, après la ligne</p><h3>À l'arrivée</h3>
   <ul><li>Ravitaillement complet pour tout le monde</li><li><b>Galette-saucisse et vin chaud</b> offerts à tous les participants</li><li>Quelques vestiaires, sanitaires et douches, en nombre réduit</li></ul></div>
 </div>
</div></section>

<section class="eau" id="gobelet"><div class="g">
 <div class="ph" style="--img:url(sentier.jpg)" role="img" aria-label="Un sentier étroit entre les herbes et les jeunes pins, en forêt de Rennes"></div>
 <div class="t">
  <h2>Venez avec votre gobelet</h2>
  <p>Il n'y a pas de gobelet aux ravitaillements du parcours : chacun apporte le sien. La course adhère au label Trail Runner Foundation.</p>
  <ul>
   <li><b>Covoiturage et mobilités douces</b> : l'organisation les encourage pour venir à la salle des Blanchets.</li>
   <li><b>À vélo</b> : un espace de stationnement est prévu sur place.</li>
   <li><b>En forêt domaniale</b> : les parcours restent sur les tracés VTT, les allées cavalières et les sentiers du GR.</li>
  </ul>
 </div>
</div></section>

<section class="sec" id="editions"><div class="w ed">
 <div>
  <h2>L'édition précédente</h2>
  <div class="chif"><div><b>1 107</b><span>coureurs à l'arrivée</span></div><div><b>75</b><span>bénévoles</span></div></div>
  <p>C'était le dimanche 7 décembre 2025. Les résultats sont sur Klikego, et les photos de la course, dont celles d'Alexandre (Tame The World), sont en lien sur le site du club.</p>
  <p style="margin:0"><a class="s" href="{KLIK25}">Édition 2025 sur Klikego</a> &nbsp; <a class="s" href="{SITE}">Photos sur le site du club</a></p>
 </div>
 <div class="suite"><h3>Édition 2027 : date à confirmer</h3><p>Pour 2026, les inscriptions avaient ouvert le vendredi 2 octobre à 18 h 00, sur Klikego.</p><p><a class="s" href="{FB}">La page Facebook du trail</a></p></div>
</div></section>

<section class="sec club" id="club"><div class="w g">
 <div>
  <h2>Les Coureurs d'Extrême</h2>
  <p style="margin-top:18px">Le trail est organisé par les Coureurs d'Extrême, club de course à pied de Thorigné-Fouillard, affilié à la Fédération française d'athlétisme. Les séances du mardi et du jeudi sont encadrées par des entraîneurs FFA.</p>
  <p>Les adhésions pour la saison 2026-2027 sont ouvertes.</p>
  <div class="row"><a class="btn v" href="{ADH}">Adhérer au club</a></div>
 </div>
 <div>
  <ul class="sem">
   <li><b>Mardi, jeudi</b><span>18 h 30, course à pied autour des plans d'eau, rue du Réage à Cesson-Sévigné</span></li>
   <li><b>Mercredi</b><span>19 h 45 à 21 h 15, renforcement musculaire au complexe sportif des Longrais, à Thorigné-Fouillard</span></li>
   <li><b>Week-end</b><span>9 h 00, sortie longue, lieu annoncé dans la semaine</span></li>
  </ul>
  <p class="note"><a href="{ENTR}">Le détail des entraînements</a></p>
 </div>
</div></section>

<section class="sec" id="partenaires"><div class="w">
 <h2>Partenaires</h2>
 <p class="lead">Ceux qui accompagnent la course, cités par le club.</p>
 <ul class="parts">{parts}</ul>
</div></section>
</main>

<footer id="contact"><div class="w">
 <div><h3>Écrire au club</h3><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{FORM}">Formulaire de contact</a></p><p>Inscriptions : Yolande, Jean-Pierre ou Tony, via <a href="{KLIK}">la page Klikego</a>.</p></div>
 <div><h3>Coureurs d'Extrême</h3><p>Centre de la vie associative<br>Esplanade des Droits de l'Homme<br>35235 Thorigné-Fouillard</p><p><a href="{FB}">Facebook</a> &nbsp; <a href="{IG}">Instagram</a> &nbsp; <a href="{STRAVA}">Strava</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le 5 décembre 2026 sur coureursdextreme.fr, sur l'affiche de la course et sur la page Klikego de l'édition 2026.</p>{credit}</div>
</div></footer>
{chat_html}
<script>
{{
 // Ligne d'état : compte à rebours avant le premier départ, puis bascule seule après la course.
 const T=Date.parse('2026-12-06T08:00:00+01:00'),e=document.getElementById('etat');
 const maj=()=>{{const d=T-Date.now();
  if(d>0){{const m=Math.floor(d/60000),j=Math.floor(m/1440),h=Math.floor(m%1440/60);
   const t=j>0?j+(j>1?' jours':' jour')+(h?' et '+h+' h':''):(h>0?h+' h '+String(m%60).padStart(2,'0'):(m%60)+' min');
   e.innerHTML='Premier départ dans <b>'+t+'</b>. Inscriptions closes depuis le vendredi 4 décembre.'}}
  else if(d>-8*3600000)e.innerHTML="<b>C'est aujourd'hui.</b> Départs à 8 h 00, 8 h 30, 9 h 15 et 10 h 00.";
  else e.innerHTML="<b>L'édition 2026 a eu lieu le dimanche 6 décembre.</b> Édition 2027 : date à confirmer." }};
 maj();setInterval(maj,30000);
}}
</script>
{chat_js}
</body></html>
'''

# Espaces insécables dans le texte de la page (heures, distances, prix, milliers) ; styles et assistant non touchés.
import re
tete, corps = PAGE.split('</head>', 1)
corps, fin = corps.split(chat_html, 1)
corps = re.sub(r'(\d) h (\d\d)', '\\1\u00a0h\u00a0\\2', corps)
corps = re.sub(r'(\d) (km|€|hectares)', '\\1\u00a0\\2', corps)
corps = re.sub(r'(\d) (\d{3})(?!\d)', '\\1\u00a0\\2', corps)
PAGE = tete + '</head>' + corps + chat_html + fin

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(PAGE)
print(OUT, len(PAGE))
