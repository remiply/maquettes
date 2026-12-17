"""Maquette Trail des Millevaches Monédières (Bugeat Treignac Athlé, Corrèze) : 16e édition, samedi 24 avril 2027, à Bugeat.
Vrai site à cinq pages : accueil (index.html), les courses (courses.html), infos et inscriptions (infos.html),
l'association (association.html), contact (contact.html). En-tête, pied de page, bandeau maquette et assistant identiques partout.
Mise en page propre : site clair (papier, noir et orange du logo du trail), titres en Josefin Sans. L'accueil repose sur
« l'échelle des distances » : une barre par épreuve, proportionnelle aux kilomètres, avec la fourche des formats à deux distances.
Sources, relevées le 17 décembre 2026 sur mmrt.fr : la page d'accueil annonce la 16e édition (samedi 24 avril 2027, départs et
arrivées à Bugeat, inscriptions à Noël). Distances, dénivelés et tarifs sont ceux de 2026 et affichés « à confirmer ».
Les horaires et le retrait des dossards de 2026 (à Treignac) ne sont volontairement pas repris.
Photos : Wikimedia Commons (crédits dans le pied de page).
Usage : python3 _gabarit/sites/millevaches_monedieres.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'millevaches-monedieres')
SITE = 'https://mmrt.fr/'
RES = 'https://ok-time.fr/competition/trail-des-millevaches-monedieres-2026/'
FB = 'https://www.facebook.com/TrailCorreze'
MAIL = 'fdesproges@orange.fr'
TEL = '06 70 72 60 61'
RELEVE = '17 décembre 2026'


def fill(tpl, **kw):
    for k, v in kw.items():
        tpl = tpl.replace('{{' + k + '}}', v)
    return tpl


# Les quatre épreuves. Chiffres de l'édition 2026, à confirmer pour 2027. w = largeur de la barre (km / 57), w2 = variante longue.
F = [
    dict(id='olympic', nm='Olympic Trail Alain Mimoun', genre='Trail long', km='57', dp='2 400 m', eur='38 €', col='#E4531F', w='100', w2='',
         txt="Le parcours emblématique du trail. « Olympic » en hommage à Alain Mimoun, champion olympique du marathon à Melbourne en 1956, qui vivait à Bugeat. En 2026, il enchaînait les puys des Monédières, dont le Suc au May et le Puy de la Monédière."),
    dict(id='sources', nm='Trail des 1000 Sources', genre='Trail', km='22 ou 30', dp='700 ou 1 200 m', eur='27 €', col='#7A4B8C', w='38.6', w2='52.6',
         txt="Son nom renvoie à l'Espace 1000 Sources, le centre d'entraînement de Bugeat créé par Alain Mimoun. En 2026, une seule inscription suffisait : on choisissait entre 22 et 30 km en cours de route."),
    dict(id='cross', nm='Cross Country', genre='Trail court', km='9 ou 14', dp='320 ou 530 m', eur='15 €', col='#3F6B4A', w='15.8', w2='24.6',
         txt="Le format court, pour goûter aux chemins du plateau. En 2026, même principe que sur le Trail des 1000 Sources : une inscription, et le choix entre 9 et 14 km en cours de route."),
    dict(id='rando', nm='Randonnée et marche nordique', genre='Sans chrono', km='13', dp='300 m', eur='9 €', col='#B98A2B', w='22.8', w2='',
         txt="Treize kilomètres à marcher, bâtons ou non. « Une rando qui se mérite », disait le site en 2026, avec une collation offerte à l'arrivée."),
]

chat_css, chat_html, chat_js = block(dict(
    acc='#D9480F', acc1='#F0703A', acc2='#9C2F06', ink='#17140F', bg='#FAF7F2', rgb='217,72,15',
    ini='MMT', font="'Source Sans 3',system-ui,sans-serif", bottom=24,
    tz='Une question sur le trail ?', small='Samedi 24 avril 2027 · Bugeat', title='Millevaches Monédières',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail des Millevaches Monédières</strong>.</p><p>Date, distances, inscriptions, lieu de départ… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'organisation. En attendant : " + MAIL + " ou " + TEL + ".",
    Q=[["📅 Date", "C'est quand ?"], ["🏃 Les distances", "Quelles sont les distances ?"], ["📝 Inscriptions", "Quand ouvrent les inscriptions ?"],
       ["📍 Lieu", "Où est le départ ?"], ["💶 Tarifs", "Quels sont les tarifs ?"], ["🥇 Alain Mimoun", "Pourquoi Alain Mimoun ?"], ["🥾 Rando", "Et la randonnée ?"]],
    R=[
        [['tarif', 'prix', 'cout', '€', 'euro', 'payer', 'combien'], "Les tarifs 2027 ne sont pas encore annoncés. En 2026 : Olympic Trail 57 km : 38 € · Trail des 1000 Sources : 27 € · Cross Country : 15 € · randonnée et marche nordique : 9 €. À confirmer pour 2027."],
        [['inscri', 'engag', 'ok-time', 'oktime', 'noel', 'ouvr'], "L'organisation annonce l'ouverture des inscriptions 2027 à Noël. En 2026, elles se faisaient en ligne chez OK-Time, sans inscription sur place."],
        [['horaire', 'heure', 'programme', 'retrait', 'dossard'], "Les horaires et le retrait des dossards de l'édition 2027 ne sont pas encore publiés. Ils changeront par rapport à 2026, puisque les départs et les arrivées se font à Bugeat."],
        [['mimoun', 'olympique', 'melbourne', 'pourquoi', 'histoire', '1000 sources', 'mille sources'], "Alain Mimoun, champion olympique du marathon à Melbourne en 1956, vivait à Bugeat. Il y avait trouvé ses terrains d'entraînement et y a créé l'Espace 1000 Sources. L'Olympic Trail porte son nom, et le Trail des 1000 Sources celui du centre."],
        [['quand', 'date', '2027', 'quel jour', 'prochaine', 'edition'], "La 16e édition a lieu le samedi 24 avril 2027. Départs et arrivées à Bugeat, en Corrèze."],
        [["c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'adresse', 'bugeat', 'treignac', 'venir', 'acces', 'depart', 'arrivee'], "En 2027, les départs et les arrivées se font à Bugeat (19170), sur le plateau de Millevaches. En 2026, ils avaient lieu à Treignac."],
        [['rando', 'marche', 'nordique'], "Une randonnée, ouverte à la marche nordique : 13 km et 300 m de dénivelé positif en 2026 (9 €). À confirmer pour 2027."],
        [['57', 'olympic', 'long', 'grand'], "L'Olympic Trail Alain Mimoun : 57 km et 2 400 m de dénivelé positif en 2026 (38 €). À confirmer pour 2027."],
        [['22', '30', 'sources'], "Le Trail des 1000 Sources : 22 ou 30 km, 700 ou 1 200 m de dénivelé positif en 2026 (27 €). À confirmer pour 2027."],
        [['cross', '9 km', '9km', '14', 'court', 'petit'], "Le Cross Country : 9 ou 14 km, 320 ou 530 m de dénivelé positif en 2026 (15 €). À confirmer pour 2027."],
        [['ravit', 'autonom', 'materiel', 'equipement', 'niveau', 'difficile', 'debutant'], "En 2026, le trail était prévu pour être couru en semi-autonomie, et le site le réservait aux coureurs entraînés. Le règlement 2027 n'est pas encore publié."],
        [['reglement', 'certificat', 'pps', 'licence', 'medical', 'barriere'], "Le règlement de l'édition 2027 n'est pas encore publié. Pour une question précise : " + MAIL + "."],
        [['parcours', 'trace', 'gpx', 'denivele', 'puy', 'suc'], "Les parcours 2027 ne sont pas encore publiés : avec le départ à Bugeat, ils peuvent changer. Dénivelés 2026 : 2 400 m (57 km), 700 ou 1 200 m (22 ou 30 km), 320 ou 530 m (9 ou 14 km), 300 m (rando)."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'], "Quatre épreuves en 2026, à confirmer pour 2027 : l'Olympic Trail Alain Mimoun (57 km), le Trail des 1000 Sources (22 ou 30 km), le Cross Country (9 ou 14 km) et une randonnée et marche nordique de 13 km."],
        [['resultat', 'classement', 'chrono'], "Les résultats de l'édition 2026 sont en ligne chez OK-Time : le lien est sur la page « Infos et inscriptions »."],
        [['benevole', 'partenaire', 'sponsor', 'aider'], "Le trail est porté par l'association Bugeat Treignac Athlé, ses bénévoles et ses partenaires. Pour donner un coup de main : " + MAIL + " ou " + TEL + "."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler', 'organisat', 'facebook'], "L'organisation : " + MAIL + ", " + TEL + ". Association Bugeat Treignac Athlé, 8 rue de la République, 19170 Bugeat."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail des Millevaches Monédières."],
    ]))

CSS = r'''
:root{--papier:#FAF7F2;--papier2:#F1ECE3;--encre:#17140F;--gris:#655E54;--or:#E4531F;--or2:#B83D10;--trait:rgba(23,20,15,.14);--f:'Source Sans 3',system-ui,sans-serif;--ft:'Josefin Sans','Source Sans 3',system-ui,sans-serif}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--papier);color:var(--encre);font:18px/1.6 var(--f)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--ft);font-weight:700;line-height:1.02;margin:0;letter-spacing:-.01em;text-wrap:balance}
.w{max-width:1180px;margin:0 auto;padding:0 32px}
.maq{background:var(--encre);color:#EFE9DF;font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:#FFB08F}
/* en-tête */
.top{position:sticky;top:0;z-index:15;background:rgba(250,247,242,.95);backdrop-filter:blur(8px);border-bottom:1px solid var(--trait)}
.top .w{display:flex;align-items:center;gap:24px;min-height:74px}
.logo{text-decoration:none;display:flex;align-items:center;gap:12px}
.logo svg{width:44px;height:38px;flex:none}
.logo span{display:flex;flex-direction:column;line-height:1}
.logo small{font:600 11.5px/1 var(--f);letter-spacing:.2em;text-transform:uppercase}
.logo b{font:600 23px/1.05 var(--ft);color:var(--or2);white-space:nowrap;margin-top:4px}
.nav{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:2px}
.nav a{display:block;text-decoration:none;font:600 16px/1 var(--f);padding:11px 13px;border-radius:8px;white-space:nowrap}
.nav a:hover{background:var(--papier2)}
.nav a[aria-current=page]{background:var(--encre);color:var(--papier)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:0 26px;border-radius:8px;background:var(--or);color:var(--encre);text-decoration:none;font:700 17px/1 var(--f);border:0;transition:filter .15s,background .15s}
.btn:hover{filter:brightness(1.07)}
.btn.n{background:var(--encre);color:var(--papier)}
.btn.l{background:transparent;color:inherit;box-shadow:inset 0 0 0 2px currentColor}
.btn.l:hover{filter:none;background:rgba(127,127,127,.14)}
.kick{font:700 14px/1.3 var(--f);letter-spacing:.18em;text-transform:uppercase;color:var(--or2);margin:0 0 16px}
/* accueil : héros */
.hero{position:relative;background:#2A2A22 url(hero.jpg) 50% 62%/cover no-repeat;color:#fff}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,15,10,.86) 0%,rgba(18,15,10,.6) 48%,rgba(18,15,10,.12) 100%)}
.hero .w{position:relative;padding-top:84px;padding-bottom:84px;min-height:640px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:40px;align-items:end}
.hero .kick{color:#FFB08F}
.hero h1{font-size:clamp(52px,7.6vw,106px);font-weight:700}
.hero h1 span{display:block;color:#FF8A5C}
.hero .date{font:600 clamp(24px,2.8vw,34px)/1.15 var(--ft);margin:26px 0 8px}
.hero .lead{font-size:20px;max-width:31em;margin:0 0 30px;color:#F1ECE3}
.acts{display:flex;gap:12px;flex-wrap:wrap}
.jx{background:var(--papier);color:var(--encre);border-radius:14px;padding:20px 24px 16px;text-align:center;min-width:190px;align-self:start;margin-top:8px}
.jx small{display:block;font:700 12.5px/1.2 var(--f);letter-spacing:.16em;text-transform:uppercase;color:var(--gris)}
.jx b{display:block;font:700 76px/1 var(--ft);color:var(--or2);margin:10px 0 0}
.jx span{font:600 15px/1.2 var(--f)}
/* bandeau d'état */
.etat{background:var(--encre);color:var(--papier)}
.etat .w{display:flex;align-items:center;gap:16px 28px;flex-wrap:wrap;padding-top:22px;padding-bottom:22px}
.etat p{margin:0;flex:1;min-width:260px}
.etat p small{display:block;color:#B9B0A2;font-size:14.5px}
.pst{display:inline-flex;align-items:center;gap:8px;font:700 13px/1 var(--f);letter-spacing:.08em;text-transform:uppercase;padding:9px 13px;border-radius:999px;background:rgba(250,247,242,.12);white-space:nowrap}
.pst::before{content:"";width:9px;height:9px;border-radius:50%;background:#F2B544}
/* sections */
.sec{padding:96px 0}
.sec.alt{background:var(--papier2)}
.sh{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 48px;align-items:end;margin-bottom:44px}
.sh h2{font-size:clamp(38px,4.6vw,60px)}
.sh p{margin:0;color:var(--gris);max-width:32em}
.conf{display:inline-block;font:700 12px/1 var(--f);letter-spacing:.1em;text-transform:uppercase;padding:6px 9px;border-radius:6px;background:#FCE9C8;color:#7A4E00;white-space:nowrap}
/* accueil : l'échelle des distances */
.ech{list-style:none;margin:0;padding:0;border-top:2px solid var(--encre)}
.ech li{border-bottom:1px solid var(--trait)}
.ech a{display:grid;grid-template-columns:230px minmax(0,1fr) 190px;gap:10px 32px;align-items:center;padding:26px 0;text-decoration:none;transition:background .15s}
.ech a:hover{background:rgba(23,20,15,.04)}
.ech .km{font:700 64px/.9 var(--ft);color:var(--c);white-space:nowrap}
.ech .km small{font:600 20px/1 var(--ft);color:var(--encre);margin-left:6px}
.ech .km em{font:600 26px/1 var(--ft);font-style:normal;color:var(--encre);margin:0 6px}
.ech h3{font-size:25px;font-weight:600}
.ech .g{font:700 12.5px/1 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--gris);display:block;margin-bottom:8px}
.bar{display:block;position:relative;height:12px;margin-top:16px;background:rgba(23,20,15,.08);border-radius:6px}
.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:var(--c)}
.bar i.v{opacity:.38}
.ech .d{text-align:right;font-size:16px;color:var(--gris)}
.ech .d b{display:block;font:700 22px/1.1 var(--ft);color:var(--encre);white-space:nowrap}
.leg{display:flex;gap:10px 26px;flex-wrap:wrap;align-items:center;margin:22px 0 0;font-size:15.5px;color:var(--gris)}
/* accueil : Mimoun */
.mim{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:64px;align-items:center}
.mim figure{margin:0}
.mim img{border-radius:6px;width:100%;aspect-ratio:5/4;object-fit:cover}
.mim figcaption,.cap{font-size:14px;color:var(--gris);margin-top:10px}
.mim h2{font-size:clamp(36px,4.4vw,56px);margin-bottom:22px}
.mim .an{font:700 clamp(80px,11vw,150px)/.8 var(--ft);color:var(--or);display:block;margin-bottom:18px;letter-spacing:-.03em}
.mim p{margin:0 0 14px;max-width:32em}
/* bandeau Bugeat */
.band{position:relative;background:#2A2A22 url(bugeat.jpg) center 46%/cover no-repeat;color:#fff}
.band::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,15,10,.3),rgba(18,15,10,.82))}
.band .w{position:relative;padding-top:210px;padding-bottom:64px;display:flex;justify-content:space-between;align-items:end;gap:24px 40px;flex-wrap:wrap}
.band h2{font-size:clamp(40px,5.6vw,76px)}
.band p{margin:14px 0 0;max-width:30em;font-size:19px;color:#F1ECE3}
/* en-tête des pages intérieures */
.ph{position:relative;background:#2A2A22 center/cover no-repeat;color:#fff}
.ph::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,15,10,.86),rgba(18,15,10,.55) 62%,rgba(18,15,10,.3))}
.ph .w{position:relative;padding-top:92px;padding-bottom:68px}
.ph .kick{color:#FFB08F}
.ph h1{font-size:clamp(46px,6.6vw,88px)}
.ph p:not(.kick){margin:18px 0 0;max-width:34em;font-size:20px;color:#F1ECE3}
/* les courses */
.avis{display:flex;gap:16px;align-items:flex-start;background:#FCE9C8;color:#4A3000;border-radius:10px;padding:18px 22px;margin-bottom:44px}
.avis b{white-space:nowrap}
.avis p{margin:0}
.fiche{display:grid;grid-template-columns:280px minmax(0,1fr);border-top:2px solid var(--encre);padding:36px 0 40px;gap:0 48px;scroll-margin-top:96px}
.fiche .c .g{font:700 12.5px/1 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--gris)}
.fiche .c .km{display:block;font:700 104px/.86 var(--ft);color:var(--c);margin-top:14px;letter-spacing:-.02em}
.fiche .c .km em{display:block;font:600 24px/1.3 var(--ft);font-style:normal;color:var(--encre);letter-spacing:0}
.fiche .c .km small{font:600 26px/1 var(--ft);color:var(--encre);margin-left:6px;letter-spacing:0}
.fiche h2{font-size:clamp(30px,3.4vw,42px)}
.fiche .b>p{margin:14px 0 24px;max-width:38em}
.dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin:0;border-top:1px solid var(--trait)}
.dl div{padding:16px 18px 4px 0}
.dl dt{font:700 12.5px/1.2 var(--f);letter-spacing:.12em;text-transform:uppercase;color:var(--gris)}
.dl dd{margin:8px 0 0;font:700 25px/1.1 var(--ft)}
.dl dd small{display:block;font:400 14.5px/1.3 var(--f);color:var(--gris);margin-top:6px}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.box{background:#fff;border-radius:10px;padding:28px 28px 26px;box-shadow:0 1px 0 var(--trait),0 0 0 1px var(--trait)}
.box h3{font-size:26px;margin-bottom:14px}
.box p{margin:0 0 10px}
.box ul{margin:0;padding-left:20px}
.box li{margin-bottom:8px}
.box li::marker{color:var(--or)}
.note{font-size:15px;color:var(--gris);margin:20px 0 0}
.pic{margin:0}
.pic img{width:100%;aspect-ratio:21/9;object-fit:cover;border-radius:6px}
/* infos */
.insc{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:48px;align-items:start}
.gros{font:700 clamp(34px,4.2vw,54px)/1.05 var(--ft);margin:0 0 18px}
.gros span{color:var(--or2)}
.tbw{overflow-x:auto;border-radius:10px;background:#fff;box-shadow:0 0 0 1px var(--trait)}
.tb{width:100%;border-collapse:collapse;font-size:16.5px;min-width:520px}
.tb th{text-align:left;font:700 12.5px/1.2 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris);padding:14px 18px;border-bottom:1px solid var(--trait)}
.tb td{padding:14px 18px;border-bottom:1px solid var(--trait);vertical-align:middle;white-space:nowrap}
.tb td:first-child{white-space:normal}
.tb th{white-space:nowrap}
.tb tr:last-child td{border-bottom:0}
.tb td b{font:700 19px/1.15 var(--ft)}
.tb td i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:10px}
.lieu{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
.lieu figure{margin:0}
.lieu img{border-radius:6px;width:100%;aspect-ratio:4/3;object-fit:cover}
.lieu h2{font-size:clamp(36px,4.4vw,56px);margin-bottom:18px}
.att{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.att li{background:#fff;border-radius:10px;padding:22px;box-shadow:0 0 0 1px var(--trait)}
.att b{display:block;font:700 22px/1.15 var(--ft);margin:12px 0 6px}
.att span.t{color:var(--gris);font-size:16px}
/* association */
.cit{font:600 clamp(28px,3.6vw,46px)/1.2 var(--ft);margin:0;max-width:22em;text-wrap:balance}
.cit span{color:var(--or2)}
.part{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--trait);border:1px solid var(--trait);border-radius:10px;overflow:hidden}
.part li{background:#fff;padding:20px 22px;min-height:98px}
.part b{display:block;font:700 20px/1.2 var(--ft)}
.part span{display:block;color:var(--gris);font-size:15.5px;margin-top:5px}
.part a{text-decoration:none}
.part a:hover b{color:var(--or2)}
/* contact */
.ct{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:48px;align-items:start}
.carte{background:var(--encre);color:var(--papier);border-radius:12px;padding:38px 36px}
.carte .kick{color:#FFB08F}
.carte h2{font-size:clamp(30px,3.6vw,44px)}
.carte .ml{display:block;font:700 clamp(24px,3vw,36px)/1.15 var(--ft);margin:22px 0 4px;word-break:break-word;text-decoration:none;color:#FF8A5C}
.carte .ml+.ml{margin-top:6px;color:var(--papier)}
.carte p{margin:18px 0 0;color:#D9D1C4}
.carte .acts{margin-top:24px}
.qr{display:grid;gap:12px}
.qr a{display:block;text-decoration:none;background:#fff;border-radius:10px;padding:18px 20px;box-shadow:0 0 0 1px var(--trait);transition:box-shadow .15s}
.qr a:hover{box-shadow:0 0 0 2px var(--encre)}
.qr b{display:block;font:700 19px/1.25 var(--f)}
.qr span{color:var(--gris);font-size:16px}
/* pied */
footer{background:var(--encre);color:#D9D1C4;padding:64px 0 116px;font-size:16px}
footer .w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}
footer h3{font:700 13.5px/1 var(--f);letter-spacing:.16em;text-transform:uppercase;color:#FFB08F;margin:0 0 16px}
footer p{margin:0 0 8px}
footer .small{font-size:13.5px;color:#A89F91;line-height:1.55}
@media(max-width:1020px){
 .hero .w{grid-template-columns:minmax(0,1fr);min-height:0}
 .jx{margin:0;justify-self:start;display:flex;align-items:baseline;gap:12px;padding:14px 20px;min-width:0;text-align:left}
 .jx b{font-size:46px;margin:0}
 .jx{max-width:calc(100% - 84px)}
 .sh,.mim,.insc,.lieu,.ct{grid-template-columns:minmax(0,1fr);gap:28px}
 .ech a{grid-template-columns:190px minmax(0,1fr)}
 .ech .d{grid-column:2;text-align:left}
 .ech .d b{display:inline;margin-right:10px}
 .fiche{grid-template-columns:220px minmax(0,1fr);gap:0 32px}
 .fiche .c .km{font-size:84px}
 .att{grid-template-columns:minmax(0,1fr)}
 .part{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:760px){
 body{font-size:17px}
 .w{padding:0 18px}
 .top .w{flex-wrap:wrap;gap:8px 16px;min-height:0;padding-top:12px;padding-bottom:10px}
 .logo svg{width:36px;height:31px}
 .logo b{font-size:20px}
 .nav{margin:0 -18px;padding:0 18px;width:calc(100% + 36px);overflow-x:auto;scrollbar-width:none;gap:2px}
 .nav::-webkit-scrollbar{display:none}
 .nav a{font-size:14.5px;padding:9px 8px}
 .nav a span{display:none}
 .hero{background-position:58% 60%}
 .hero::before{background:linear-gradient(180deg,rgba(18,15,10,.5) 0%,rgba(18,15,10,.82) 100%)}
 .hero .w{padding-top:56px;padding-bottom:48px;gap:28px}
 .hero .lead{font-size:18px}
 .acts .btn{flex:1;min-width:200px}
 .sec{padding:62px 0}
 .sh{margin-bottom:28px}
 .ech a{grid-template-columns:minmax(0,1fr);padding:22px 0;gap:10px}
 .ech .km{font-size:52px}
 .ech .d{grid-column:1}
 .band .w{padding-top:150px;padding-bottom:44px}
 .ph .w{padding-top:56px;padding-bottom:44px}
 .ph p:not(.kick){font-size:18px}
 .avis{flex-direction:column;gap:6px}
 .fiche{grid-template-columns:minmax(0,1fr);padding:28px 0 32px}
 .fiche .c{margin-bottom:18px}
 .fiche .c .km{font-size:72px}
 .dl{grid-template-columns:minmax(0,1fr)}
 .dl div{border-bottom:1px solid var(--trait);padding:12px 0}
 .two,.part{grid-template-columns:minmax(0,1fr)}
 .tb{min-width:0;font-size:15px}
 .tb th,.tb td{padding:12px 9px;white-space:normal}
 .tb th:first-child,.tb td:first-child{padding-left:14px}
 .tb td b{font-size:16.5px}
 .tb td i{margin-right:6px}
 .tb th:nth-child(3),.tb td:nth-child(3){display:none}
 .tb td:nth-child(n+2){white-space:nowrap}
 .part li{min-height:0}
 .pic img{aspect-ratio:4/3}
 .carte{padding:28px 22px}
 footer .w{grid-template-columns:minmax(0,1fr);gap:28px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

NAV = [('index.html', 'Accueil'), ('courses.html', 'Les courses'), ('infos.html', 'Infos<span> et inscriptions</span>'),
       ('association.html', "L'association"), ('contact.html', 'Contact')]

COUNT_JS = '''<script>
{
 const T=Date.parse('2027-04-24T00:00:00+02:00');
 const j=Math.max(0,Math.ceil((T-Date.now())/864e5));
 document.getElementById('cj').textContent=j;
}
</script>'''

PAGE = '''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{{titre}} · Trail des Millevaches Monédières 2027 : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@600;700&family=Source+Sans+3:wght@400;600;700&display=swap">
<style>{{css}}</style></head><body>

<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Trail des Millevaches Monédières. Ce n'est pas le site officiel.</span><a href="{{site}}">Site actuel du trail</a></div>

<header class="top"><div class="w">
 <a class="logo" href="index.html" aria-label="Trail des Millevaches Monédières, accueil">
  <svg viewBox="0 0 44 38" aria-hidden="true"><path d="M2 36 9 8l6 20 7-26 7 26 6-20 7 28" fill="none" stroke="#17140F" stroke-width="3.4" stroke-linejoin="miter" stroke-linecap="square"/></svg>
  <span><small>Trail</small><b>Millevaches Monédières</b></span></a>
 <ul class="nav">{{nav}}</ul>
</div></header>
{{corps}}
<footer><div class="w">
 <div><h3>L'organisation</h3><p>Association Bugeat Treignac Athlé</p><p>8 rue de la République, 19170 Bugeat</p><p><a href="mailto:{{mail}}">{{mail}}</a></p><p><a href="tel:+33670726061">{{tel}}</a></p></div>
 <div><h3>Liens</h3><p><a href="{{res}}">Résultats 2026 chez OK-Time</a></p><p><a href="{{fb}}">Page Facebook</a></p><p><a href="{{site}}">Site actuel du trail</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le {{releve}} sur mmrt.fr. Distances, dénivelés et tarifs sont ceux de l'édition 2026, à confirmer pour 2027.</p>
 <p class="small">Photos, Wikimedia Commons : bruyère et granit sur le plateau de Millevaches et ruisseau près de la tourbière du Longeyroux, Avocat jean (CC BY-SA 4.0) ; plateau de Millevaches et Monédières vers Chaumeil, Babsy (CC BY-SA 3.0) ; panorama de Bugeat, René Hourdry (CC BY-SA 4.0).</p></div>
</div></footer>
{{chat_html}}
{{extra_js}}
{{chat_js}}
</body></html>
'''


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    return fill(PAGE, titre=titre, css=CSS + chat_css, site=SITE, nav=nav, corps=corps, mail=MAIL, tel=TEL, res=RES, fb=FB,
                releve=RELEVE, chat_html=chat_html, extra_js=extra_js, chat_js=chat_js)


def km_html(v):
    return v['km'].replace(' ou ', '<em>ou</em>') + '<small>km</small>'


# ---------- accueil ----------
ech = ''.join(fill('''<li><a href="courses.html#{{id}}" style="--c:{{col}}">
 <span class="km">{{kmh}}</span>
 <span><span class="g">{{genre}}</span><h3>{{nm}}</h3>
  <span class="bar" aria-hidden="true">{{v}}<i style="width:{{w}}%"></i></span></span>
 <span class="d"><b>{{dp}}</b>de dénivelé positif</span>
</a></li>
''', kmh=km_html(v), v=('<i class="v" style="width:%s%%"></i>' % v['w2']) if v['w2'] else '', **{k: v[k] for k in ('id', 'col', 'genre', 'nm', 'w', 'dp')}) for v in F)

ACCUEIL = fill('''
<section class="hero"><div class="w">
 <div>
  <p class="kick">16e édition · Bugeat, Corrèze</p>
  <h1>Trail des Millevaches <span>Monédières</span></h1>
  <p class="date">Samedi 24 avril 2027</p>
  <p class="lead">Du plateau de Millevaches aux puys des Monédières, sur les terres d'entraînement d'Alain Mimoun. Départs et arrivées à Bugeat.</p>
  <div class="acts"><a class="btn" href="courses.html">Voir les courses</a><a class="btn l" href="infos.html">Infos et inscriptions</a></div>
 </div>
 <div class="jx" aria-label="Nombre de jours avant le trail"><small>Rendez-vous dans</small><b id="cj">–</b><span>jours</span></div>
</div></section>

<div class="etat"><div class="w">
 <span class="pst">Inscriptions à Noël</span>
 <p>L'organisation annonce l'ouverture des inscriptions 2027 à Noël.<small>Annonce relevée le {{releve}} sur le site du trail.</small></p>
 <a class="btn l" href="infos.html#inscriptions">En savoir plus</a>
</div></div>

<section class="sec"><div class="w">
 <div class="sh"><h2>Quatre épreuves, de 9 à 57 km</h2><p>Les distances et les dénivelés sont ceux de l'édition 2026. Ils restent à confirmer pour 2027, où tout part de Bugeat.</p></div>
 <ul class="ech">
{{ech}} </ul>
 <p class="leg"><span class="conf">À confirmer pour 2027</span><span>Barre claire : la variante longue des formats à deux distances.</span></p>
</div></section>

<section class="sec alt"><div class="w">
 <div class="mim">
  <div>
   <span class="an">1956</span>
   <h2>Sur les chemins d'Alain Mimoun</h2>
   <p>Alain Mimoun vivait à Bugeat. Champion olympique du marathon à Melbourne en 1956, il avait trouvé ici ses terrains d'entraînement.</p>
   <p>Le trail lui rend hommage : la grande boucle s'appelle l'Olympic Trail Alain Mimoun, et le Trail des 1000 Sources porte le nom du centre d'entraînement qu'il a créé à Bugeat, l'Espace 1000 Sources.</p>
   <div class="acts" style="margin-top:24px"><a class="btn n" href="courses.html#olympic">L'Olympic Trail, 57 km</a></div>
  </div>
  <figure><img src="sources.jpg" alt="Un ruisseau serpente entre les herbes hautes et la bruyère en fleur, sous un ciel d'été" width="1900" height="1268"><figcaption>Un ruisseau près de la tourbière du Longeyroux, sur le plateau de Millevaches.</figcaption></figure>
 </div>
</div></section>

<section class="band"><div class="w">
 <div><h2>En 2027, tout part de Bugeat</h2><p>Les départs et les arrivées de la 16e édition se font à Bugeat, au pied du plateau de Millevaches.</p></div>
 <a class="btn" href="infos.html#bugeat">Venir à Bugeat</a>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Une question ?</h2><p>L'assistant en bas à droite répond tout de suite. Pour le reste, l'organisation répond par mail ou par téléphone.</p></div>
 <div class="acts"><a class="btn n" href="contact.html">Contacter l'organisation</a><a class="btn l" href="association.html">Découvrir l'association</a></div>
</div></section>
''', releve=RELEVE, ech=ech)

# ---------- les courses ----------
fiches = ''.join(fill('''<article class="fiche" id="{{id}}" style="--c:{{col}}">
 <div class="c"><span class="g">{{genre}}</span><span class="km">{{kmh}}</span></div>
 <div class="b">
  <h2>{{nm}}</h2>
  <p>{{txt}}</p>
  <dl class="dl">
   <div><dt>Distance</dt><dd>{{km}} km<small>édition 2026</small></dd></div>
   <div><dt>Dénivelé positif</dt><dd>{{dp}}<small>édition 2026</small></dd></div>
   <div><dt>Tarif</dt><dd>{{eur}}<small>édition 2026</small></dd></div>
  </dl>
 </div>
</article>
''', kmh=km_html(v), **{k: v[k] for k in ('id', 'col', 'genre', 'nm', 'txt', 'km', 'dp', 'eur')}) for v in F)

COURSES = fill('''
<section class="ph" style="background-image:url(monedieres.jpg);background-position:center 55%"><div class="w">
 <p class="kick">Samedi 24 avril 2027 · Bugeat</p>
 <h1>Les courses</h1>
 <p>Un trail long de 57 km, deux formats où l'on choisit sa distance, et une randonnée ouverte à la marche nordique.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="avis"><b>À confirmer pour 2027</b><p>Les distances, dénivelés et tarifs ci-dessous sont ceux de l'édition 2026. Avec le départ à Bugeat, les parcours peuvent évoluer : l'organisation publiera ceux de 2027.</p></div>
{{fiches}}</div></section>

<section class="sec alt"><div class="w">
 <div class="sh"><h2>L'esprit du trail</h2><p>Ce que disait le site pour l'édition 2026, et ce qui n'est pas encore publié pour 2027.</p></div>
 <div class="two">
  <div class="box"><h3>En 2026</h3><ul>
   <li>Un trail prévu pour être couru en semi-autonomie.</li>
   <li>Des parcours annoncés comme réservés aux coureurs entraînés.</li>
   <li>Une seule inscription sur le Trail des 1000 Sources et le Cross Country, avec le choix de la distance en cours de route.</li>
   <li>Un chronométrage et des inscriptions confiés à OK-Time.</li>
  </ul></div>
  <div class="box"><h3>Pas encore publié pour 2027</h3><ul>
   <li>Les parcours et leurs profils au départ de Bugeat.</li>
   <li>Les horaires de départ et les barrières horaires.</li>
   <li>Les tarifs et le règlement de l'édition.</li>
   <li>Le lieu et les horaires du retrait des dossards.</li>
  </ul></div>
 </div>
 <figure class="pic" style="margin-top:44px"><img src="plateau.jpg" alt="Des vaches limousines dans une prairie, devant les forêts du plateau de Millevaches" width="1900" height="1267"><figcaption class="cap">Le plateau de Millevaches.</figcaption></figure>
</div></section>
''', fiches=fiches)

# ---------- infos et inscriptions ----------
lignes = ''.join('<tr><td><i style="background:%(col)s"></i><b>%(nm)s</b></td><td>%(km)s km</td><td>%(dp)s</td><td>%(eur)s</td></tr>' % v for v in F)

INFOS = fill('''
<section class="ph" style="background-image:url(bugeat.jpg);background-position:center 45%"><div class="w">
 <p class="kick">Avant de venir</p>
 <h1>Infos et inscriptions</h1>
 <p>Ce qui est annoncé pour la 16e édition, et ce que l'organisation doit encore publier.</p>
</div></section>

<section class="sec" id="inscriptions"><div class="w">
 <div class="insc">
  <div>
   <p class="kick">Inscriptions 2027</p>
   <p class="gros">Ouverture annoncée <span>à Noël</span></p>
   <p>L'organisation annonce l'ouverture des inscriptions de la 16e édition à Noël. Le lien sera donné sur le site du trail.</p>
   <p>En 2026, les inscriptions se faisaient en ligne chez OK-Time, et aucune n'était prise sur place.</p>
   <div class="acts" style="margin-top:22px"><a class="btn n" href="contact.html">Poser une question</a><a class="btn l" href="{{res}}">Résultats 2026</a></div>
  </div>
  <div>
   <div class="tbw"><table class="tb">
    <tr><th>Épreuve</th><th>Distance</th><th>D+</th><th>Tarif 2026</th></tr>
    {{lignes}}
   </table></div>
   <p class="note"><span class="conf">À confirmer pour 2027</span> Distances, dénivelés et tarifs de l'édition 2026, donnés à titre indicatif.</p>
  </div>
 </div>
</div></section>

<section class="sec alt" id="bugeat"><div class="w">
 <div class="lieu">
  <figure><img src="bugeat.jpg" alt="Les toits d'ardoise de Bugeat au milieu des arbres, sous un ciel bleu" width="1900" height="836"><figcaption class="cap">Bugeat, en Corrèze.</figcaption></figure>
  <div>
   <p class="kick">Le lieu</p>
   <h2>Départs et arrivées à Bugeat</h2>
   <p>La 16e édition se court le samedi 24 avril 2027 au départ de Bugeat (19170), en Corrèze, sur le plateau de Millevaches.</p>
   <p>C'est un changement par rapport à 2026, où les épreuves partaient de Treignac. Les horaires et le lieu du retrait des dossards seront donc ceux que l'organisation publiera pour 2027.</p>
  </div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Ce qu'il reste à publier</h2><p>Ces informations n'étaient pas encore en ligne le {{releve}}. Elles apparaîtront ici dès leur annonce.</p></div>
 <ul class="att">
  <li><span class="conf">À venir</span><b>Horaires des départs</b><span class="t">Et le programme de la journée à Bugeat.</span></li>
  <li><span class="conf">À venir</span><b>Retrait des dossards</b><span class="t">Lieu, jours et horaires.</span></li>
  <li><span class="conf">À venir</span><b>Parcours et règlement 2027</b><span class="t">Tracés, profils, barrières horaires et tarifs.</span></li>
 </ul>
</div></section>
''', res=RES, lignes=lignes, releve=RELEVE)

# ---------- l'association ----------
P = [
    ('Corrèze Athlé', "Le comité départemental d'athlétisme", 'http://correze.athle.org/'),
    ('Espace 1000 Sources', "Le centre sportif de Bugeat", 'https://espace1000sources.fr/'),
    ('Station Sports Nature Vézère-Monédières', 'À Treignac', 'https://sportsnature-correze.com/'),
    ('OK-Time', 'Inscriptions et chronométrage en 2026', RES),
    ('France Bleu Limousin', 'Radio', 'https://www.francebleu.fr/limousin'),
    ('Raidlight', 'Équipement de trail', 'https://raidlight.com/'),
    ('Carrière Ambiaud', '', 'https://www.carriere-ambiaud.fr/'),
    ('Chaumières MG', 'Denis Gorsse', 'http://chaumieresmg.com/'),
    ('GAEC Orlianges', '', ''),
    ('Moto Club Singlar', '', 'http://mcsinglar.blogspot.com/'),
    ('ARSC 19', 'Radiocommunications de secours de la Corrèze', ''),
    ('Club des aînés du Pays Vert', 'Générations Mouvement', ''),
]
part = ''.join('<li>%s<b>%s</b>%s%s</li>' % ('<a href="%s">' % u if u else '', n, '<span>%s</span>' % d if d else '', '</a>' if u else '') for n, d, u in P)

ASSO = fill('''
<section class="ph" style="background-image:url(plateau.jpg);background-position:center 60%"><div class="w">
 <p class="kick">Bugeat Treignac Athlé</p>
 <h1>L'association</h1>
 <p>Le trail est organisé par l'association Bugeat Treignac Athlé, avec ses bénévoles et ses partenaires.</p>
</div></section>

<section class="sec"><div class="w">
 <p class="kick">Les bénévoles</p>
 <p class="cit">Une association qui, comme elle le dit elle-même, n'existe que grâce à ses <span>inestimables bénévoles et partenaires</span>.</p>
 <div class="acts" style="margin-top:30px"><a class="btn n" href="contact.html">Proposer son aide</a></div>
</div></section>

<section class="sec alt"><div class="w">
 <div class="sh"><h2>Ils accompagnent le trail</h2><p>Les bénévoles et partenaires cités sur le site du trail pour l'édition 2026.</p></div>
 <ul class="part">{{part}}</ul>
</div></section>

<section class="sec"><div class="w">
 <div class="mim">
  <figure><img src="monedieres.jpg" alt="Les collines boisées des Monédières vues depuis un sommet, sous un ciel d'averse" width="1900" height="1267"><figcaption>Le sud des Monédières, vers Chaumeil.</figcaption></figure>
  <div>
   <p class="kick">Un nom, une histoire</p>
   <h2>Deux massifs, un champion</h2>
   <p>Le trail relie deux paysages de Corrèze : le plateau de Millevaches et le massif des Monédières.</p>
   <p>Il porte aussi la mémoire d'Alain Mimoun, champion olympique du marathon à Melbourne en 1956, qui vivait à Bugeat et y a créé le centre d'entraînement de l'Espace 1000 Sources.</p>
  </div>
 </div>
</div></section>
''', part=part)

# ---------- contact ----------
CONTACT = fill('''
<section class="ph" style="background-image:url(sources.jpg);background-position:center 60%"><div class="w">
 <p class="kick">L'organisation</p>
 <h1>Contact</h1>
 <p>Une question sur l'édition 2027, les inscriptions ou le bénévolat ? L'organisation répond par mail ou par téléphone.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="ct">
  <div class="carte">
   <p class="kick">Joindre l'organisation</p>
   <h2>Association Bugeat Treignac Athlé</h2>
   <a class="ml" href="mailto:{{mail}}">{{mail}}</a>
   <a class="ml" href="tel:+33670726061">{{tel}}</a>
   <p>8 rue de la République, 19170 Bugeat</p>
   <div class="acts"><a class="btn" href="mailto:{{mail}}?subject=Trail%20des%20Millevaches%20Mon%C3%A9di%C3%A8res%202027">Envoyer un mail</a><a class="btn l" href="{{fb}}">Page Facebook</a></div>
  </div>
  <div>
   <p class="kick">La réponse est peut-être déjà là</p>
   <div class="qr">
    <a href="infos.html#inscriptions"><b>Quand ouvrent les inscriptions ?</b><span>L'ouverture est annoncée à Noël.</span></a>
    <a href="courses.html"><b>Quelle distance choisir ?</b><span>Les quatre épreuves, de 9 à 57 km.</span></a>
    <a href="infos.html#bugeat"><b>Où est le départ ?</b><span>À Bugeat, pour toutes les épreuves.</span></a>
    <a href="{{res}}"><b>Où sont les résultats 2026 ?</b><span>En ligne, chez OK-Time.</span></a>
   </div>
  </div>
 </div>
</div></section>
''', mail=MAIL, tel=TEL, fb=FB, res=RES)

PAGES = [('index.html', 'Accueil', ACCUEIL, COUNT_JS), ('courses.html', 'Les courses', COURSES, ''),
         ('infos.html', 'Infos et inscriptions', INFOS, ''), ('association.html', "L'association", ASSO, ''),
         ('contact.html', 'Contact', CONTACT, '')]
os.makedirs(DIR, exist_ok=True)
for fichier, titre, corps, js in PAGES:
    out = page(fichier, titre, corps, js)
    open(os.path.join(DIR, fichier), 'w', encoding='utf-8').write(out)
    print(os.path.join(DIR, fichier), len(out))
