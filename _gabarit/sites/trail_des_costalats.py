"""Maquette Trail des Costalats (Mazères-Lezons, Pyrénées-Atlantiques) : 10e édition, dimanche 14 mars 2027,
et les 24 h de la Boucle du Gave dès le samedi 13 mars.
Vrai site à six pages : accueil (index.html), les épreuves (courses.html), les 24 h (24h.html), infos pratiques (infos.html),
résultats (resultats.html), contact (contact.html). En-tête, pied de page, bandeau maquette et assistant identiques partout.
Mise en page propre : noir et orange du club, empreinte de loup du logo, fond papier clair, titres en Big Shoulders Display.
L'accueil s'ouvre sur un héros en deux volets (texte sur noir, photo du départ à la frontale) puis le programme heure par heure.
Sources, relevées le 21 décembre 2026 : fiche Pyrénées Chrono de l'épreuve, règlement 2027 (PDF), affiche 2027, site trail-costalats.fr.
Quand la fiche et le règlement divergent, c'est le règlement (repris par l'affiche) qui est suivi.
Photos : édition 2026, galerie publique du club. Aucun enfant reconnaissable.
Usage : python3 _gabarit/sites/trail_des_costalats.py"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'trail-des-costalats')
V = dict(
    sign='https://in.njuko.com/trail-des-costalats-2027',
    inscrits='https://in.njuko.com/trail-des-costalats-2027/module-page?hookName=registration.front.entry-list',
    pc='https://pyreneeschrono.fr/evenement/trail-des-costalats/',
    regl='https://pyreneeschrono.fr/wp-content/uploads/2026/10/reglement-24h-du-gave-et-trail-des-costalats-2027-docx-6ad52e649e224936716751.pdf',
    site='https://trail-costalats.fr',
    insta='https://www.instagram.com/traildescostalats/',
    fb='https://www.facebook.com/TrailDesCostalats',
    mail='contact@trail-costalats.fr',
    tel='06 12 81 81 63', telh='+33612818163',
    ph26='https://drive.google.com/drive/folders/1JNuZuoVp07G37u1IiIMWq37somipQjWp',
    ph25='https://drive.google.com/drive/folders/14C4iKgzCvRH99jjZRByqp-rkuSlmZhYY',
    releve='21 décembre 2026',
)


def T(s, **kw):
    d = dict(V, **kw)
    for k, v in d.items():
        s = s.replace('{{' + k + '}}', str(v))
    return s


MAIL = V['mail']
chat_css, chat_html, chat_js = block(dict(
    acc='#C9540A', acc1='#E8650F', acc2='#8F3A05', ink='#161412', bg='#F6F2EA', rgb='201,84,10',
    ini='TDC', font="'Public Sans',system-ui,sans-serif", bottom=24,
    tz='Une question sur le trail ?', small='13 et 14 mars 2027', title='Trail des Costalats',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail des Costalats</strong>.</p><p>Épreuves, horaires, tarifs, dossards, 24 h de la Boucle du Gave… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'organisation. En attendant, vous pouvez écrire à " + MAIL + " ou appeler le 06 12 81 81 63.",
    Q=[["📅 Date", "C'est quand ?"], ["🏃 Les épreuves", "Quelles sont les épreuves ?"], ["💶 Tarifs", "Quels sont les tarifs ?"],
       ["🕛 Les 24 h", "C'est quoi les 24 h de la Boucle du Gave ?"], ["🎽 Dossards", "Où retirer mon dossard ?"],
       ["📝 Inscriptions", "Comment s'inscrire ?"], ["🔦 Matériel", "Quel matériel faut-il ?"], ["🧒 Enfants", "Y a-t-il des courses pour les enfants ?"]],
    R=[
        [['tarif', 'prix', 'cout', '€', 'euro', 'payer', 'paiement', 'gratuit', 'combien ca'],
         "Tarifs 2027 : Marathon des Coteaux 42 km : 30 € · trail 21 km : 16 € · trail 11 km : 12 € · rando 11 km : 6 € (gratuite pour les mineurs) · Costa'Kids : gratuit · 24 h de la Boucle du Gave : 80 €. Pour les trails et la rando, le prix comprend le petit-déjeuner avant le départ, les ravitaillements et la soupe à l'arrivée."],
        [['24h', '24 h', '24 heures', 'boucle du gave', 'gave', 'backyard', 'nouveaute'],
         "Les 24 h de la Boucle du Gave, c'est la nouveauté des 10 ans : une boucle de 6,75 km et 17 m de dénivelé le long du gave, un départ toutes les heures pendant 24 heures, soit 24 départs et environ 162 km au maximum. Premier départ le samedi 13 mars 2027 à 12 h 00, au complexe sportif de Mazères-Lezons. Une heure maximum par boucle, ravitaillement compris. 50 places, 80 €, à partir de 20 ans selon le règlement."],
        [['rembours', 'annul', 'desist', 'blessure'],
         "Une inscription réglée n'est remboursée que sur présentation d'un certificat médical transmis au plus tard 10 jours avant la course, soit le 4 mars 2027. En cas d'annulation de l'épreuve (sécurité, intempéries), les inscriptions ne sont pas remboursées."],
        [['transf', 'ceder', 'cession', 'revend', 'echange', 'donner mon dossard'],
         "Le transfert d'inscription est autorisé, directement sur Pyrénées Chrono. Céder son dossard autrement est interdit par le règlement."],
        [['date limite', 'jusqu', 'cloture', 'sur place', 'jour meme', 'jour j', 'dernier moment', 'trop tard'],
         "Les inscriptions en ligne sont ouvertes jusqu'au samedi 13 mars 2027 à 20 h 00. Il n'y a pas d'inscription le jour de la course, sauf pour les Costa'Kids, qui s'inscrivent uniquement sur place le dimanche."],
        [['inscri', 'engag', 'njuko', 'reserver', 'participer'],
         "Les inscriptions se font en ligne, avec Pyrénées Chrono : in.njuko.com/trail-des-costalats-2027. Elles sont ouvertes jusqu'au samedi 13 mars 2027 à 20 h 00, dans la limite des places : 300 par trail, 150 pour la rando, 50 pour les 24 h. Pas d'inscription le jour de la course, sauf pour les Costa'Kids."],
        [['retrait', 'dossard', 'epingle'],
         "Retrait des dossards le dimanche 14 mars à partir de 6 h 00, salle Marcelle Courtois, au complexe sportif (rue du 8 Mai), jusqu'à 30 minutes avant votre départ, avec une pièce d'identité. Un retrait est aussi prévu au magasin RRunning le vendredi 12 mars de 16 h à 19 h et le samedi 13 mars de 10 h à 19 h (créneaux à confirmer par le club). Pour les 24 h : samedi de 10 h à 11 h sur place. Pensez à vos épingles ou à un porte-dossard : l'organisation n'en fournit pas."],
        [['pps', 'certificat', 'licence', 'medical', 'ffa'],
         "Pour les trails et les 24 h : licence FFA (ou licence d'une autre fédération autorisant la course à pied en compétition), ou un PPS (Parcours de Prévention Santé) valide pour les non-licenciés. Aucun certificat n'est demandé pour la rando ni pour les Costa'Kids."],
        [['barriere', 'temps limite', 'delai', 'elimin', 'temps max', 'hors delai'],
         "Temps limites : 4 h pour le 11 km, 5 h pour le 21 km, 8 h pour le 42 km. Une barrière horaire est fixée à 12 h 30 au ravitaillement « haut de Rontignon » : km 11,2 du 21 km et km 32,3 du 42 km."],
        [['ravit', 'manger', 'boire', 'gobelet', 'soupe', 'dejeuner', 'repas', 'eau'],
         "Les courses sont en semi-autosuffisance. Ravitaillements : 11 km vers le km 6,6 ; 21 km vers les km 5,5 (point d'eau), 11,2 et 16,7 ; 42 km vers les km 5,5 (point d'eau), 13, 24,2, 32,3 et 37,9 ; et à l'arrivée pour tous. Petit-déjeuner avant le départ et soupe à l'arrivée. Apportez votre gobelet : il n'y a aucun gobelet jetable."],
        [['frontale', 'lampe', 'materiel', 'equipement', 'baton', 'sifflet', 'couverture', 'obligatoire', 'sac'],
         "La lampe frontale est obligatoire sur le Marathon des Coteaux (42 km). Sont conseillés : réserve d'eau, sifflet, couverture de survie, téléphone et porte-dossard. Les bâtons sont autorisés sur les trails et interdits sur les 24 h. C'est un trail hivernal : équipez-vous selon la météo."],
        [['enfant', 'kid', 'gamin', 'fille', 'fils', 'petit'],
         "Les Costa'Kids courent le dimanche 14 mars : 900 m à 11 h 45 (enfants nés de 2017 à 2019) et 1 500 m à 12 h 00 (nés de 2011 à 2016). C'est gratuit, l'inscription se fait sur place le jour même, avec une autorisation parentale signée. Pas de classement, et une médaille fabriquée par l'IME PEP 64 de Jurançon pour chaque enfant."],
        [['quel age', 'age min', 'mineur', 'categorie', 'cadet', 'junior', 'espoir', 'naissance', 'ans'],
         "Âges minimums : 11 km, cadets (nés en 2011 et avant) ; 21 km, juniors (nés en 2009 et avant) ; 42 km, espoirs (nés en 2007 et avant) ; 24 h, à partir de 20 ans selon le règlement. Pas d'âge minimum pour la rando : les mineurs sont accompagnés d'un adulte."],
        [['douche', 'vestiaire', 'consigne', 'toilette', 'sanitaire', 'wc'],
         "Vestiaires non gardés, douches et sanitaires sont à disposition sur le site de départ et d'arrivée. Des consignes gratuites sont prévues pour ceux qui viennent à vélo."],
        [['chien', 'canicross', 'animal', 'animaux'],
         "Le canicross n'est pas autorisé sur le Trail des Costalats, et les animaux sont interdits dans la base de vie des 24 h."],
        [['record', 'vainqueur', 'gagnant', 'meilleur temps'],
         "Je n'ai pas les records ni les palmarès en tête : les classements de chaque édition, de 2016 à 2025, sont en lien sur la page Résultats."],
        [['parking', 'garer', 'velo', 'covoitur', 'venir', 'acces', 'adresse', "c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'stade', 'salle', 'mazeres'],
         "Départs et arrivées au complexe sportif de Mazères-Lezons, rue du 8 Mai 1945 (64110), près de Pau. Le club encourage le covoiturage et le vélo : arceaux pour attacher son vélo, consignes gratuites et douches sur place."],
        [['recompense', 'podium', 'remise', 'lot', 'tirage', 'dotation', 'cadeau', 'medaille'],
         "Sont récompensés les 3 premiers hommes et les 3 premières femmes du 11, du 21 et du 42 km. Remise des prix vers 13 h 00, suivie d'un tirage au sort parmi tous les inscrits. Une dotation surprise est offerte à chaque participant majeur des trails. Sur les 24 h, chaque finisher (24 boucles) reçoit un lot."],
        [['resultat', 'classement', 'chrono'],
         "Le chronométrage est assuré par Pyrénées Chrono. Les résultats des éditions 2016 à 2025 sont en lien sur la page Résultats de ce site."],
        [['photo', 'image', 'video'],
         "Les photos des éditions 2025 et 2026 sont en accès libre dans les galeries du club : les liens sont sur la page Résultats."],
        [['benevole', 'aider', 'coup de main'],
         "Le trail repose sur 126 bénévoles. Pour proposer votre aide, écrivez à " + MAIL + "."],
        [['partenaire', 'sponsor'],
         "Le règlement 2027 cite Pyrénées Chrono (inscriptions et chronométrage), le magasin RRunning (retrait des dossards) et l'IME PEP 64 de Jurançon, qui fabrique les médailles des Costa'Kids et que le trail soutient financièrement."],
        [['club', 'association', 'entrainement', 'adherer', 'rejoindre', 'traileurs'],
         "Le trail est organisé par l'association Les Traileurs des Costalats, à Mazères-Lezons. Le club s'entraîne tous les mercredis à 19 h 00, au départ du stade, avec son coach Nicolas Borquet."],
        [['quand', 'date', 'quel jour', '2027', 'prochaine', 'edition'],
         "La 10e édition du Trail des Costalats a lieu le dimanche 14 mars 2027 à Mazères-Lezons (64). Les 24 h de la Boucle du Gave partent la veille, le samedi 13 mars à 12 h 00."],
        [['heure', 'horaire', 'depart', 'programme'],
         "Samedi 13 mars : premier départ des 24 h à 12 h 00. Dimanche 14 mars : 42 km à 7 h 10, 21 km à 9 h 10, 11 km à 10 h 10, rando à 10 h 15, Costa'Kids à 11 h 45 et 12 h 00, remise des prix vers 13 h 00."],
        [['rando', 'marche'],
         "La rando fait 11 km et 180 m de dénivelé positif, départ à 10 h 15 le dimanche 14 mars. Elle n'est pas chronométrée et se fait en boucle libre. 6 €, gratuite pour les mineurs (accompagnés d'un adulte), 150 places, aucun certificat demandé."],
        [['marathon', '42'],
         "Le Marathon des Coteaux : 42 km et 1 600 m de dénivelé positif, départ à 7 h 10. 30 €, 300 places, nés en 2007 et avant. Lampe frontale obligatoire, temps limite de 8 h, barrière horaire à 12 h 30 au km 32,3."],
        [['21', 'semi'],
         "Le trail de 21 km : 750 m de dénivelé positif, départ à 9 h 10. 16 €, 300 places, nés en 2009 et avant. Temps limite de 5 h, barrière horaire à 12 h 30 au km 11,2."],
        [['11', '12 km', '12km', 'court', 'debut', 'decouv'],
         "Le trail de 11 km : 300 m de dénivelé positif, départ à 10 h 10. 12 €, 300 places, nés en 2011 et avant. Temps limite de 4 h, un ravitaillement vers le km 6,6."],
        [['parcours', 'trace', 'gpx', 'denivele', 'balis', 'coteaux', 'carte'],
         "Les parcours sont entièrement balisés, sur les sentiers et les coteaux autour de Mazères-Lezons. Dénivelés : 1 600 m pour le 42 km, 750 m pour le 21 km, 300 m pour le 11 km, 180 m pour la rando. Je n'ai pas les tracés détaillés : demandez-les à " + MAIL + "."],
        [['meteo', 'pluie', 'boue', 'froid', 'hiver'],
         "C'est un trail hivernal : le règlement demande à chacun de s'équiper selon la météo du moment. En cas d'intempéries, l'organisation peut modifier le parcours ou annuler l'épreuve."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'],
         "Six rendez-vous sur le week-end : le Marathon des Coteaux (42 km, 1 600 m D+), le trail 21 km (750 m D+), le trail 11 km (300 m D+), la rando de 11 km, les Costa'Kids pour les enfants et, nouveauté 2027, les 24 h de la Boucle du Gave dès le samedi midi."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler', 'organisat', 'numero'],
         "Vous pouvez joindre Les Traileurs des Costalats à " + MAIL + " ou au 06 12 81 81 63."],
        [['merci'], "Avec plaisir ! Bonne préparation, et rendez-vous à Mazères-Lezons."],
        [['bonjour', 'salut', 'hello', 'coucou', 'bonsoir'], "Bonjour ! Posez-moi votre question sur le Trail des Costalats."],
    ]))

CSS = r'''
:root{--noir:#121110;--encre:#1C1A18;--or:#E8650F;--orf:#B94B06;--papier:#F6F2EA;--papier2:#ECE6DA;--blanc:#fff;--gris:#6A635A;--trait:rgba(18,17,16,.14);--traitc:rgba(255,255,255,.16);--f:'Public Sans',system-ui,sans-serif;--ft:'Big Shoulders Display','Arial Narrow',sans-serif}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--papier);color:var(--noir);font:17px/1.6 var(--f)}
img{max-width:100%;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--ft);font-weight:800;text-transform:uppercase;line-height:.95;margin:0;letter-spacing:.005em}
p{margin:0 0 1em}
.w{max-width:1200px;margin:0 auto;padding:0 32px}
.maq{background:#000;color:#D9D3C8;font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--or)}
/* en-tête */
.top{position:sticky;top:0;z-index:15;background:var(--noir);color:#fff}
.top .w{display:flex;align-items:center;gap:22px;min-height:72px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;flex:none}
.patte{width:38px;height:44px;background:var(--or);-webkit-mask:url(PATTE) center/contain no-repeat;mask:url(PATTE) center/contain no-repeat;flex:none}
.logo b{display:block;font:800 25px/1 var(--ft);text-transform:uppercase;letter-spacing:.02em}
.logo small{display:block;font:500 12px/1.3 var(--f);letter-spacing:.08em;text-transform:uppercase;color:#B9B2A6;margin-top:3px}
.nav{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:2px}
.nav a{display:block;text-decoration:none;font:600 15.5px/1 var(--f);padding:12px 12px;white-space:nowrap;border-bottom:3px solid transparent;color:#E9E4DB}
.nav a:hover{color:#fff;border-bottom-color:rgba(255,255,255,.35)}
.nav a[aria-current=page]{color:#fff;border-bottom-color:var(--or)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 24px;border-radius:6px;background:var(--or);color:#140B03;text-decoration:none;font:700 16.5px/1 var(--f);border:0;transition:background .15s}
.btn:hover{background:#FF7A22}
.btn.s{min-height:42px;padding:0 18px;font-size:15px;flex:none}
.btn.l{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.5)}
.btn.l:hover{background:rgba(255,255,255,.1)}
.btn.n{background:var(--noir);color:#fff}
.btn.n:hover{background:#2C2925}
.btn.o{background:transparent;color:var(--noir);box-shadow:inset 0 0 0 2px var(--noir)}
.btn.o:hover{background:rgba(18,17,16,.07)}
/* accueil : héros en deux volets */
.hero{background:var(--noir);color:#fff;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.hero .tx{padding:64px 48px 56px max(32px,calc((100vw - 1200px)/2 + 32px));display:flex;flex-direction:column;justify-content:center}
.hero .ph{position:relative;min-height:640px}
.hero .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:27% 50%}
.hero .ph span{position:absolute;left:0;bottom:0;background:var(--noir);color:#CFC8BC;font-size:13px;padding:8px 14px 6px 16px}
.kick{font:600 14px/1.3 var(--f);letter-spacing:.16em;text-transform:uppercase;color:var(--or);margin:0 0 18px}
.hero h1{font-size:clamp(64px,7.6vw,118px);font-weight:900}
.hero h1 em{font-style:normal;color:var(--or);display:block}
.hero .date{font:800 clamp(28px,3vw,42px)/1.05 var(--ft);text-transform:uppercase;margin:26px 0 8px}
.hero .lead{font-size:18.5px;color:#D9D3C8;max-width:27em;margin:0 0 28px}
.hero .lead b{color:#fff}
.acts{display:flex;gap:12px;flex-wrap:wrap}
.count{margin-top:36px;padding-top:26px;border-top:1px solid var(--traitc);display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.count p{margin:0;font:600 13px/1.4 var(--f);letter-spacing:.1em;text-transform:uppercase;color:#B9B2A6;max-width:12em}
.count div{display:flex;gap:22px}
.count span{font:500 12px/1.2 var(--f);color:#B9B2A6;text-transform:uppercase;letter-spacing:.1em}
.count b{display:block;font:800 52px/1 var(--ft);color:#fff;letter-spacing:0;font-variant-numeric:tabular-nums}
/* bandeau de chiffres */
.chif{background:var(--or);color:#140B03}
.chif .w{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.chif .w>div{padding:26px 20px 24px 0}
.chif .w>div+div{padding-left:24px;border-left:1px solid rgba(20,11,3,.25)}
.chif b{display:block;font:900 52px/1 var(--ft);text-transform:uppercase}
.chif b i,.kick i{font-style:normal;text-transform:none}
.chif span{font:600 14.5px/1.3 var(--f)}
/* sections */
.sec{padding:88px 0}
.sec.c{background:var(--blanc)}
.sec.n{background:var(--noir);color:#fff}
.sh{display:flex;justify-content:space-between;align-items:end;gap:18px 40px;flex-wrap:wrap;margin-bottom:38px}
.sh h2{font-size:clamp(42px,5vw,70px);font-weight:900}
.sh h2 em{font-style:normal;color:var(--orf)}
.sec.n .sh h2 em{color:var(--or)}
.sh p{margin:0;max-width:31em;color:var(--gris)}
.sec.n .sh p{color:#C9C2B6}
.more{font-weight:700;text-underline-offset:4px}
/* programme du week-end */
.prog{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:28px}
.jr{background:var(--blanc);border-radius:10px;padding:28px 30px 16px;border-top:6px solid var(--noir)}
.sec.c .jr{background:var(--papier)}
.jr.d{border-top-color:var(--or)}
.jr h3{font-size:34px;margin-bottom:4px}
.jr>p{color:var(--gris);font-size:15.5px;margin:0 0 12px}
.jr ol{list-style:none;margin:0;padding:0}
.jr li{display:grid;grid-template-columns:104px minmax(0,1fr);gap:14px;align-items:baseline;padding:11px 0;border-top:1px solid var(--trait)}
.jr li b{font:800 31px/1 var(--ft);white-space:nowrap}
.jr li strong{display:block;font-weight:700}
.jr li span{color:var(--gris);font-size:15.5px}
.jr li.dim b,.jr li.dim strong{font-weight:500;color:var(--gris)}
/* liste des épreuves (accueil) */
.eps{border-top:2px solid var(--noir)}
.ep{display:grid;grid-template-columns:150px minmax(0,1.5fr) repeat(3,minmax(0,.62fr)) 40px;gap:20px;align-items:center;padding:20px 0;border-bottom:1px solid var(--trait);text-decoration:none;transition:background .15s,padding .15s}
.ep:hover{background:var(--papier2);padding-left:14px;padding-right:14px}
.sec.c .ep:hover{background:var(--papier)}
.ep .km{font:900 66px/.85 var(--ft);white-space:nowrap}
.ep .km small{font:800 22px/1 var(--ft);margin-left:5px;color:var(--orf)}
.ep h3{font-size:30px}
.ep p{margin:4px 0 0;color:var(--gris);font-size:15.5px}
.ep .mb{display:none;color:var(--noir);font-weight:600;font-size:15px;margin-top:4px}
.ep dl{margin:0}
.ep dt{font:600 11.5px/1.2 var(--f);letter-spacing:.11em;text-transform:uppercase;color:var(--gris)}
.ep dd{margin:3px 0 0;font:800 25px/1.1 var(--ft)}
.ep .fl{font:800 30px/1 var(--ft);color:var(--orf);text-align:right}
.new{display:inline-block;background:var(--or);color:#140B03;font:700 11.5px/1 var(--f);letter-spacing:.1em;text-transform:uppercase;padding:5px 8px 4px;border-radius:3px;vertical-align:middle;margin-left:8px;position:relative;top:-4px}
/* bandeau photo */
.band{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);background:var(--noir);color:#fff}
.band img{width:100%;height:100%;min-height:480px;object-fit:cover;object-position:38% 50%}
.band div{padding:64px max(32px,calc((100vw - 1200px)/2 + 32px)) 64px 56px;display:flex;flex-direction:column;justify-content:center}
.band h2{font-size:clamp(40px,4.4vw,62px);font-weight:900}
.band h2 em{font-style:normal;color:var(--or)}
.band p{color:#D9D3C8;margin:20px 0 0}
/* teaser 24 h */
.t24{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:56px;align-items:center}
.cad{width:100%;max-width:340px;height:auto;display:block}
.t24 h2{font-size:clamp(44px,5.4vw,76px);font-weight:900}
.t24 h2 em{font-style:normal;color:var(--or);display:block}
.t24 .kick{margin:0 0 14px;color:var(--or);max-width:none}
.t24 p{color:#D9D3C8;max-width:35em;margin:18px 0 0}
.nums{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1px;background:var(--traitc);margin:28px 0;border:1px solid var(--traitc)}
.nums div{background:var(--noir);padding:16px 14px 14px}
.nums b{display:block;font:800 34px/1 var(--ft);color:var(--or);white-space:nowrap}
.nums span{font-size:13.5px;color:#C9C2B6;line-height:1.3;display:block;margin-top:5px}
/* partenaires */
.part{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.part div{background:var(--blanc);border-radius:10px;padding:22px 24px 8px;border-left:5px solid var(--or)}
.sec.c .part div{background:var(--papier)}
.part h3{font-size:26px;margin-bottom:8px}
.part p{font-size:15.5px;color:#3B3630}
.final{background:var(--or);color:#140B03}
.final .w{display:flex;align-items:center;justify-content:space-between;gap:22px 40px;flex-wrap:wrap;padding-top:52px;padding-bottom:52px}
.final h2{font-size:clamp(36px,4.4vw,60px);font-weight:900}
.final p{margin:8px 0 0;font-weight:500}
/* en-tête des pages intérieures */
.pt{background:var(--noir);color:#fff;display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr)}
.pt .tx{padding:60px 40px 52px max(32px,calc((100vw - 1200px)/2 + 32px));display:flex;flex-direction:column;justify-content:center}
.pt h1{font-size:clamp(54px,6.6vw,100px);font-weight:900}
.pt h1 em{font-style:normal;color:var(--or)}
.pt .kick{margin:0 0 18px;font-size:14px;color:var(--or)}
.pt p{margin:18px 0 0;font-size:19px;color:#D9D3C8;max-width:32em}
.pt .im{position:relative;min-height:330px}
.pt .im img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pt.solo{display:block}
.pt.solo .tx{padding-right:max(32px,calc((100vw - 1200px)/2 + 32px))}
/* tableau comparatif */
.tbw{overflow-x:auto;background:var(--blanc);border-radius:10px;border:1px solid var(--trait)}
.sec.c .tbw{background:var(--papier)}
.tb{width:100%;border-collapse:collapse;font-size:16px;min-width:720px}
.tb th{text-align:left;font:600 11.5px/1.2 var(--f);letter-spacing:.11em;text-transform:uppercase;color:var(--gris);padding:14px 16px;border-bottom:2px solid var(--noir)}
.tb td{padding:13px 16px;border-bottom:1px solid var(--trait);vertical-align:middle}
.tb tr:last-child td{border-bottom:0}
.tb td:first-child{font:800 22px/1.05 var(--ft);text-transform:uppercase}
.tb td:first-child a{text-decoration:none}
.tb td:first-child a:hover{color:var(--orf)}
/* fiches des épreuves */
.fiche{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);background:var(--blanc);border-radius:12px;overflow:hidden;margin-bottom:26px;scroll-margin-top:96px}
.fiche.r{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}
.fiche.r .fi{order:2}
.fiche .fi{position:relative;min-height:460px}
.fiche .fi img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fiche .b{padding:34px 36px 30px}
.fiche .g{font:600 13px/1 var(--f);letter-spacing:.14em;text-transform:uppercase;color:var(--orf);margin:0 0 10px}
.fiche h2{font-size:clamp(38px,4.2vw,58px);font-weight:900}
.fiche .b>p{margin:14px 0 20px;color:#3B3630}
.dl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:0 0 18px;border-top:2px solid var(--noir)}
.dl div{padding:12px 12px 12px 0;border-bottom:1px solid var(--trait)}
.dl dt{font:600 11.5px/1.2 var(--f);letter-spacing:.11em;text-transform:uppercase;color:var(--gris)}
.dl dd{margin:5px 0 0;font:800 26px/1.05 var(--ft)}
.dl dd small{display:block;font:500 13.5px/1.3 var(--f);color:var(--gris);margin-top:3px}
.pts{margin:0 0 22px;padding:0;list-style:none}
.pts li{position:relative;padding:0 0 7px 22px;font-size:16px}
.pts li::before{content:"";position:absolute;left:0;top:.62em;width:10px;height:3px;background:var(--or)}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;margin-bottom:26px}
.duo .fiche{display:block;margin:0}
.duo .dl{grid-template-columns:repeat(2,minmax(0,1fr))}
.lien24{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:28px;align-items:center;background:var(--noir);color:#fff;border-radius:12px;padding:26px 32px;scroll-margin-top:96px}
.lien24 .cad{width:104px}
.lien24 h2{font-size:clamp(32px,3.6vw,48px);font-weight:900}
.lien24 p{margin:6px 0 0;color:#D9D3C8}
/* blocs d'infos */
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.box{background:var(--blanc);border-radius:10px;padding:28px 28px 16px;border-top:5px solid var(--noir)}
.sec.c .box{background:var(--papier)}
.sec.n .box{background:var(--encre);border-top-color:var(--or)}
.box.o{border-top-color:var(--or)}
.box h3{font-size:30px;margin-bottom:14px}
.box p{font-size:16.5px}
.box ul{margin:0 0 1em;padding-left:20px;font-size:16.5px}
.box li{margin-bottom:7px}
.box li::marker{color:var(--orf)}
.sec.n .box li::marker{color:var(--or)}
.box .big{font:800 30px/1.1 var(--ft);text-transform:uppercase;margin-bottom:8px}
.note{font-size:14.5px;color:var(--gris)}
.sec.n .note{color:#B9B2A6}
.etapes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--traitc);border:1px solid var(--traitc);counter-reset:e}
.etapes li{background:var(--noir);padding:24px 22px 20px;counter-increment:e}
.etapes li::before{content:counter(e);display:block;font:900 54px/1 var(--ft);color:var(--or);margin-bottom:10px}
.etapes b{display:block;font-size:18px;margin-bottom:6px}
.etapes span{color:#C9C2B6;font-size:15.5px}
/* résultats */
.ans{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.an{display:block;background:var(--blanc);border-radius:10px;padding:20px 22px 18px;text-decoration:none;border-left:5px solid var(--noir);transition:border-color .15s,transform .15s}
.an:hover{border-left-color:var(--or);transform:translateY(-2px)}
.an b{display:block;font:900 52px/1 var(--ft)}
.an span{font-size:14.5px;color:var(--gris)}
.an i{font-style:normal;font-weight:700;display:block;margin-top:8px;color:var(--orf)}
.mix{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:center}
.mix img{border-radius:12px;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 40%}
.mix h2{font-size:clamp(40px,4.6vw,64px);font-weight:900;margin-bottom:18px}
/* contact */
.coord{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--trait);border:1px solid var(--trait);border-radius:10px;overflow:hidden}
.coord a,.coord div{background:var(--blanc);padding:26px 26px 22px;text-decoration:none;display:block}
.coord a:hover{background:var(--papier2)}
.coord small{display:block;font:600 11.5px/1.2 var(--f);letter-spacing:.11em;text-transform:uppercase;color:var(--gris);margin-bottom:8px}
.coord b{font:800 28px/1.1 var(--ft);text-transform:uppercase;overflow-wrap:anywhere}
.coord span{display:block;font-size:15px;color:var(--gris);margin-top:6px}
.bur{list-style:none;margin:0;padding:0;border-top:2px solid var(--noir)}
.bur li{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--trait)}
.bur span{color:var(--gris)}
/* pied de page */
footer{background:var(--noir);color:#D9D3C8;padding:60px 0 48px;font-size:15.5px}
footer .w{display:grid;grid-template-columns:1.1fr 1fr 1.5fr;gap:44px}
footer h3{font-size:22px;color:#fff;margin-bottom:14px}
footer p{margin:0 0 7px}
footer a{text-underline-offset:3px}
footer a:hover{color:var(--or)}
footer .small{font-size:13.5px;color:#A8A195;line-height:1.5}
footer .logo{margin-bottom:16px;color:#fff}
@media(max-width:1080px){
 .nav a{padding:12px 8px;font-size:14.5px}
 .logo small{display:none}
 .ep{grid-template-columns:120px minmax(0,1.4fr) repeat(3,minmax(0,.7fr)) 28px;gap:14px}
 .ep .km{font-size:54px}
 .nums{grid-template-columns:repeat(3,minmax(0,1fr))}
 .etapes{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:900px){
 .w{padding:0 20px}
 .top .w{flex-wrap:wrap;gap:0 14px;min-height:0;padding-top:10px}
 .top .btn.s{margin-left:auto}
 .nav{order:3;width:calc(100% + 40px);margin:8px -20px 0;padding:0 12px;overflow-x:auto;scrollbar-width:none;border-top:1px solid var(--traitc)}
 .nav::-webkit-scrollbar{display:none}
 .nav a{padding:13px 9px 11px;font-size:15px}
 .patte{width:32px;height:38px}
 .logo b{font-size:22px}
 .hero,.band,.pt,.fiche,.fiche.r,.prog,.t24,.mix{grid-template-columns:minmax(0,1fr)}
 .hero .ph{order:-1;min-height:0;aspect-ratio:4/3}
 .hero .ph img{object-position:30% 50%}
 .hero .tx{padding:36px 20px 44px}
 .hero .lead{font-size:17.5px}
 .count{gap:14px 22px}
 .count b{font-size:44px}
 .chif .w{grid-template-columns:repeat(2,minmax(0,1fr))}
 .chif .w>div,.chif .w>div+div{padding:18px 12px 16px 0;border-left:0}
 .chif .w>div:nth-child(n+3){border-top:1px solid rgba(20,11,3,.25)}
 .chif b{font-size:34px;white-space:nowrap}
 .sec{padding:60px 0}
 .sh{margin-bottom:28px}
 .jr{padding:24px 20px 10px}
 .jr li{grid-template-columns:84px minmax(0,1fr);gap:10px}
 .jr li b{font-size:27px}
 .ep{grid-template-columns:112px minmax(0,1fr) 22px;gap:6px 12px;padding:18px 0}
 .ep:hover{padding-left:0;padding-right:0}
 .ep .km{font-size:42px;grid-row:1/3}
 .ep .km small{font-size:18px}
 .ep h3{font-size:26px}
 .ep .x{grid-column:2}
 .ep dl{display:none}
 .ep .fl{grid-row:1/3;grid-column:3}
 .ep .mb{display:block}
 .band img{min-height:0;aspect-ratio:3/2}
 .band div{padding:40px 20px 48px}
 .t24{gap:28px}
 .cad{max-width:230px}
 .nums{grid-template-columns:repeat(2,minmax(0,1fr))}
 .nums div:last-child{grid-column:1/-1}
 .part,.grid2,.grid3,.duo,.ans,.coord{grid-template-columns:minmax(0,1fr)}
 .ans{grid-template-columns:repeat(2,minmax(0,1fr))}
 .pt .tx{padding:40px 20px 36px}
 .pt .im{min-height:0;aspect-ratio:16/10}
 .pt p{font-size:17.5px}
 .fiche .fi,.fiche.r .fi{order:-1;min-height:0;aspect-ratio:4/3}
 .fiche .b{padding:26px 20px 22px}
 .dl{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lien24{grid-template-columns:minmax(0,1fr);padding:24px 20px;gap:16px}
 .lien24 .cad{width:84px}
 .etapes{grid-template-columns:minmax(0,1fr)}
 .box{padding:24px 20px 12px}
 .mix{gap:26px}
 .mix img{aspect-ratio:4/3;object-position:50% 30%}
 footer .w{grid-template-columns:minmax(0,1fr);gap:30px}
 footer{padding-bottom:110px}
 .tz{display:none!important}
 .final .w{padding-top:40px;padding-bottom:40px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

import base64
CSS = CSS.replace('PATTE', 'data:image/png;base64,' + base64.b64encode(open(os.path.join(DIR, 'patte.png'), 'rb').read()).decode())

NAV = [('index.html', 'Accueil'), ('courses.html', 'Les épreuves'), ('24h.html', '24 h du Gave'), ('infos.html', 'Infos pratiques'),
       ('resultats.html', 'Résultats'), ('contact.html', 'Contact')]

COUNT_JS = '''<script>
{
 const T=Date.parse('2027-03-14T07:10:00+01:00');
 const tick=()=>{let s=Math.max(0,Math.floor((T-Date.now())/1000));
  document.getElementById('cj').textContent=Math.floor(s/86400);
  document.getElementById('ch').textContent=Math.floor(s%86400/3600);
  document.getElementById('cm').textContent=Math.floor(s%3600/60)};
 tick();setInterval(tick,30000);
}
</script>'''


def cadran(cls='cad'):
    """Cadran de 24 départs : un trait par heure, de samedi midi à dimanche midi."""
    t = []
    for i in range(24):
        a = math.radians(i * 15 - 90)
        r1, r2 = (118, 146) if i % 6 == 0 else (128, 146)
        t.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (
            160 + r1 * math.cos(a), 160 + r1 * math.sin(a), 160 + r2 * math.cos(a), 160 + r2 * math.sin(a),
            '#E8650F' if i % 6 == 0 else '#8A8378', 7 if i % 6 == 0 else 4))
    return ('<svg class="%s" viewBox="0 0 320 320" role="img" aria-label="24 départs, un par heure, de samedi midi à dimanche midi">'
            '<circle cx="160" cy="160" r="157" fill="none" stroke="#3A3631" stroke-width="2"/>%s'
            '<text x="160" y="172" text-anchor="middle" font-family="Big Shoulders Display,Arial Narrow,sans-serif" font-weight="900" font-size="104" fill="#fff">24<tspan font-size="50" dx="6">H</tspan></text>'
            '<text x="160" y="208" text-anchor="middle" font-family="Public Sans,sans-serif" font-weight="600" font-size="14" letter-spacing="2.4" fill="#C9C2B6">UN DÉPART PAR HEURE</text>'
            '</svg>') % (cls, ''.join(t))


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    return T('''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{{titre}} · Trail des Costalats 2027 : maquette de site par EventLyx</title>
<link rel="icon" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Public+Sans:wght@400;500;600;700&display=swap">
<style>{{css}}</style></head><body>

<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Trail des Costalats. Ce n'est pas le site officiel.</span><a href="{{site}}">Site actuel du club</a></div>

<header class="top"><div class="w">
 <a class="logo" href="index.html"><span class="patte" aria-hidden="true"></span><span><b>Trail des Costalats</b><small>Mazères-Lezons · 13 et 14 mars 2027</small></span></a>
 <ul class="nav">{{nav}}</ul>
 <a class="btn s" href="{{sign}}">S'inscrire</a>
</div></header>
{{corps}}
<footer><div class="w">
 <div><a class="logo" href="index.html"><span class="patte" aria-hidden="true"></span><span><b>Trail des Costalats</b></span></a>
  <p>Les Traileurs des Costalats</p><p>Complexe sportif, rue du 8 Mai 1945<br>64110 Mazères-Lezons</p>
  <p><a href="mailto:{{mail}}">{{mail}}</a></p><p><a href="tel:{{telh}}">{{tel}}</a></p></div>
 <div><h3>Liens utiles</h3><p><a href="{{sign}}">Inscriptions 2027</a></p><p><a href="{{inscrits}}">Liste des inscrits</a></p><p><a href="{{regl}}">Règlement 2027 (PDF)</a></p>
  <p><a href="{{pc}}">Fiche Pyrénées Chrono</a></p><p><a href="{{insta}}">Instagram</a> · <a href="{{fb}}">Facebook</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le {{releve}} sur la fiche Pyrénées Chrono de l'épreuve, le règlement et l'affiche 2027, et le site trail-costalats.fr.</p>
 <p class="small">Photos : édition 2026 du trail, galerie publique des Traileurs des Costalats. Empreinte de loup : logo du club.</p></div>
</div></footer>
{{chat_html}}
{{extra_js}}
{{chat_js}}
</body></html>
''', titre=titre, css=CSS + chat_css, nav=nav, corps=corps, chat_html=chat_html, extra_js=extra_js, chat_js=chat_js)


# ---------- les épreuves : données ----------
E = [
    dict(id='marathon', km='42', nm='Marathon des Coteaux', sub="Le grand tour, départ à la frontale", h='7 h 10', dp='1 600 m', eur='30 €', pl='300', age='2007 et avant', cat='Espoirs', lim='8 h'),
    dict(id='trail-21', km='21', nm='Trail 21 km', sub='Le format pour se dépasser', h='9 h 10', dp='750 m', eur='16 €', pl='300', age='2009 et avant', cat='Juniors', lim='5 h'),
    dict(id='trail-11', km='11', nm='Trail 11 km', sub='Pour se lancer sur les sentiers', h='10 h 10', dp='300 m', eur='12 €', pl='300', age='2011 et avant', cat='Cadets', lim='4 h'),
    dict(id='rando', km='11', nm='La rando', sub='Marche non chronométrée, en boucle libre', h='10 h 15', dp='180 m', eur='6 €', pl='150', age='Tous âges', cat='', lim=''),
]


def ligne(e, new=''):
    return T('''<a class="ep" href="{{href}}">
 <span class="km">{{km}}<small>{{u}}</small></span>
 <span class="x"><h3>{{nm}}{{new}}</h3><p>{{sub}}</p><p class="mb">{{h}} · {{dp2}} · {{eur}}</p></span>
 <dl><dt>Départ</dt><dd>{{h}}</dd></dl><dl><dt>{{dpl}}</dt><dd>{{dp}}</dd></dl><dl><dt>Tarif</dt><dd>{{eur}}</dd></dl>
 <span class="fl" aria-hidden="true">→</span></a>
''', href=e.get('href', 'courses.html#' + e['id']), u=e.get('u', 'km'), new=new, dpl=e.get('dpl', 'Dénivelé +'), dp2=e.get('dp2', e['dp'] + ' D+'), **{k: e[k] for k in ('km', 'nm', 'sub', 'h', 'dp', 'eur')})


eps = ''.join(ligne(e) for e in E)
eps += ligne(dict(id='costakids', km='900', u='m', nm="Costa'Kids", sub='Deux boucles pour les enfants, 900 m et 1 500 m', h='11 h 45', dp='2011 à 2019', dpl='Nés de', dp2='nés de 2011 à 2019', eur='Gratuit'))
eps += ligne(dict(id='24h', href='24h.html', km='6,75', nm='24 h de la Boucle du Gave', sub='Samedi 13 mars : un départ par heure pendant 24 heures', h='Sam. 12 h', dp='17 m', dp2='17 m D+ par boucle', eur='80 €'),
             new='<span class="new">Nouveauté</span>')

ACCUEIL = T('''
<section class="hero">
 <div class="tx">
  <p class="kick">10<i>e</i> édition · Mazères-Lezons (64)</p>
  <h1>Trail des <em>Costalats</em></h1>
  <p class="date">Dimanche 14 mars 2027</p>
  <p class="lead">42, 21 et 11 km sur les coteaux, une rando et des courses pour les enfants. Et pour les dix ans, dès le samedi midi : <b>les 24 h de la Boucle du Gave</b>.</p>
  <div class="acts"><a class="btn" href="{{sign}}">Je m'inscris</a><a class="btn l" href="courses.html">Voir les épreuves</a></div>
  <div class="count" aria-label="Compte à rebours avant le premier départ du dimanche">
   <p>Avant le premier départ du dimanche</p>
   <div><span><b id="cj">0</b>jours</span><span><b id="ch">0</b>heures</span><span><b id="cm">0</b>minutes</span></div>
  </div>
 </div>
 <div class="ph"><img src="hero.jpg" alt="Coureurs du Marathon des Coteaux montant un sentier à la frontale, au lever du jour"><span>Marathon des Coteaux, édition 2026</span></div>
</section>

<div class="chif"><div class="w">
 <div><b>10<i>e</i></b><span>édition en 2027</span></div>
 <div><b>2016</b><span>année de la première édition</span></div>
 <div><b>+ de 1 000</b><span>participants</span></div>
 <div><b>126</b><span>bénévoles</span></div>
</div></div>

<section class="sec"><div class="w">
 <div class="sh"><h2>Le week-end, <em>heure par heure</em></h2><p>Tout part et tout arrive au complexe sportif de Mazères-Lezons, rue du 8 Mai 1945.</p></div>
 <div class="prog">
  <div class="jr"><h3>Samedi 13 mars</h3><p>Les 24 h de la Boucle du Gave</p>
   <ol>
    <li><b>10 h 00</b><div><strong>Retrait des dossards des 24 h</strong><span>Salle Marcelle Courtois, jusqu'à 11 h 00</span></div></li>
    <li><b>12 h 00</b><div><strong>Premier départ</strong><span>Une boucle de 6,75 km le long du gave</span></div></li>
    <li><b>13 h 00</b><div><strong>Deuxième départ</strong><span>Puis un nouveau départ à chaque heure pile, toute la nuit</span></div></li>
    <li class="dim"><b>Dim. 11 h</b><div><strong>24e et dernier départ</strong><span>Fin des 24 heures à midi</span></div></li>
   </ol></div>
  <div class="jr d"><h3>Dimanche 14 mars</h3><p>Le Trail des Costalats</p>
   <ol>
    <li><b>6 h 00</b><div><strong>Retrait des dossards et petit-déjeuner</strong><span>Jusqu'à 30 minutes avant chaque départ</span></div></li>
    <li><b>7 h 10</b><div><strong>Marathon des Coteaux</strong><span>42 km · 1 600 m D+</span></div></li>
    <li><b>9 h 10</b><div><strong>Trail 21 km</strong><span>750 m D+</span></div></li>
    <li><b>10 h 10</b><div><strong>Trail 11 km</strong><span>300 m D+</span></div></li>
    <li><b>10 h 15</b><div><strong>La rando</strong><span>11 km · 180 m D+, non chronométrée</span></div></li>
    <li><b>11 h 45</b><div><strong>Costa'Kids</strong><span>900 m, puis 1 500 m à 12 h 00</span></div></li>
    <li><b>13 h 00</b><div><strong>Remise des prix</strong><span>Vers 13 h, puis tirage au sort parmi tous les inscrits</span></div></li>
   </ol></div>
 </div>
</div></section>

<section class="sec c"><div class="w">
 <div class="sh"><h2>Six <em>épreuves</em></h2><p>Du premier trail au marathon : chacun trouve sa distance. Cliquez sur une épreuve pour le détail.</p></div>
 <div class="eps">{{eps}}</div>
</div></section>

<section class="band">
 <img src="aube.jpg" alt="File de coureurs à la frontale dans les fougères, au petit matin">
 <div>
  <h2>Sportivité, convivialité, <em>bonne humeur</em></h2>
  <p>Le Trail des Costalats est né en 2016 de l'envie de faire découvrir les sentiers et les coteaux de Mazères-Lezons. Il est organisé par l'association Les Traileurs des Costalats et porté par ses bénévoles.</p>
  <p>Au micro, Stéphane accompagne l'événement depuis la première édition.</p>
 </div>
</section>

<section class="sec n"><div class="w t24">
 {{cadran}}
 <div>
  <p class="kick">Nouveauté des 10 ans · samedi 13 mars, 12 h 00</p>
  <h2>Les 24 h de <em>la Boucle du Gave</em></h2>
  <p>Une boucle le long du gave, un départ toutes les heures, pendant vingt-quatre heures. Une heure maximum pour boucler et se ravitailler. Le but : faire le plus de tours possible.</p>
  <div class="nums"><div><b>6,75 km</b><span>la boucle</span></div><div><b>17 m</b><span>de dénivelé par tour</span></div><div><b>24</b><span>départs, un par heure</span></div><div><b>162 km</b><span>au maximum</span></div><div><b>50</b><span>places</span></div></div>
  <div class="acts"><a class="btn" href="24h.html">Comprendre le format</a><a class="btn l" href="{{sign}}">Je m'inscris</a></div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>À leurs <em>côtés</em></h2><p>Les partenaires cités par le règlement 2027.</p></div>
 <div class="part">
  <div><h3>Pyrénées Chrono</h3><p>Inscriptions en ligne et chronométrage des trails et des 24 h.</p></div>
  <div><h3>RRunning</h3><p>Le magasin accueille un retrait des dossards le vendredi et le samedi.</p></div>
  <div><h3>IME PEP 64 de Jurançon</h3><p>Il fabrique les médailles des Costa'Kids. Le trail lui apporte un soutien financier.</p></div>
 </div>
</div></section>

<section class="final"><div class="w">
 <div><h2>Rendez-vous le 14 mars 2027</h2><p>Inscriptions en ligne jusqu'au samedi 13 mars à 20 h 00, dans la limite des places.</p></div>
 <div class="acts"><a class="btn n" href="{{sign}}">Je m'inscris</a><a class="btn o" href="infos.html">Infos pratiques</a></div>
</div></section>
''', eps=eps, cadran=cadran())

# ---------- les épreuves ----------
lignes_tb = ''.join('<tr><td><a href="#%(id)s">%(nm)s</a></td><td>%(h)s</td><td>%(km)s km</td><td>%(dp)s</td><td>%(eur)s</td><td>%(pl)s</td><td>%(lim)s</td></tr>' % dict(e, lim=e['lim'] or '—') for e in E)
lignes_tb += "<tr><td><a href=\"#costakids\">Costa'Kids</a></td><td>11 h 45 et 12 h 00</td><td>900 m et 1 500 m</td><td>—</td><td>Gratuit</td><td>—</td><td>—</td></tr>"
lignes_tb += '<tr><td><a href="24h.html">24 h du Gave</a></td><td>Samedi, 12 h 00</td><td>6,75 km par boucle</td><td>17 m par boucle</td><td>80 €</td><td>50</td><td>1 h par boucle</td></tr>'

COURSES = T('''
<section class="pt">
 <div class="tx"><p class="kick">Dimanche 14 mars 2027</p><h1>Les <em>épreuves</em></h1>
 <p>Trois trails, une rando et deux boucles pour les enfants, au départ du complexe sportif de Mazères-Lezons. Les 24 h de la Boucle du Gave ont leur propre page.</p></div>
 <div class="im"><img src="fougeres.jpg" alt="Coureurs en file sur un sentier bordé de fougères rousses" style="object-position:35% 50%"></div>
</section>

<section class="sec"><div class="w">
 <div class="sh"><h2>En un <em>coup d'œil</em></h2><p>Inscriptions en ligne jusqu'au samedi 13 mars, 20 h 00. Pas d'inscription le jour de la course, sauf pour les Costa'Kids.</p></div>
 <div class="tbw"><table class="tb">
  <thead><tr><th>Épreuve</th><th>Départ</th><th>Distance</th><th>Dénivelé +</th><th>Tarif</th><th>Places</th><th>Temps limite</th></tr></thead>
  <tbody>{{lignes}}</tbody>
 </table></div>
</div></section>

<section class="sec c" style="padding-top:64px"><div class="w">

 <article class="fiche" id="marathon">
  <div class="fi"><img src="coteaux.jpg" alt="Quatre coureurs montant un pré boueux, les coteaux en arrière-plan" style="object-position:50% 68%"></div>
  <div class="b"><p class="g">Trail chronométré · départ 7 h 10</p><h2>Marathon des Coteaux</h2>
   <p>Le parcours exigeant du week-end, pour les traileurs aguerris. Le départ se donne de nuit : la lampe frontale est obligatoire.</p>
   <dl class="dl"><div><dt>Distance</dt><dd>42 km</dd></div><div><dt>Dénivelé +</dt><dd>1 600 m</dd></div><div><dt>Tarif</dt><dd>30 €</dd></div><div><dt>Places</dt><dd>300</dd></div>
    <div><dt>Âge</dt><dd>Espoirs<small>nés en 2007 et avant</small></dd></div><div><dt>Temps limite</dt><dd>8 h</dd></div><div><dt>Barrière</dt><dd>12 h 30<small>km 32,3, haut de Rontignon</small></dd></div><div><dt>Comptage</dt><dd>km 32,3</dd></div></dl>
   <ul class="pts"><li>Ravitaillements vers les km 5,5 (point d'eau), 13, 24,2, 32,3 et 37,9, puis à l'arrivée.</li><li>Les 3 premiers hommes et les 3 premières femmes sont récompensés.</li></ul>
   <a class="btn n" href="{{sign}}">Je m'inscris au 42 km</a></div>
 </article>

 <article class="fiche r" id="trail-21">
  <div class="fi"><img src="fougeres.jpg" alt="Coureurs du 21 km dans une montée entre les fougères" style="object-position:30% 50%"></div>
  <div class="b"><p class="g">Trail chronométré · départ 9 h 10</p><h2>Trail 21 km</h2>
   <p>Le format intermédiaire, pour les coureurs qui veulent relever un beau défi sportif.</p>
   <dl class="dl"><div><dt>Distance</dt><dd>21 km</dd></div><div><dt>Dénivelé +</dt><dd>750 m</dd></div><div><dt>Tarif</dt><dd>16 €</dd></div><div><dt>Places</dt><dd>300</dd></div>
    <div><dt>Âge</dt><dd>Juniors<small>nés en 2009 et avant</small></dd></div><div><dt>Temps limite</dt><dd>5 h</dd></div><div><dt>Barrière</dt><dd>12 h 30<small>km 11,2, haut de Rontignon</small></dd></div><div><dt>Comptage</dt><dd>km 11,2</dd></div></dl>
   <ul class="pts"><li>Ravitaillements vers les km 5,5 (point d'eau), 11,2 et 16,7, puis à l'arrivée.</li><li>Les 3 premiers hommes et les 3 premières femmes sont récompensés.</li></ul>
   <a class="btn n" href="{{sign}}">Je m'inscris au 21 km</a></div>
 </article>

 <article class="fiche" id="trail-11">
  <div class="fi"><img src="sentier.jpg" alt="Groupe de coureurs sur un sentier en balcon, dans les fougères" style="object-position:62% 50%"></div>
  <div class="b"><p class="g">Trail chronométré · départ 10 h 10</p><h2>Trail 11 km</h2>
   <p>Un parcours pour découvrir le trail, se challenger et profiter des sentiers autour de Mazères-Lezons.</p>
   <dl class="dl"><div><dt>Distance</dt><dd>11 km</dd></div><div><dt>Dénivelé +</dt><dd>300 m</dd></div><div><dt>Tarif</dt><dd>12 €</dd></div><div><dt>Places</dt><dd>300</dd></div>
    <div><dt>Âge</dt><dd>Cadets<small>nés en 2011 et avant</small></dd></div><div><dt>Temps limite</dt><dd>4 h</dd></div></dl>
   <ul class="pts"><li>Ravitaillement vers le km 6,6, puis à l'arrivée.</li><li>Les 3 premiers hommes et les 3 premières femmes sont récompensés.</li></ul>
   <a class="btn n" href="{{sign}}">Je m'inscris au 11 km</a></div>
 </article>

 <div class="duo">
  <article class="fiche" id="rando"><div class="b"><p class="g">Marche non chronométrée · départ 10 h 15</p><h2>La rando</h2>
   <p>Envie de découvrir les paysages sans courir ? La rando permet de profiter des chemins et de l'ambiance à son rythme, en boucle libre.</p>
   <dl class="dl"><div><dt>Distance</dt><dd>11 km</dd></div><div><dt>Dénivelé +</dt><dd>180 m</dd></div><div><dt>Tarif</dt><dd>6 €<small>gratuite pour les mineurs</small></dd></div><div><dt>Places</dt><dd>150</dd></div></dl>
   <ul class="pts"><li>Pas d'âge minimum : les mineurs sont accompagnés d'un adulte.</li><li>Aucun certificat médical demandé.</li><li>Ravitaillement vers le km 6,5, puis à l'arrivée.</li></ul>
   <a class="btn n" href="{{sign}}">Je m'inscris à la rando</a></div></article>
  <article class="fiche" id="costakids"><div class="b"><p class="g">Courses enfants · sans classement</p><h2>Costa'Kids</h2>
   <p>Parce que la passion se partage à tout âge : deux boucles pour les plus jeunes, et une médaille fabriquée par l'IME PEP 64 de Jurançon pour chacun.</p>
   <dl class="dl"><div><dt>11 h 45</dt><dd>900 m<small>enfants nés de 2017 à 2019</small></dd></div><div><dt>12 h 00</dt><dd>1 500 m<small>enfants nés de 2011 à 2016</small></dd></div><div><dt>Tarif</dt><dd>Gratuit</dd></div><div><dt>Inscription</dt><dd>Sur place<small>le jour même uniquement</small></dd></div></dl>
   <ul class="pts"><li>Autorisation parentale signée à remettre avant ou au retrait du dossard.</li><li>Aucun certificat médical demandé.</li></ul>
   <a class="btn o" href="infos.html">Voir les infos pratiques</a></div></article>
 </div>

 <div class="lien24" id="24h">{{cadran}}<div><h2>Les 24 h de la Boucle du Gave</h2><p>Samedi 13 mars à 12 h 00 : 6,75 km par boucle, un départ par heure, 50 places.</p></div><a class="btn" href="24h.html">Découvrir le format</a></div>
</div></section>
''', lignes=lignes_tb, cadran=cadran())

# ---------- les 24 h ----------
H24 = T('''
<section class="pt solo"><div class="tx">
 <div class="t24">{{cadran}}<div>
  <p class="kick">Nouveauté des 10 ans · samedi 13 mars 2027, 12 h 00</p>
  <h1>Les 24 h de <em>la Boucle du Gave</em></h1>
  <p>Pour célébrer les dix ans du Trail des Costalats, l'association propose un format inédit : une course individuelle sur une même boucle, à refaire toutes les heures pendant vingt-quatre heures.</p>
  <div class="acts" style="margin-top:26px"><a class="btn" href="{{sign}}">Je m'inscris aux 24 h</a><a class="btn l" href="{{regl}}">Lire le règlement</a></div>
 </div></div>
</div></section>

<div class="chif"><div class="w">
 <div><b>6,75 km</b><span>et 17 m de dénivelé par boucle</span></div>
 <div><b>24 départs</b><span>un par heure, à l'heure pile</span></div>
 <div><b>162 km</b><span>environ, au maximum</span></div>
 <div><b>50 places</b><span>80 € l'inscription</span></div>
</div></div>

<section class="sec n"><div class="w">
 <div class="sh"><h2>Le <em>principe</em></h2><p>La boucle part du complexe sportif de Mazères-Lezons et suit le cours du gave, près de la véloroute 81. Elle est balisée.</p></div>
 <ol class="etapes">
  <li><b>Tout le monde part ensemble</b><span>Samedi à 12 h 00, premier départ pour une boucle de 6,75 km.</span></li>
  <li><b>Une heure pour boucler</b><span>Une heure maximum pour franchir la ligne et se ravitailler. Au-delà, la boucle n'est pas validée.</span></li>
  <li><b>Le temps gagné est à vous</b><span>Arrivé en avance ? Vous en profitez pour manger, vous reposer ou dormir.</span></li>
  <li><b>Et on repart à l'heure pile</b><span>Un nouveau départ chaque heure, 24 fois. Pas de départ en retard possible.</span></li>
 </ol>
 <p class="note" style="margin:22px 0 0">L'organisation annonce chaque départ 3 minutes, 2 minutes et 1 minute avant. S'il ne reste qu'un coureur, la course continue : elle ne s'arrête qu'au bout des 24 heures ou à l'abandon de tous les participants.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>À <em>savoir</em></h2><p>L'essentiel du règlement des 24 h de la Boucle du Gave 2027.</p></div>
 <div class="grid3">
  <div class="box o"><h3>Qui peut s'inscrire</h3>
   <ul><li>Course individuelle, ouverte aux femmes et aux hommes, licenciés ou non.</li><li>À partir de 20 ans, selon le règlement.</li><li>Licence FFA ou d'une fédération autorisant la course à pied en compétition, ou PPS valide.</li><li>50 participants, 80 €, inscription en ligne.</li></ul></div>
  <div class="box o"><h3>Dossards</h3>
   <ul><li>Samedi 13 mars, de 10 h 00 à 11 h 00, salle Marcelle Courtois, avec une pièce d'identité.</li><li>Ou vendredi 12 mars, entre 16 h 00 et 19 h 00, au magasin RRunning (créneaux à confirmer par le club).</li><li>Dossard visible au départ et à l'arrivée de chaque boucle. Épingles non fournies.</li></ul></div>
  <div class="box o"><h3>Classement</h3>
   <ul><li>Finisher : celles et ceux qui bouclent les 24 tours. Chaque finisher reçoit un lot.</li><li>Un classement donne le nombre de tours et la distance validés par chacun.</li><li>Pointage par puce électronique.</li></ul></div>
  <div class="box"><h3>Sur la boucle</h3>
   <ul><li>Chaque tour se fait en autonomie, sans aide extérieure ni accompagnateur.</li><li>Une fois le départ donné, pas de retour à la base de vie avant la fin du tour.</li><li>Les bâtons sont interdits.</li><li>Les plus lents laissent passer les plus rapides.</li></ul></div>
  <div class="box"><h3>La base de vie</h3>
   <ul><li>Un espace par coureur dans la salle Marcelle Courtois, entre deux tours.</li><li>Assistance autorisée entre les tours : deux personnes au maximum par coureur.</li><li>Vestiaires, toilettes et douches sur place.</li><li>Les animaux n'y sont pas admis.</li></ul></div>
  <div class="box"><h3>Ravitaillement et matériel</h3>
   <ul><li>Un ravitaillement chaud toutes les 4 heures, de l'eau en accès libre.</li><li>Apportez assiette, couverts et gobelet : rien de jetable.</li><li>Conseillés : frontale, réserve d'eau, sifflet, couverture de survie, téléphone, porte-dossard.</li></ul></div>
 </div>
</div></section>

<section class="final"><div class="w">
 <div><h2>50 places, pas une de plus</h2><p>Inscriptions en ligne avec Pyrénées Chrono.</p></div>
 <div class="acts"><a class="btn n" href="{{sign}}">Je m'inscris aux 24 h</a><a class="btn o" href="courses.html">Les épreuves du dimanche</a></div>
</div></section>
''', cadran=cadran())

# ---------- infos pratiques ----------
INFOS = T('''
<section class="pt">
 <div class="tx"><p class="kick">13 et 14 mars 2027</p><h1>Infos <em>pratiques</em></h1>
 <p>Inscriptions, dossards, accès, matériel, ravitaillements : tout ce qu'il faut savoir avant de passer sous l'arche.</p></div>
 <div class="im"><img src="arche.jpg" alt="Départ d'une course sous l'arche en bois du Trail des Costalats" style="object-position:50% 55%"></div>
</section>

<section class="sec"><div class="w">
 <div class="sh"><h2>S'inscrire</h2><p>Les inscriptions et le chronométrage sont confiés à Pyrénées Chrono.</p></div>
 <div class="grid2">
  <div class="box o"><p class="big">Jusqu'au samedi 13 mars, 20 h 00</p>
   <p>Inscription en ligne uniquement, dans la limite des places : 300 par trail, 150 pour la rando, 50 pour les 24 h.</p>
   <p><strong>Pas d'inscription le jour de la course</strong>, sauf pour les Costa'Kids, qui s'inscrivent sur place le dimanche.</p>
   <p><a class="btn n" href="{{sign}}">Je m'inscris</a> &nbsp; <a class="more" href="{{inscrits}}">Liste des inscrits</a></p></div>
  <div class="box"><h3>Les justificatifs</h3>
   <ul><li><strong>Trails et 24 h :</strong> licence FFA, licence d'une autre fédération mentionnant la course à pied en compétition, ou PPS (Parcours de Prévention Santé) valide.</li>
   <li><strong>Rando et Costa'Kids :</strong> aucun certificat médical.</li>
   <li><strong>Costa'Kids :</strong> autorisation parentale signée.</li></ul>
   <p class="note">Remboursement uniquement sur certificat médical transmis avant le 4 mars 2027. Le transfert d'inscription se fait directement sur Pyrénées Chrono. Canicross non autorisé.</p></div>
 </div>
</div></section>

<section class="sec c"><div class="w">
 <div class="sh"><h2>Dossards et <em>accès</em></h2><p>Complexe sportif de Mazères-Lezons, rue du 8 Mai 1945, 64110 Mazères-Lezons.</p></div>
 <div class="grid3">
  <div class="box o"><h3>Le dimanche</h3><p>À partir de <strong>6 h 00</strong>, salle Marcelle Courtois, au complexe sportif, et jusqu'à 30 minutes avant votre départ.</p><p>Pièce d'identité obligatoire.</p></div>
  <div class="box o"><h3>La veille</h3><p>Au magasin <strong>RRunning</strong> : vendredi 12 mars de 16 h 00 à 19 h 00 et samedi 13 mars de 10 h 00 à 19 h 00.</p><p class="note">Créneaux à confirmer : ils seront annoncés par le club sur son site et sa page Facebook.</p></div>
  <div class="box o"><h3>Venir</h3><p>Le club encourage le covoiturage et le vélo : arceaux pour attacher son vélo, consignes gratuites et douches sur place.</p>
   <p><a class="more" href="https://www.openstreetmap.org/search?query=Rue%20du%208%20Mai%201945%2C%2064110%20Maz%C3%A8res-Lezons">Voir le plan</a></p></div>
 </div>
 <p class="note" style="margin:20px 0 0">Prévoyez des épingles ou un porte-dossard : l'organisation n'en fournit pas. Le dossard se porte visible pendant toute la course.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Le jour de <em>la course</em></h2><p>Un trail hivernal, en semi-autosuffisance : chacun s'équipe selon la météo du moment.</p></div>
 <div class="grid2">
  <div class="box"><h3>Compris dans l'inscription</h3>
   <ul><li>Le petit-déjeuner avant le départ.</li><li>L'accès aux ravitaillements.</li><li>La soupe à l'arrivée.</li><li>Une dotation surprise pour chaque participant majeur des trails.</li></ul>
   <p>Vestiaires non gardés, douches et sanitaires sont à disposition sur le site de départ et d'arrivée.</p></div>
  <div class="box"><h3>Le matériel</h3>
   <ul><li><strong>Obligatoire sur le 42 km :</strong> la lampe frontale.</li><li><strong>Conseillé :</strong> réserve d'eau, sifflet, couverture de survie, téléphone portable, porte-dossard.</li><li>Les bâtons sont autorisés sur les trails.</li><li><strong>Votre gobelet :</strong> aucun gobelet jetable aux ravitaillements.</li></ul></div>
 </div>
 <div class="sh" style="margin-top:56px"><h2>Ravitaillements et <em>barrières</em></h2><p>Solide et liquide à chaque poste, et à l'arrivée pour tous.</p></div>
 <div class="tbw"><table class="tb">
  <thead><tr><th>Épreuve</th><th>Ravitaillements</th><th>Temps limite</th><th>Barrière horaire</th></tr></thead>
  <tbody>
   <tr><td>42 km</td><td>km 5,5 (point d'eau), 13, 24,2, 32,3 et 37,9</td><td>8 h</td><td>12 h 30 au km 32,3</td></tr>
   <tr><td>21 km</td><td>km 5,5 (point d'eau), 11,2 et 16,7</td><td>5 h</td><td>12 h 30 au km 11,2</td></tr>
   <tr><td>11 km</td><td>km 6,6</td><td>4 h</td><td>—</td></tr>
   <tr><td>Rando</td><td>km 6,5</td><td>—</td><td>—</td></tr>
  </tbody></table></div>
 <p class="note" style="margin:18px 0 0">La barrière horaire se trouve au ravitaillement « haut de Rontignon ». Passé 12 h 30, le coureur est arrêté et ramené à l'arrivée en véhicule. En cas d'abandon, prévenez le poste de ravitaillement ou de contrôle le plus proche et remettez-lui votre dossard.</p>
</div></section>

<section class="sec n"><div class="w">
 <div class="sh"><h2>Un trail <em>qui ne laisse pas de trace</em></h2><p>Les parcours traversent des propriétés privées et des sites naturels.</p></div>
 <div class="grid3">
  <div class="box"><h3>Zéro plastique jetable</h3><p>Ni gobelets, ni pailles, ni barquettes, ni bouteilles. Tri sélectif aux ravitaillements et à la buvette.</p></div>
  <div class="box"><h3>Balisage propre</h3><p>Fanions et rubalises en tissu réutilisables, marquage à la craie. Plus aucune trace de la course sept jours après.</p></div>
  <div class="box"><h3>Sécurité</h3><p>Bénévoles et secouristes agréés sur le parcours, entièrement balisé. La circulation n'est pas coupée : on respecte le code de la route.</p></div>
 </div>
 <p style="margin:28px 0 0"><a class="btn" href="{{regl}}">Lire le règlement 2027 (PDF)</a></p>
</div></section>
''')

# ---------- résultats ----------
ANS = [('2025', 'https://pyreneeschrono.fr/evenement/resultats-trail-des-costalats-2025/', 'Pyrénées Chrono'),
       ('2024', 'https://pyreneeschrono.fr/resultats/resultats-trail-des-costalats-2024/', 'Pyrénées Chrono'),
       ('2023', 'https://pyreneeschrono.fr/resultats/resultats-trail-des-costalats-2023/', 'Pyrénées Chrono'),
       ('2022', 'https://pyreneeschrono.fr/resultats/resultats-trail-des-costalats-2022/', 'Pyrénées Chrono'),
       ('2019', 'http://suivi.pyreneeschrono.fr/g-live.html?f=../2019/costalats/Trail%20des%20Costalats%202019.clax', 'Résultats détaillés'),
       ('2018', 'http://suivi.pyreneeschrono.fr/g-live.html?f=../2018/Trail%20des%20Costalats%202018.clax', 'Résultats détaillés'),
       ('2017', 'https://drive.google.com/drive/folders/1HLTA6lCDwCUJhGHwfApWwUl3yVBrA3K1', 'Fichiers des classements'),
       ('2016', 'https://drive.google.com/drive/folders/1_h-D1nZXIb_CRAaVkIUIM91Iemu5socM', 'Fichiers des classements')]
ans = ''.join('<a class="an" href="%s"><b>%s</b><span>%s</span><i>Voir les résultats →</i></a>' % (u, a, s) for a, u, s in ANS)

RESULTATS = T('''
<section class="pt solo"><div class="tx">
 <p class="kick">Chronométrage Pyrénées Chrono</p><h1>Les <em>résultats</em></h1>
 <p>Les classements des éditions passées, publiés par Pyrénées Chrono. Ceux de 2027 seront en ligne ici dès l'arrivée des derniers coureurs.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Par <em>édition</em></h2><p>Chaque lien ouvre les classements publiés par le chronométreur.</p></div>
 <div class="ans">{{ans}}</div>
</div></section>

<section class="sec c"><div class="w mix">
 <img src="arrivee.jpg" alt="Trois coureurs couverts de boue dans la dernière ligne droite">
 <div>
  <h2>Podiums et <em style="font-style:normal;color:var(--orf)">remise des prix</em></h2>
  <p>Sur le 11, le 21 et le 42 km, les trois premiers hommes et les trois premières femmes sont récompensés. La remise des prix a lieu vers 13 h 00, suivie d'un tirage au sort parmi tous les inscrits, avec des lots offerts par les commerçants locaux et les partenaires.</p>
  <p>La rando et les Costa'Kids ne donnent pas lieu à classement. Sur les 24 h de la Boucle du Gave, le classement compte les tours validés par chacun.</p>
  <div class="acts" style="margin-top:22px"><a class="btn n" href="{{inscrits}}">Liste des inscrits 2027</a><a class="btn o" href="{{pc}}">Fiche Pyrénées Chrono</a></div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Les <em>photos</em></h2><p>Les galeries du club sont en accès libre : retrouvez-vous sur les sentiers, au départ ou à l'arrivée.</p></div>
 <div class="grid2">
  <div class="box o"><h3>Édition 2026</h3><p>La 9e édition en images : départs, fougères, coteaux, ravitaillements, arrivées et podiums.</p><p><a class="btn n" href="{{ph26}}">Ouvrir la galerie 2026</a></p></div>
  <div class="box o"><h3>Édition 2025</h3><p>La 8e édition, par distance et par photographe.</p><p><a class="btn n" href="{{ph25}}">Ouvrir la galerie 2025</a></p></div>
 </div>
</div></section>
''', ans=ans)

# ---------- contact ----------
CONTACT = T('''
<section class="pt solo"><div class="tx">
 <p class="kick">Les Traileurs des Costalats</p><h1>Contact</h1>
 <p>Une question sur une épreuve, une inscription ou le bénévolat ? L'équipe du trail vous répond.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="coord">
  <a href="mailto:{{mail}}"><small>Par mail</small><b>{{mail}}</b><span>Pour toute question sur le trail</span></a>
  <a href="tel:{{telh}}"><small>Par téléphone</small><b>{{tel}}</b><span>L'organisation du trail</span></a>
  <div><small>Sur place</small><b>Complexe sportif</b><span>Rue du 8 Mai 1945, 64110 Mazères-Lezons</span></div>
 </div>
 <p style="margin:26px 0 0" class="acts"><a class="btn n" href="{{insta}}">Instagram @traildescostalats</a><a class="btn o" href="{{fb}}">Facebook</a><a class="btn o" href="{{site}}">Site du club</a></p>
</div></section>

<section class="sec c"><div class="w grid2" style="gap:56px">
 <div>
  <div class="sh" style="margin-bottom:22px"><h2>Le <em>bureau</em></h2></div>
  <ul class="bur">
   <li><b>Samuel Derlot</b><span>Coprésident</span></li>
   <li><b>Franck Mourlan</b><span>Vice-président</span></li>
   <li><b>Emeryk Ablonet</b><span>Trésorier</span></li>
   <li><b>Pauline Puyau</b><span>Secrétaire</span></li>
   <li><b>Ludovic Brisse</b><span>Directeur de course</span></li>
  </ul>
  <p class="note" style="margin-top:14px">Avec Alejandro Noguero, Carmen Romero, Hélène Mertz et Hortense Ducy.</p>
 </div>
 <div>
  <div class="sh" style="margin-bottom:22px"><h2>Le <em>club</em></h2></div>
  <p>À Mazères-Lezons, Les Traileurs des Costalats rassemblent des passionnés de course à pied et de nature, du débutant au traileur confirmé. Le Trail des Costalats est leur rendez-vous de l'année, depuis 2016.</p>
  <p><strong>Entraînements :</strong> tous les mercredis à 19 h 00, au départ du stade de Mazères-Lezons, encadrés par le coach Nicolas Borquet.</p>
  <p><strong>Bénévoles :</strong> 126 personnes donnent de leur temps pour le trail. Pour les rejoindre, écrivez à <a href="mailto:{{mail}}">{{mail}}</a>.</p>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Les <em>partenaires</em></h2><p>Ceux que cite le règlement 2027. Les logos des partenaires du trail trouveront leur place ici.</p></div>
 <div class="part">
  <div><h3>Pyrénées Chrono</h3><p>Inscriptions en ligne et chronométrage des trails et des 24 h.</p></div>
  <div><h3>RRunning</h3><p>Le magasin accueille un retrait des dossards le vendredi et le samedi.</p></div>
  <div><h3>IME PEP 64 de Jurançon</h3><p>Il fabrique les médailles des Costa'Kids. Le trail lui apporte un soutien financier.</p></div>
 </div>
</div></section>
''')

PAGES = [('index.html', 'Accueil', ACCUEIL, COUNT_JS), ('courses.html', 'Les épreuves', COURSES, ''), ('24h.html', 'Les 24 h de la Boucle du Gave', H24, ''),
         ('infos.html', 'Infos pratiques', INFOS, ''), ('resultats.html', 'Résultats', RESULTATS, ''), ('contact.html', 'Contact', CONTACT, '')]
os.makedirs(DIR, exist_ok=True)
for fichier, titre, corps, js in PAGES:
    out = page(fichier, titre, corps, js)
    assert '{{' not in out, fichier
    open(os.path.join(DIR, fichier), 'w', encoding='utf-8').write(out)
    print(os.path.join(DIR, fichier), len(out))
