"""Maquette Triathlon Audencia La Baule (association étudiante d'Audencia, Loire-Atlantique).
Mise en page propre : la 40e édition (25 et 26 septembre 2027) en fil rouge, le programme samedi / dimanche
des neuf épreuves au centre de la page, bleu marine du logo (#00305B), rose des bonnets et du site officiel, sable de la baie.
Photos du club (site officiel) : hero.jpg, remblai.jpg, ensemble.jpg, arrivee.jpg. Chaque emplacement garde un fond de repli en dégradé.
Usage : python3 _gabarit/sites/triathlon_la_baule.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'triathlon-la-baule', 'index.html')

SITE = 'https://triathlon-audencialabaule.com/'
RESULTATS = 'https://triathlon-audencialabaule.com/resultats/'
FB = 'https://www.facebook.com/triathlonaudencialabaule'
IG = 'https://www.instagram.com/triatalb/'
TT = 'https://www.tiktok.com/@triathlonaudencialb'
LI = 'https://www.linkedin.com/company/triathlon-audencia-la-baule/'
MAIL = 'triatsup@audencia.com'
CREDITS = 'Photos : Triathlon Audencia La Baule, tirées du site officiel de l\'épreuve.'

chat_css, chat_html, chat_js = block(dict(
    acc='#0B5CAD', acc1='#2F7FD8', acc2='#00305B', ink='#0E1B2C', bg='#F2F6FB', rgb='11,92,173',
    ini='TALB', font="'Fira Sans',system-ui,sans-serif", bottom=24,
    tz='Une question sur le triathlon ?', small='Triathlon Audencia', title='La Baule · 40e édition',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Triathlon Audencia La Baule</strong>.</p><p>Dates de la 40e édition, épreuves, distances, inscriptions, accès… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'équipe étudiante du triathlon. En attendant, vous pouvez écrire à triatsup@audencia.com.",
    Q=[["📅 Dates 2027", "Quelles sont les dates de la 40e édition ?"], ["🏊 Les 9 épreuves", "Quelles sont les épreuves ?"],
       ["📝 Inscriptions", "Quand ouvrent les inscriptions ?"], ["💶 Tarifs", "Combien coûte un dossard ?"],
       ["🧒 Enfants", "Y a-t-il une course pour les enfants ?"], ["🚆 Venir", "Comment venir à La Baule ?"]],
    R=[
        [['prize', 'prime', 'dotation'], "En 2026, la Distance M était dotée d'un prize money de 1 500, 1 000 et 500 € pour les trois premiers, chez les hommes comme chez les femmes. La dotation 2027 est à confirmer."],
        [['participant', 'spectateur', 'chiffre', 'de monde'], "La 39e édition, en septembre 2026, a réuni près de 9 000 participants de 6 à 82 ans, dont 80 en parasport, avec plus de 500 bénévoles étudiants. L'Office de tourisme a compté plus de 80 000 spectateurs."],
        [['tarif', 'prix', 'cout', 'combien', 'euro', '€', 'payer'], "Les tarifs 2027 sont à confirmer. Pour repère, en 2026 : S-Light 55 € (60 € sans licence), Distance S 70 € (80 €), Distance M 90 € (110 €), tri-relais 135 € l'équipe, Tri-relais M 165 € l'équipe, Tri Avenir 15 €, Ensemble pour Maylis 15 € plus un don libre. Sans licence FFTri, il faut ajouter une licence expérience, de 4 à 22 € selon l'épreuve."],
        [['retrait', 'retirer', 'dossard', 'secretariat'], "Les dossards se retirent au secrétariat, dans le Village du triathlon, à l'angle de l'avenue Drevet et de l'esplanade François-André. Il faut le bon de retrait et une pièce d'identité. Un équipier peut retirer le dossard d'un autre avec son bon et sa pièce d'identité. Les horaires 2027 sont à confirmer."],
        [['inscri', 'billetterie', 'ouverture', 'ouvrent', 'complet'], "La date d'ouverture des inscriptions 2027 est à confirmer. En 2026, elles avaient ouvert en trois temps, les 9, 11 et 13 mars à 13 h 00, en ligne uniquement, et fermé le 3 septembre. Il n'y a pas d'inscription sur place."],
        [['licence', 'certificat', 'medical', 'sante', 'pps'], "Les licenciés FFTri indiquent leur numéro de licence. Les autres prennent une licence expérience à l'inscription et remplissent un formulaire info santé (règlement 2026). Les règles 2027 sont à confirmer."],
        [['maylis', 'run & bike', 'run and bike', 'run&bike', 'solidaire', 'oncopole'], "Ensemble pour Maylis est un run & bike solidaire en duo, de 5 à 15 km, créé en 2026 en hommage à Maylis, ancienne trésorière de l'association. En 2026 : départ le samedi à 17 h 15, 15 € plus un don libre reversé à l'Oncopole de Toulouse."],
        [['enfant', 'avenir', 'filou', 'jeune', 'famille', 'garde', 'parent'], "Le Tri Avenir Petits Filous est la course des 6 à 15 ans, le dimanche (12 h 30 en 2026). Trois formats : 50 m, 2 km et 500 m pour les 6-9 ans, 100 m, 4 km et 1 km pour les 10-13 ans, 200 m, 5 km et 1,5 km pour les 14-15 ans. Les parents confient les enfants aux bénévoles devant la mairie avant la course et les y retrouvent après."],
        [['handi', 'parasport', 'fauteuil', 'inclusi', 'trimmersion'], "Le triathlon accueille des athlètes handisport depuis 2005 : ils étaient 7 cette année-là et 80 en 2026. Un espace leur est réservé pour se changer et se ravitailler. Le projet Trimmersion, créé en 2015, prépare toute l'année des enfants en situation de handicap au Tri Avenir."],
        [['contact', 'mail', 'telephone', 'joindre', 'appeler', 'ecrire'], "Vous pouvez écrire à l'équipe à triatsup@audencia.com. L'organisation ne publie pas de numéro de téléphone. Le triathlon est aussi sur Instagram (@triatalb), Facebook, TikTok et LinkedIn."],
        [['organis', 'benevole', 'association', 'audencia', 'qui est derriere'], "Le triathlon est organisé par une association de 25 étudiants d'Audencia, qui y travaillent près d'un an. Le week-end de la course, plus de 500 bénévoles, tous étudiants de l'école, les rejoignent."],
        [['etudiant', 'challenge'], "Le Challenge étudiant se court en tri-relais le samedi : 500 m de natation, 20 km de vélo et 5 km de course à pied. En 2026, la formule était à 60 € avec le tri-relais, la soirée, le trophée des sables, l'hébergement et les repas."],
        [['entreprise', 'trep', 'collegue'], "Le Tri-relais entreprises & partenaires ouvre le week-end, le samedi (10 h 00 en 2026) : 500 m de natation, 20 km de vélo et 5 km de course à pied, en relais par équipe de trois. 135 € l'équipe en 2026."],
        [['partenaire', 'sponsor'], "La 39e édition comptait plus de vingt partenaires officiels et trois partenaires médias : Ici Pays de la Loire, Ouest-France et RTL2. La liste est en bas de la page."],
        [['s-light', 's light', 'slight', 'decouverte', 'debut', 'premiere fois'], "La Distance S-Light est le format individuel le plus court : 300 m de natation, 15 km de vélo et 3 km de course à pied, à partir de 14 ans. En 2026 : samedi à 15 h 30, 1 h 20 maximum, 55 € (60 € sans licence)."],
        [['tri-relais m', 'relais m'], "Le Tri-relais M reprend la Distance M en équipe : 1,5 km de natation, 40 km de vélo et 10 km de course à pied. En 2026 : dimanche à 14 h 40, 165 € l'équipe."],
        [['distance m', 'triathlon m', 'format m', 'la m ', 'le m ', 'olympique', 'rolling', '1,5 km', '1500'], "La Distance M : 1,5 km de natation, 40 km de vélo et 10 km de course à pied. En 2026 : dimanche à 14 h 30, départ en rolling start, sortie de l'eau avant 15 h 20 et fin du vélo avant 17 h 10. 90 € (110 € sans licence)."],
        [['distance s', 'triathlon s', 'format s', 'sprint', '750'], "La Distance S : 750 m de natation, 20 km de vélo et 5 km de course à pied, à partir de 16 ans. En 2026 : dimanche à 9 h 30, 2 h 20 maximum, 70 € (80 € sans licence)."],
        [['relais', 'equipe', 'grand public'], "Le Tri-relais grand public se court le samedi (13 h 00 en 2026) : 500 m de natation, 20 km de vélo et 5 km de course à pied, en relais par équipe de trois, à partir de 14 ans. 135 € l'équipe en 2026."],
        [['samedi'], "Le samedi, dans l'ordre de 2026 : Tri-relais entreprises & partenaires (10 h 00), Tri-relais grand public et Challenge étudiant (13 h 00), Distance S-Light (15 h 30), puis Ensemble pour Maylis (17 h 15). Le programme 2027 est à confirmer."],
        [['dimanche'], "Le dimanche, dans l'ordre de 2026 : Distance S (9 h 30), Tri Avenir Petits Filous (12 h 30), Distance M (14 h 30) et Tri-relais M (14 h 40). Le programme 2027 est à confirmer."],
        [['parc a velo', 'parc velo'], "Le parc à vélo a quatre entrées : avenue des Impairs, allée de la Blanche, avenue de la Concorde et avenue Bouchardat. Chacun entre par celle de sa plage de dossards, affichée sur place. On ne se gare pas dans les rues qui y mènent."],
        [['location', 'louer', 'combinaison', 'materiel', 'velotino', 'mako'], "On peut louer une combinaison néoprène auprès de Mako et un vélo auprès de Velotino, livré sur le triathlon. En 2026 : 50 € le vélo à guidon plat, 80 € le vélo de route loisirs, 120 € le vélo de route performance."],
        [['parking', 'garer', 'voiture', 'stationn', 'camping'], "Quatre parkings à pied du retrait des dossards : Agen (900 m), Palais des Congrès (850 m), Salines (1 km) et Ifs/Tamaris (840 m). Une aire de camping-cars de 16 emplacements se trouve boulevard Guy-de-Champsavin (15 € par jour en 2026)."],
        [['venir', 'train', 'sncf', ' gare', 'acces', 'aleop', 'avion'], "La Baule est à 45 min de Nantes en voiture et à environ 4 h 30 de Paris. En 2026, un billet de train à 5 € le trajet permettait de venir de toutes les gares des Pays de la Loire. Quatre parkings sont à 10-20 min à pied du retrait des dossards."],
        [['direct', 'youtube', 'tele', 'regarder', 'video'], "En 2026, toutes les courses étaient diffusées en direct sur la chaîne YouTube et le site d'Ici Pays de la Loire. La diffusion 2027 est à confirmer."],
        [['resultat', 'classement', 'chrono'], "Les résultats de la 39e édition (19 et 20 septembre 2026) sont en ligne sur le site officiel, rubrique Résultats."],
        [['ou ', 'lieu', 'adresse', 'remblai', 'village', 'depart'], "Tout se passe sur le remblai de La Baule, en Loire-Atlantique. Le Village du triathlon et le secrétariat sont à l'angle de l'avenue Drevet et de l'esplanade François-André."],
        [['depuis', 'histoire', '1988', 'creation', 'cree', 'existe', 'anniversaire', '40 ans'], "Le triathlon existe depuis 1988. La 40e édition, les 25 et 26 septembre 2027, marque ses 40 ans. La 39e, en 2026, a réuni près de 9 000 participants."],
        [['epreuve', 'course', 'programme', 'distance', 'format', 'horaire', 'heure'], "Neuf épreuves sur deux jours. Le samedi : Tri-relais entreprises & partenaires, Tri-relais grand public, Challenge étudiant, Distance S-Light et Ensemble pour Maylis. Le dimanche : Distance S, Tri Avenir Petits Filous, Distance M et Tri-relais M. Demandez-moi une épreuve pour avoir ses distances."],
        [['date', 'quand', '2027', 'prochaine', 'septembre', 'edition', '40e'], "La 40e édition aura lieu les 25 et 26 septembre 2027 sur le remblai de La Baule. Audencia a annoncé ces dates le 16 novembre 2026. Le programme détaillé et l'ouverture des inscriptions sont à confirmer."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Triathlon Audencia La Baule."],
    ]))

CSS = r'''
:root{color-scheme:light;--marine:#00305B;--marine2:#063D70;--bleu:#0B5CAD;--bleu2:#084A8C;--ciel:#BFD9F2;--ecume:#EEF4FA;--sable:#F6F0E3;--sable2:#E6DAC1;--bouee:#FF3E8A;--encre:#0E1B2C;--gris:#55647A;--ligne:rgba(10,35,66,.14);--f:'Fira Sans',system-ui,sans-serif;--fs:'Lora',Georgia,serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:var(--encre);font:17px/1.6 var(--f)}
a{color:inherit}
h1,h2,h3,p{margin:0}
sup{font-size:.58em;line-height:0;vertical-align:baseline;position:relative;top:-.55em}
.w{max-width:1200px;margin:0 auto;padding:0 32px}
.maq{background:#000;color:#fff;font-size:13px;line-height:1.45;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--ciel)}
.sur{font-size:13.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:0 24px;border-radius:4px;background:var(--bleu);color:#fff;text-decoration:none;font-weight:700;font-size:16.5px;transition:background .15s,color .15s}
.btn:hover{background:var(--bleu2)}
.btn.blanc{background:#fff;color:var(--marine)}
.btn.blanc:hover{background:var(--ciel)}
.btn.fil{background:transparent;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.7);color:#fff}
.btn.fil:hover{background:rgba(255,255,255,.14)}
/* en-tête */
.nav{position:absolute;top:0;left:0;right:0;z-index:5;padding:24px 0}
.nav .w{display:flex;align-items:center;gap:28px}
.brand{color:#fff;text-decoration:none;display:flex;align-items:center;gap:14px}
.brand i{font:italic 600 30px/1 var(--fs);padding-right:14px;border-right:1px solid rgba(255,255,255,.4)}
.brand i sup{font-size:.6em;top:-.5em}
.brand b{white-space:nowrap;display:block;font-weight:800;font-size:17px;line-height:1.15;letter-spacing:.01em}
.brand span{display:block;font-size:12.5px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;opacity:.82}
.nav ul{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:26px}
.nav ul a{white-space:nowrap;color:#fff;text-decoration:none;font-weight:500;font-size:15.5px;padding:6px 0;border-bottom:1.5px solid transparent}
.nav ul a:hover{border-bottom-color:#fff}
/* hero */
.hero{position:relative;color:#fff;min-height:min(840px,100vh);display:flex;align-items:flex-end;
 background-color:var(--marine);
 background-image:linear-gradient(180deg,rgba(0,34,66,.62) 0,rgba(0,34,66,.12) 20%,rgba(0,34,66,0) 40%,rgba(0,32,62,.6) 58%,rgba(0,30,58,.93) 100%),url(hero.jpg),linear-gradient(158deg,#00305B 0,#063D70 46%,#0B5CAD 100%);
 background-size:cover;background-position:center,center 30%,center;background-repeat:no-repeat}
.hero>.w{width:100%;padding-top:170px;padding-bottom:52px}
.hero .sur{text-shadow:0 1px 10px rgba(0,25,50,.6)}
.lock{display:flex;align-items:flex-end;gap:36px;margin-top:18px}
.q{flex:none;font:italic 500 clamp(120px,13.5vw,180px)/.76 var(--fs);letter-spacing:-.04em;display:flex;align-items:flex-start;padding:0 36px 6px 0;border-right:1px solid rgba(255,255,255,.5)}
.q sup{color:var(--bouee);font-size:.3em;line-height:1;margin:.1em 0 0 .08em;letter-spacing:0;position:static}
.hero h1{font-weight:800;font-size:clamp(38px,5.2vw,70px);line-height:1;letter-spacing:-.022em;text-shadow:0 1px 18px rgba(0,25,50,.35)}
.hero h1 small{display:block;font:italic 500 clamp(20px,2.1vw,29px)/1.2 var(--fs);letter-spacing:0;margin-bottom:10px}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}
.etat{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:0;margin-top:34px;border-top:1px solid rgba(255,255,255,.34);max-width:880px}
.etat div{padding:16px 34px 0 0;margin-right:34px;border-right:1px solid rgba(255,255,255,.22)}
.etat div:last-child{border-right:0;margin-right:0}
.etat span{display:block;font-size:12.5px;font-weight:600;letter-spacing:.13em;text-transform:uppercase;opacity:.8}
.etat b{display:block;font-size:20px;font-weight:700;line-height:1.3;margin-top:3px}
.manif{padding:72px 0 8px}
.manif p{max-width:860px;font-size:clamp(21px,2.1vw,27px);line-height:1.42;font-weight:500;color:var(--marine);letter-spacing:-.005em}
.manif p em{font:italic 500 1.04em/1 var(--fs)}
/* chiffres */
.chiffres{border-bottom:1px solid var(--ligne)}
.chiffres .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:36px;border-top:1px solid var(--ligne)}
.chiffres .g>div{padding:34px 26px 30px;border-left:1px solid var(--ligne)}
.chiffres .g>div:first-child{border-left:0;padding-left:0}
.chiffres b{display:block;font-weight:800;font-size:clamp(34px,3.7vw,52px);line-height:1;letter-spacing:-.02em;color:var(--bleu);font-variant-numeric:tabular-nums}
.chiffres span{display:block;margin-top:8px;font-size:15.5px;line-height:1.4;color:var(--gris)}
/* sections */
.sec{padding:104px 0}
.sec .sur{color:var(--bleu)}
.sec h2{font-weight:800;font-size:clamp(34px,4.2vw,58px);line-height:1.04;letter-spacing:-.02em;margin-top:12px}
.sec h2 em{font:italic 500 1.04em/1 var(--fs);letter-spacing:-.01em}
.sec .intro{max-width:700px;font-size:19px;line-height:1.55;margin-top:18px;color:#2B3A4E}
/* programme */
.prog-s{background:var(--ecume)}
.repere{display:flex;gap:12px;align-items:flex-start;max-width:820px;margin-top:26px;padding:14px 18px;background:#fff;border-left:3px solid var(--bouee);font-size:15.5px;line-height:1.5}
.jour{margin-top:44px;background:#fff;border-top:3px solid var(--bouee);box-shadow:0 1px 0 var(--ligne),0 0 0 1px var(--ligne)}
.jour>header{display:flex;align-items:baseline;gap:18px;flex-wrap:wrap;padding:26px 30px 22px;background:var(--marine);color:#fff}
.jour>header h3{font-weight:800;font-size:clamp(28px,3vw,40px);line-height:1;letter-spacing:-.015em}
.jour>header h3 span{font:italic 500 .82em/1 var(--fs);letter-spacing:0;opacity:.92;margin-left:.3em}
.jour>header p{margin-left:auto;font-size:15.5px;opacity:.85}
table.prog{width:100%;border-collapse:collapse;table-layout:fixed}
.prog col.c1{width:136px}.prog col.c2{width:31%}.prog col.c6{width:21%}
.prog th{text-align:left;white-space:nowrap;font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--gris);padding:14px 12px 12px;border-bottom:1px solid var(--ligne)}
.prog th:first-child,.prog td:first-child{padding-left:30px}
.prog th:last-child,.prog td:last-child{padding-right:30px}
.prog td{padding:20px 12px;border-bottom:1px solid var(--ligne);vertical-align:top;font-variant-numeric:tabular-nums}
.prog tr:last-child td{border-bottom:0}
.prog .h{font-weight:700;font-size:21px;line-height:1.25;color:var(--bleu);white-space:nowrap}
.prog .n b{display:block;font-weight:700;font-size:18.5px;line-height:1.25}
.prog .n small{display:block;font-size:14.5px;line-height:1.4;color:var(--gris);margin-top:4px}
.prog .d{font-weight:600;font-size:20px;line-height:1.25;white-space:nowrap}
.prog .d small{display:block;font-weight:400;font-size:14px;color:var(--gris);white-space:normal;margin-top:3px}
.prog .d.vide{color:#9AA7B8}
.prog .t{font-size:15.5px;line-height:1.4}
.prog .t b{font-weight:700}
.prog .t small{display:block;font-size:14px;color:var(--gris)}
.notes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:34px;margin-top:40px}
.notes h3{font-size:16.5px;font-weight:700;padding-top:14px;border-top:2px solid var(--marine)}
.notes p{font-size:15.5px;line-height:1.55;margin-top:8px;color:#2B3A4E}
/* inscriptions */
.insc{background:var(--bleu);color:#fff}
.insc .w{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:64px;align-items:center;padding-top:72px;padding-bottom:72px}
.insc .sur{opacity:.85}
.insc h2{font-weight:800;font-size:clamp(30px,3.4vw,46px);line-height:1.06;letter-spacing:-.018em;margin-top:10px}
.insc p{margin-top:16px;font-size:18px;max-width:560px}
.insc .cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.insc ol{list-style:none;margin:0;padding:0;border-top:1px solid rgba(255,255,255,.34)}
.insc li{display:grid;grid-template-columns:150px minmax(0,1fr);gap:16px;padding:15px 0;border-bottom:1px solid rgba(255,255,255,.34);font-size:15.5px;line-height:1.45}
.insc li b{font-weight:700;font-variant-numeric:tabular-nums}
.insc .leg{font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;opacity:.85;margin-bottom:12px}
/* blocs photo + texte */
.duo{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);min-height:620px}
.duo.inv{grid-template-columns:minmax(0,1fr) minmax(0,1.08fr)}
.duo .ph{position:relative;min-height:400px;background-color:var(--marine2);background-size:cover;background-repeat:no-repeat;background-position:var(--pos,center),center}
.duo.inv .ph{order:2}
.ph figcaption{position:absolute;left:0;bottom:0;background:var(--marine);color:#fff;font-size:13px;font-weight:500;letter-spacing:.04em;padding:9px 16px}
.duo .tx{padding:88px clamp(28px,5.4vw,84px);display:flex;flex-direction:column;justify-content:center}
.duo .sur{color:var(--bleu)}
.duo h2{font-weight:800;font-size:clamp(32px,3.7vw,50px);line-height:1.05;letter-spacing:-.02em;margin-top:12px}
.duo h2 em{font:italic 500 1.04em/1 var(--fs)}
.duo .tx>p{margin-top:18px;max-width:540px}
.reperes{list-style:none;margin:28px 0 0;padding:0;max-width:560px;border-top:1px solid var(--ligne)}
.reperes li{display:grid;grid-template-columns:150px minmax(0,1fr);gap:16px;padding:14px 0;border-bottom:1px solid var(--ligne);font-size:15.5px;line-height:1.5}
.reperes li b{font-weight:700}
/* tri avenir */
.avenir{background:var(--sable)}
.avenir .w{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:72px;align-items:start}
.avenir .sur{color:#8A6A12}
.avenir .intro{font-size:18px}
.consigne{margin-top:26px;padding:18px 20px;background:#fff;border-left:3px solid var(--bleu);font-size:15.5px;line-height:1.55}
.consigne b{display:block;font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--bleu);margin-bottom:4px}
.ages{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
.ages th{text-align:left;font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#6B5A2C;padding:0 10px 12px 0;border-bottom:2px solid var(--marine)}
.ages td{padding:20px 10px 20px 0;border-bottom:1px solid var(--sable2);font-size:19px;font-weight:600;white-space:nowrap}
.ages td:first-child{font-weight:800;color:var(--marine);font-size:21px}
.ages td small{display:block;font-size:14px;font-weight:400;color:#6B5A2C}
.ages+p{font-size:14.5px;color:#6B5A2C;margin-top:14px}
/* citation */
.duo.cit{min-height:520px}
.duo.cit .tx{background:var(--sable)}
.cit blockquote{margin:0}
.cit blockquote p{font:italic 500 clamp(27px,3.1vw,42px)/1.22 var(--fs);color:var(--marine)}
.cit blockquote p::before{content:"";display:block;width:54px;height:3px;background:var(--bouee);margin-bottom:26px}
.cit blockquote footer{margin-top:22px;font-size:15.5px;line-height:1.5;color:#3B4A5E;max-width:460px}
.cit blockquote footer b{color:var(--encre);font-weight:700}
/* 40 éditions */
.hist{background:var(--marine);color:#fff}
.hist .sur{color:var(--ciel)}
.hist .intro{color:rgba(255,255,255,.86)}
.frise{list-style:none;margin:54px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 0;border-top:1px solid rgba(255,255,255,.3)}
.frise li{position:relative;padding:26px 26px 34px 0}
.frise li::before{content:"";position:absolute;left:0;top:-5px;width:9px;height:9px;border-radius:50%;background:#fff}
.frise li.k::before{background:var(--bouee);width:13px;height:13px;top:-7px}
.frise b{display:block;font:italic 500 40px/1 var(--fs)}
.frise li.k b{color:var(--bouee)}
.frise span{display:block;margin-top:10px;font-size:15.5px;line-height:1.5;color:rgba(255,255,255,.86);max-width:250px}
.frise li:nth-child(n+5){border-top:1px solid rgba(255,255,255,.3)}
/* pratique */
.prat-s{background:var(--ecume)}
.prat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:44px 48px;margin-top:48px}
.prat h3{font-size:20px;font-weight:800;letter-spacing:-.005em;padding-top:16px;border-top:2px solid var(--marine)}
.prat p{font-size:15.5px;line-height:1.58;margin-top:10px;color:#2B3A4E}
.prat ul{list-style:none;margin:10px 0 0;padding:0;font-size:15.5px;line-height:1.5;color:#2B3A4E}
.prat ul li{display:flex;justify-content:space-between;gap:14px;padding:6px 0;border-bottom:1px solid var(--ligne)}
.prat ul li b{font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}
/* partenaires */
.parts h2{font-size:clamp(26px,2.6vw,34px)}
.parts .l{margin-top:26px;columns:4;column-gap:40px;font-size:16px;line-height:1.45}
.parts .l span{display:block;padding:9px 0;border-bottom:1px solid var(--ligne);break-inside:avoid;font-weight:500}
.parts .m{margin-top:26px;font-size:15.5px;color:var(--gris)}
.parts .m b{color:var(--encre);font-weight:600}
/* pied */
footer.pied{background:#071A32;color:#fff;padding:72px 0 112px;font-size:15.5px;line-height:1.6}
footer.pied .w{display:grid;grid-template-columns:1.25fr 1fr 1.15fr;gap:48px}
footer.pied h3{font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--ciel);margin-bottom:14px}
footer.pied p{margin-bottom:8px}
footer.pied a{color:#fff}
footer.pied .gm{font-size:21px;font-weight:700}
footer.pied .small{font-size:13.5px;line-height:1.55;opacity:.76}
@media(max-width:1020px){
 .nav ul{gap:20px}
 .nav ul a{font-size:14.5px}
 table.prog,.prog tbody{display:block}
 .prog colgroup,.prog thead{display:none}
 .prog tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 10px;padding:20px 30px 18px;border-bottom:1px solid var(--ligne)}
 .prog tr:last-child{border-bottom:0}
 .prog td,.prog td:first-child,.prog td:last-child{padding:0;border:0}
 .prog .h{grid-column:1/-1;font-size:15px;letter-spacing:.02em}
 .prog .n{grid-column:1/-1;margin-top:2px}
 .prog .n b{font-size:18.5px}
 .prog .d{margin-top:14px;padding-top:10px;border-top:1px solid var(--ligne);font-size:18px;white-space:normal}
 .prog .d::before{content:attr(data-l);display:block;font-size:11px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--gris);margin-bottom:2px}
 .prog .d.d2{grid-column:span 2}
 .prog .t{grid-column:1/-1;margin-top:12px;font-size:15px}
 .prog .t small{display:inline}
 .notes{grid-template-columns:minmax(0,1fr);gap:22px}
 .insc .w,.avenir .w{grid-template-columns:minmax(0,1fr);gap:40px}
 .duo,.duo.inv{grid-template-columns:minmax(0,1fr);min-height:0}
 .duo.inv .ph{order:0}
 .duo .ph{min-height:360px}
 .frise{grid-template-columns:repeat(2,minmax(0,1fr))}
 .frise li:nth-child(n+3){border-top:1px solid rgba(255,255,255,.3)}
 .prat{grid-template-columns:repeat(2,minmax(0,1fr))}
 .parts .l{columns:3}
}
@media(max-width:900px){.nav ul{display:none}}
@media(max-width:760px){
 body{font-size:16px}
 .w{padding:0 20px}
 .nav{padding:16px 0}.nav ul{display:none}
 .brand i{font-size:26px;padding-right:12px}
 .brand b{font-size:15.5px}.brand span{font-size:11px}
 .hero{min-height:min(700px,92vh);background-position:center,40% 22%,center;background-image:linear-gradient(180deg,rgba(0,34,66,.62) 0,rgba(0,34,66,.1) 17%,rgba(0,34,66,0) 33%,rgba(0,32,62,.66) 50%,rgba(0,30,58,.95) 100%),url(hero.jpg),linear-gradient(158deg,#00305B 0,#063D70 46%,#0B5CAD 100%)}
 .hero>.w{padding-top:120px;padding-bottom:34px}
 .hero .sur{display:none}
 .lock{flex-direction:column;align-items:flex-start;gap:18px;margin-top:0}
 .q{font-size:92px;padding:0;border-right:0}
 .hero h1{font-size:clamp(25px,7.5vw,31px);line-height:1.04;white-space:nowrap}
 .hero h1 small{font-size:19px;margin-bottom:5px}
 .hero .cta{margin-top:24px;gap:10px;flex-wrap:nowrap}
 .hero .cta .btn{flex:1 1 0;padding:0 10px;font-size:15.5px}
 .etat{grid-template-columns:minmax(0,1fr);margin-top:24px}
 .etat div{padding:11px 84px 11px 0;margin:0;border-right:0;border-bottom:1px solid rgba(255,255,255,.22)}
 .etat div:first-child{display:none}
 .etat div:last-child{border-bottom:0}
 .etat b{font-size:18px}
 .manif{padding:48px 0 4px}
 .chiffres .g{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:28px}
 .chiffres .g>div{padding:24px 14px 22px 0;border-left:0;border-top:1px solid var(--ligne)}
 .chiffres .g>div:nth-child(-n+2){border-top:0}
 .chiffres .g>div:nth-child(even){padding-left:16px;border-left:1px solid var(--ligne)}
 .sec{padding:68px 0}
 .sec .intro{font-size:17.5px}
 .repere{margin-top:22px}
 .jour{margin:34px -20px 0;box-shadow:0 1px 0 var(--ligne)}
 .jour>header{padding:22px 20px 18px;gap:6px 14px}
 .jour>header p{margin-left:0;flex-basis:100%;font-size:14.5px}
 .prog tr{padding:18px 20px 16px}
 .insc .w{padding-top:56px;padding-bottom:56px}
 .insc li,.reperes li{grid-template-columns:118px minmax(0,1fr);gap:12px}
 .duo .tx{padding:56px 20px}
 .duo .ph{min-height:280px;background-position:var(--posm,var(--pos,center)),center}
 .ages td{font-size:16.5px;padding:16px 8px 16px 0}
 .ages td:first-child{font-size:17.5px}
 .ages th{font-size:10.5px;letter-spacing:.06em}
 .frise{grid-template-columns:minmax(0,1fr);margin-top:38px;border-top:0;border-left:1px solid rgba(255,255,255,.3)}
 .frise li,.frise li:nth-child(n+3),.frise li:nth-child(n+5){border-top:0;padding:0 0 26px 24px}
 .frise li:last-child{padding-bottom:0}
 .frise li::before{left:-5px;top:12px}
 .frise li.k::before{left:-7px;top:10px}
 .frise b{font-size:34px}
 .frise span{max-width:none}
 .prat{grid-template-columns:minmax(0,1fr);gap:32px;margin-top:36px}
 .parts .l{columns:2;column-gap:22px;font-size:15px}
 footer.pied{padding:56px 0 120px}
 footer.pied .w{grid-template-columns:minmax(0,1fr);gap:34px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

FALLBACK = 'linear-gradient(150deg,#063D70 0,#0B5CAD 100%)'


def ep(h, nom, sous, nat, velo, cap, tarif, sous_tarif=''):
    """Une ligne du programme : heure 2026, épreuve, trois distances, dossard 2026."""
    st = f'<small>{sous_tarif}</small>' if sous_tarif else ''
    return (f'<tr><td class="h">{h}</td><td class="n"><b>{nom}</b><small>{sous}</small></td>'
            f'<td class="d" data-l="Natation">{nat}</td><td class="d" data-l="Vélo">{velo}</td>'
            f'<td class="d" data-l="Course à pied">{cap}</td><td class="t"><b>{tarif}</b>{st}</td></tr>')


TETE = ('<colgroup><col class="c1"><col class="c2"><col><col><col><col class="c6"></colgroup>'
        '<thead><tr><th scope="col">Départ 2026</th><th scope="col">Épreuve</th><th scope="col">Natation</th>'
        '<th scope="col">Vélo</th><th scope="col">Course à pied</th><th scope="col">Dossard 2026</th></tr></thead>')

SAMEDI = ''.join([
    ep('10 h 00', 'Tri-relais entreprises &amp; partenaires', 'En relais, par équipe de trois', '500 m', '20 km', '5 km', '135 €', ' l\'équipe'),
    ep('13 h 00', 'Tri-relais grand public', 'En relais, par équipe de trois, dès 14 ans', '500 m', '20 km', '5 km', '135 €', ' l\'équipe'),
    ep('13 h 00', 'Challenge étudiant', 'Le tri-relais des étudiants, avec soirée et hébergement', '500 m', '20 km', '5 km', '60 €', ' la formule complète'),
    ep('15 h 30', 'Distance S-Light', 'En individuel, dès 14 ans. 1 h 20 maximum', '300 m', '15 km', '3 km', '55 €', ' licencié · 60 € non-licencié'),
    ('<tr><td class="h">17 h 15</td><td class="n"><b>Ensemble pour Maylis</b><small>Run &amp; bike solidaire, en duo</small></td>'
     '<td class="d vide" data-l="Natation">–</td><td class="d d2" data-l="Vélo et course à pied" colspan="2">5 à 15 km<small>à vélo et à pied, à deux</small></td>'
     '<td class="t"><b>15 €</b><small> et un don libre pour l\'Oncopole de Toulouse</small></td></tr>'),
])
DIMANCHE = ''.join([
    ep('9 h 30', 'Distance S', 'En individuel, dès 16 ans. 2 h 20 maximum', '750 m', '20 km', '5 km', '70 €', ' licencié · 80 € non-licencié'),
    ep('12 h 30', 'Tri Avenir Petits Filous', 'Les enfants de 6 à 15 ans, par tranche d\'âge', '50 à 200 m', '2 à 5 km', '0,5 à 1,5 km', '15 €'),
    ep('14 h 30', 'Distance M', 'En individuel, départ en rolling start', '1,5 km', '40 km', '10 km', '90 €', ' licencié · 110 € non-licencié'),
    ep('14 h 40', 'Tri-relais M', 'La distance M en relais, par équipe', '1,5 km', '40 km', '10 km', '165 €', ' l\'équipe'),
])

PARTENAIRES = ['Airbus', 'Adapeila', 'Cargill', 'Chantiers de l\'Atlantique', 'CIC Ouest', 'Département de Loire-Atlantique', 'EDF',
               'Equans', 'Europcar', 'EY', 'Famat', 'GOXOA', 'Groupe Barrière', 'iDO', 'InVivo', 'Les Cimes Bleues',
               'Mako', 'Manitou', 'OPPBTP', 'Punch Power', 'SNCF', 'Transdev', 'Velotino', 'Yoplait']
parts_html = ''.join(f'<span>{p}</span>' for p in PARTENAIRES)
credits_html = f'<p class="small">{CREDITS}</p>' if CREDITS else ''

PAGE = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Triathlon Audencia La Baule, 40e édition : maquette de site par EventLyx</title>
<link rel="preload" as="image" href="hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;500;600;700;800&family=Lora:ital,wght@1,500;1,600&display=swap">
<style>{CSS}{chat_css}</style></head><body>

<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Triathlon Audencia La Baule. Ce n'est pas le site officiel.</span><a href="{SITE}">Site officiel</a></div>

<header class="hero" id="haut">
 <nav class="nav" aria-label="Navigation principale"><div class="w">
  <a class="brand" href="#haut"><i aria-hidden="true">40<sup>e</sup></i><span><b>Triathlon Audencia</b><span>La Baule</span></span></a>
  <ul><li><a href="#programme">Programme</a></li><li><a href="#inscriptions">Inscriptions</a></li><li><a href="#enfants">Enfants</a></li><li><a href="#editions">40 éditions</a></li><li><a href="#pratique">Pratique</a></li><li><a href="#contact">Contact</a></li></ul>
 </div></nav>
 <div class="w">
  <p class="sur">Remblai de La Baule · Loire-Atlantique</p>
  <div class="lock">
   <div class="q" aria-hidden="true">40<sup>e</sup></div>
   <h1><small>La quarantième édition</small>25 &amp; 26 septembre 2027</h1>
  </div>
  <div class="cta"><a class="btn blanc" href="#programme">Les neuf épreuves</a><a class="btn fil" href="#inscriptions">Inscriptions 2027</a></div>
  <div class="etat">
   <div><span>Dates</span><b>Sam. 25 et dim. 26 sept. 2027</b></div>
   <div><span>Inscriptions</span><b>Ouverture à confirmer</b></div>
   <div><span>Premier départ</span><b>dans <span id="cj" style="display:inline;font:inherit;letter-spacing:0;text-transform:none;opacity:1">…</span> jours</b></div>
  </div>
 </div>
</header>

<section class="chiffres" aria-label="Le triathlon en bref"><div class="w">
 <div class="manif"><p>Deux jours de triathlon face à la baie, neuf épreuves de la course des enfants à la distance M. Depuis 1988, ce sont <em>les étudiants d'Audencia</em> qui organisent tout.</p></div>
 <div class="g">
  <div><b>1988</b><span>la première édition</span></div>
  <div><b>9 000</b><span>participants ou presque en 2026, de 6 à 82 ans</span></div>
  <div><b>500</b><span>bénévoles et plus, tous étudiants d'Audencia</span></div>
  <div><b>25</b><span>étudiants organisateurs, pendant près d'un an</span></div>
 </div>
</div></section>

<section class="sec prog-s" id="programme"><div class="w">
 <p class="sur">Le programme</p>
 <h2>Neuf épreuves, <em>deux jours</em></h2>
 <p class="intro">Les relais et les formats courts le samedi, les distances S et M et la course des enfants le dimanche. Chaque ligne donne les trois distances, dans l'ordre : on nage, on roule, on court.</p>
 <p class="repere"><span>Les épreuves, les horaires et les tarifs ci-dessous sont ceux de la 39<sup>e</sup> édition, les 19 et 20 septembre 2026. Le programme détaillé de la 40<sup>e</sup> est à confirmer par l'organisation.</span></p>

 <div class="jour">
  <header><h3>Samedi <span>25 septembre</span></h3><p>Cinq départs : les relais, le S-Light et le run &amp; bike solidaire</p></header>
  <table class="prog">{TETE}<tbody>{SAMEDI}</tbody></table>
 </div>
 <div class="jour">
  <header><h3>Dimanche <span>26 septembre</span></h3><p>Quatre départs : la S, les enfants, la M et son relais</p></header>
  <table class="prog">{TETE}<tbody>{DIMANCHE}</tbody></table>
 </div>

 <div class="notes">
  <div><h3>Sans licence FFTri</h3><p>On ajoute une licence expérience à l'inscription (de 4 à 22 € selon l'épreuve en 2026) et on remplit un formulaire info santé.</p></div>
  <div><h3>Les temps limites de la M</h3><p>En 2026 : sortie de l'eau avant 15 h 20, fin du vélo avant 17 h 10, dernier tour de course à pied avant 17 h 45.</p></div>
  <div><h3>La dotation de la M</h3><p>1 500, 1 000 et 500 € pour les trois premiers en 2026, chez les femmes comme chez les hommes.</p></div>
 </div>
</div></section>

<section class="insc" id="inscriptions"><div class="w">
 <div>
  <p class="sur">Inscriptions 2027</p>
  <h2>La date d'ouverture est à confirmer</h2>
  <p>Les dossards se réservent en ligne, dans l'ordre d'arrivée, et il n'y a pas d'inscription sur place. Pour être prévenu de l'ouverture, écrivez à l'équipe ou suivez le triathlon sur Instagram.</p>
  <div class="cta"><a class="btn blanc" href="mailto:{MAIL}">Écrire à l'équipe</a><a class="btn fil" href="{IG}">@triatalb sur Instagram</a></div>
 </div>
 <div>
  <p class="leg">Pour repère, le calendrier 2026</p>
  <ol>
   <li><b>9 mars, 13 h 00</b><span>Tri-relais entreprises &amp; partenaires, Distance M, Tri-relais M</span></li>
   <li><b>11 mars, 13 h 00</b><span>Tri-relais grand public, Challenge étudiant, Distance S-Light</span></li>
   <li><b>13 mars, 13 h 00</b><span>Distance S, Tri Avenir Petits Filous</span></li>
   <li><b>22 juin</b><span>Ensemble pour Maylis</span></li>
   <li><b>3 septembre</b><span>Clôture des inscriptions et de la bourse aux dossards</span></li>
  </ol>
 </div>
</div></section>

<section class="duo inv" id="remblai">
 <figure class="ph" style="margin:0;--pos:62% 30%;--posm:66% 25%;background-image:url(remblai.jpg),{FALLBACK}" role="img" aria-label="Des triathlètes en course à pied sur le remblai de La Baule, devant les immeubles du front de mer"><figcaption>La course à pied, sur le remblai</figcaption></figure>
 <div class="tx">
  <p class="sur">Le site de course</p>
  <h2>Le remblai <em>pour terrain de jeu</em></h2>
  <p>Le triathlon se court sur le remblai, le front de mer d'une plage de 9 km de sable fin. Le temps d'un week-end, le Village du triathlon s'installe sur l'esplanade François-André.</p>
  <ul class="reperes">
   <li><b>Village et dossards</b><span>À l'angle de l'avenue Drevet et de l'esplanade François-André.</span></li>
   <li><b>Parc à vélo</b><span>Quatre entrées : avenue des Impairs, allée de la Blanche, avenue de la Concorde, avenue Bouchardat.</span></li>
   <li><b>En direct</b><span>En 2026, toutes les courses étaient diffusées sur la chaîne YouTube d'Ici Pays de la Loire.</span></li>
  </ul>
 </div>
</section>

<section class="sec avenir" id="enfants"><div class="w">
 <div>
  <p class="sur">Dimanche · les 6 à 15 ans</p>
  <h2>Tri Avenir <em>Petits Filous</em></h2>
  <p class="intro">En 2026, la course des enfants partait le dimanche à 12 h 30, entre la distance S et la distance M. Trois formats, selon l'âge.</p>
  <div class="consigne"><b>Côté parents</b>Les parents n'entrent ni dans l'aire centrale ni dans les aires de départ. Ils confient leurs enfants aux bénévoles devant la mairie avant la course, et les y retrouvent après.</div>
 </div>
 <div>
  <table class="ages">
   <thead><tr><th scope="col">Âge</th><th scope="col">Natation</th><th scope="col">Vélo</th><th scope="col">Course à pied</th></tr></thead>
   <tbody>
    <tr><td>6 à 9 ans<small>150 places</small></td><td>50 m</td><td>2 km</td><td>500 m</td></tr>
    <tr><td>10 à 13 ans<small>200 places</small></td><td>100 m</td><td>4 km</td><td>1 km</td></tr>
    <tr><td>14 et 15 ans<small>50 places</small></td><td>200 m</td><td>5 km</td><td>1,5 km</td></tr>
   </tbody>
  </table>
  <p>Distances et places du règlement 2026. Dossard à 15 € en 2026.</p>
 </div>
</div></section>

<section class="duo" id="ouvert">
 <figure class="ph" style="margin:0;--pos:57% center;--posm:55% center;background-image:url(ensemble.jpg),{FALLBACK}" role="img" aria-label="Sur la plage, deux accompagnateurs poussent en courant le fauteuil de plage d'un athlète handisport"><figcaption>Sur la plage, avec les athlètes handisport</figcaption></figure>
 <div class="tx">
  <p class="sur">Sport, inclusion, solidarité</p>
  <h2>Un départ <em>pour chacun</em></h2>
  <p>En 2005, sept athlètes handisport prenaient le départ. En 2026, ils étaient quatre-vingts, avec un espace réservé pour se changer et se ravitailler.</p>
  <ul class="reperes">
   <li><b>Trimmersion</b><span>Depuis 2015, cinq étudiants préparent toute l'année des enfants en situation de handicap au Tri Avenir.</span></li>
   <li><b>Ensemble pour Maylis</b><span>Un run &amp; bike en duo, né en 2026 en hommage à l'ancienne trésorière de l'association. Les dons vont à l'Oncopole de Toulouse.</span></li>
   <li><b>Associations</b><span>Nourette, SPERO et Enfants Cancers Santé sont soutenues par le triathlon.</span></li>
   <li><b>Brigade verte</b><span>Des étudiants bénévoles s'occupent des déchets pendant tout le week-end.</span></li>
  </ul>
 </div>
</section>

<section class="duo inv cit" aria-label="La 40e édition vue par sa directrice">
 <figure class="ph" style="margin:0;--pos:center 22%;--posm:center 20%;background-image:url(arrivee.jpg),{FALLBACK}" role="img" aria-label="Trois concurrents franchissent ensemble la ligne d'arrivée, bras levés, sous les confettis"><figcaption>Sur la ligne d'arrivée</figcaption></figure>
 <div class="tx">
  <blockquote>
   <p>« Atteindre la 40<sup>e</sup> édition est une étape particulièrement symbolique ! »</p>
   <footer><b>Juliette Berlivet</b>, directrice de l'événement, à l'annonce des dates par Audencia le 16 novembre 2026</footer>
  </blockquote>
 </div>
</section>

<section class="sec hist" id="editions"><div class="w">
 <p class="sur">Depuis 1988</p>
 <h2>Quarante éditions <em>sur le remblai</em></h2>
 <p class="intro">D'une promotion à l'autre, les étudiants d'Audencia se transmettent l'organisation. Quelques dates jusqu'à la quarantième.</p>
 <ol class="frise">
  <li><b>1988</b><span>Première édition : 350 athlètes, deux courses.</span></li>
  <li><b>1997</b><span>Le tri-relais entre au programme.</span></li>
  <li><b>2005</b><span>Les premiers athlètes handisport prennent le départ.</span></li>
  <li><b>2009</b><span>Création du challenge étudiant.</span></li>
  <li><b>2015</b><span>Naissance de Trimmersion, pour les enfants en situation de handicap.</span></li>
  <li><b>2020</b><span>La 33<sup>e</sup> édition est annulée, pandémie oblige.</span></li>
  <li><b>2026</b><span>39<sup>e</sup> édition : près de 9 000 participants et le premier run &amp; bike solidaire.</span></li>
  <li class="k"><b>2027</b><span>La 40<sup>e</sup>, les 25 et 26 septembre.</span></li>
 </ol>
</div></section>

<section class="sec prat-s" id="pratique"><div class="w">
 <p class="sur">Infos pratiques</p>
 <h2>Venir, se garer, <em>s'équiper</em></h2>
 <p class="intro">Les repères de l'édition 2026, pour préparer son week-end. Les horaires de retrait des dossards 2027 sont à confirmer.</p>
 <div class="prat">
  <div><h3>En train</h3><p>En 2026, un billet à 5 € le trajet permettait de rejoindre La Baule depuis toutes les gares des Pays de la Loire, sur le réseau régional Aléop. En vente trente jours avant la course.</p></div>
  <div><h3>En voiture</h3><p>Environ 45 min depuis Nantes, 4 h 30 depuis Paris. L'aéroport Nantes Atlantique est à 70 km. On ne se gare pas dans les rues qui mènent au parc à vélo.</p></div>
  <div><h3>Parkings</h3><ul><li>Ifs / Tamaris<b>840 m</b></li><li>Palais des Congrès<b>850 m</b></li><li>Agen<b>900 m</b></li><li>Salines<b>1 km</b></li></ul><p>Distances à pied jusqu'au retrait des dossards.</p></div>
  <div><h3>Dossards</h3><p>Au secrétariat, dans le Village, avec le bon de retrait et une pièce d'identité. Un équipier peut retirer le dossard d'un autre avec son bon et sa pièce d'identité.</p></div>
  <div><h3>Louer un vélo</h3><ul><li>Guidon plat<b>50 €</b></li><li>Route loisirs<b>80 €</b></li><li>Route performance<b>120 €</b></li></ul><p>Tarifs 2026 de Velotino, vélo livré sur le triathlon. Mako loue les combinaisons néoprène.</p></div>
  <div><h3>Camping-cars</h3><p>Une aire de 16 emplacements boulevard Guy-de-Champsavin : 15 € par jour en 2026, eau et électricité comprises.</p></div>
 </div>
</div></section>

<section class="sec parts" id="partenaires"><div class="w">
 <p class="sur">Ils étaient là en 2026</p>
 <h2>Les partenaires de la 39<sup>e</sup> édition</h2>
 <div class="l">{parts_html}</div>
 <p class="m"><b>Partenaires médias :</b> Ici Pays de la Loire, Ouest-France, RTL2.</p>
</div></section>

<footer class="pied" id="contact"><div class="w">
 <div><h3>Contact</h3><p class="gm"><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{IG}">Instagram</a> · <a href="{FB}">Facebook</a> · <a href="{TT}">TikTok</a> · <a href="{LI}">LinkedIn</a></p><p><a href="{RESULTATS}">Résultats de la 39<sup>e</sup> édition</a></p></div>
 <div><h3>Organisation</h3><p>Triathlon Audencia La Baule<br>Association étudiante d'Audencia<br>8 route de la Jonelière<br>44312 Nantes</p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le 5 décembre 2026 sur triathlon-audencialabaule.com (programme et règlement 2026) et dans les communiqués d'Audencia des 20 septembre et 16 novembre 2026. Dates historiques : article « Triathlon de La Baule » de Wikipédia.</p>{credits_html}</div>
</div></footer>

{chat_html}
<script>
{{
 const T=new Date(2027,8,25),N=new Date();
 const j=Math.max(0,Math.ceil((T-new Date(N.getFullYear(),N.getMonth(),N.getDate()))/864e5));
 document.getElementById('cj').textContent=j;
}}
</script>
{chat_js}
</body></html>
'''

# espaces insécables dans le texte de la page (heures, unités), sans toucher au script de l'assistant
tete, corps = PAGE.split('</head>', 1)
corps, fin = corps.split('<div class="tz"', 1)
corps = re.sub(r'(\d) h (\d\d)', '\\1\u00a0h\u00a0\\2', corps)
corps = re.sub(r'(\d) (€|km|m|min|ans|places)(?!\w)', '\\1\u00a0\\2', corps)
corps = re.sub(r'(\d) (\d{3})\b', '\\1\u00a0\\2', corps)
PAGE = tete + '</head>' + corps + '<div class="tz"' + fin

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(PAGE)
print(OUT, len(PAGE))
