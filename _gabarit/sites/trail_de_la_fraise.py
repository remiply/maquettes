"""Maquette Trail de la Fraise (Les Clopains, Lecelles, Nord).
Mise en page propre : rouge fraise et vert feuille, les 5 distances posées sur une règle à l'échelle
(chaque course porte un nom de variété de fraise), point d'étape 2027, dons aux associations, vraie page de questions.
Les photos sont facultatives : un emplacement sans fichier garde son aplat aux couleurs de la course.
Usage : python3 _gabarit/sites/trail_de_la_fraise.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'trail-de-la-fraise')
OUT = os.path.join(DIR, 'index.html')
SITE = 'https://traildelafraise.fr/'
MAIL = 'traildelafraise@gmail.com'
NJ26 = 'https://in.njuko.com/trail-de-la-fraise-2026'
FAQ26 = 'https://traildelafraise.fr/index.php/pdf/'
REG26 = 'https://traildelafraise.fr/index.php/reglement/'
STAT = 'https://traildelafraise.fr/index.php/stationnement/'
FB = 'https://www.facebook.com/groups/274110327079399/'
IG = 'https://www.instagram.com/traildelafraise/'
CNE = 'https://info.lenord.fr/challenge-nord-evasion'
CLOWNS = 'https://www.helloasso.com/associations/les-clowns-de-l-espoir/formulaires/21'
FIN = 'https://www.finishers.com/course/trail-de-la-fraise/resultats'

# Photos : la fiche complète (sources, auteurs, licences, cadrages) est tenue hors du dépôt.
CREDITS = ("Photos : la Scarpe à Warlaing, JackyM59, CC BY-SA 4.0 ; l'Elnon à Rumegies, Catjl59, domaine public ; "
           "l'entrée de Lecelles, Michielverbeek, CC BY-SA 3.0 (Wikimedia Commons, images recadrées). "
           "Remise du chèque 2025 : Trail de la Fraise.")


def photo(name):
    """Couche d'image seulement si le fichier existe : sinon l'aplat de l'emplacement reste seul."""
    return ('url(%s)' % name) if os.path.exists(os.path.join(DIR, name)) else 'none'


# Distances : liste « Résultats 2025 » du site officiel (3, 6, 10, 15, 25 km), relevée le 5 décembre 2026.
# Dénivelés et ravitaillements : FAQ 2026 de l'organisation (PDF « Infos pratiques »). Barrière du 25 km : règlement 2026.
# Noms : Finishers et Runtrail (6, 15, 25 km), Miles Republic (les cinq). Terrain 2026 : Runtrail.
# Horaires par course et tarifs : les calendriers se contredisent, on n'en reprend aucun.
D = [
    dict(km=3, nm='La Charlotte', tx="Le format le plus court des cinq.", ch="Catégories d'âge 2027 à confirmer"),
    dict(km=6, nm='La Cigaline', tx="Pâtures, passage à gué, chemins, sous-bois et pont de singe.", ch="10 m de dénivelé, 1 ravitaillement"),
    dict(km=10, nm='La Guarigette', tx="Le trail court.", ch="50 m de dénivelé, 2 ravitaillements"),
    dict(km=15, nm='La Cijossé', tx="Étangs, vergers, pépinières et fort de Maulde.", ch="70 m de dénivelé, 3 ravitaillements"),
    dict(km=25, nm='La Mara des bois', tx="Bois, sous-bois, vergers et un passage en Belgique.", ch="100 m de dénivelé, 5 ravitaillements, 4 h maximum"),
]

chat_css, chat_html, chat_js = block(dict(
    acc='#C6283A', acc1='#DA4A57', acc2='#8B1A2A', ink='#1A2A22', bg='#FFF8F6', rgb='198,40,58',
    ini='TF', font="'Figtree',system-ui,sans-serif", bottom=24,
    tz='Une question sur le Trail de la Fraise ?', small='Lecelles · Nord', title='Trail de la Fraise',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail de la Fraise</strong>.</p><p>Les 5 distances, la date 2027, le retrait des dossards, le stationnement… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information pour le moment. Sur le site en ligne, je transmets la question aux Clopains, les bénévoles qui organisent la course. En attendant, vous pouvez écrire à traildelafraise@gmail.com.",
    Q=[["🍓 Les 5 distances", "Quelles sont les 5 distances ?"], ["📅 Date 2027", "Quand a lieu l'édition 2027 ?"], ["🎽 Dossards", "Où retirer mon dossard ?"],
       ["🩺 Certificat", "Faut-il un certificat médical ?"], ["🅿️ Se garer", "Où se garer ?"], ["❤️ Les dons", "Où vont les dons ?"]],
    R=[
        [['tarif', 'prix', 'coute', 'cout ', 'trop cher', '€', 'payer', 'frais'], "Les tarifs 2027 ne sont pas encore publiés. En 2026, ils étaient indiqués au moment de l'inscription en ligne, avec 1 € de frais de gestion bancaire."],
        [['retrait', 'retirer', 'recuperer'], "En 2026, les dossards se retiraient à la salle des sports de Lecelles, le samedi de 10 h à 18 h et le dimanche matin, avec la carte de retrait et une pièce d'identité. Horaires 2027 à confirmer."],
        [['ceder', 'cession', 'revendre', 'transfer', 'rembours', 'annul', 'echange'], "D'après le règlement 2026 : pas de transfert de dossard sans demande à l'organisation, et pas de remboursement en cas d'absence ou d'abandon. Pour un cas particulier, écrivez à traildelafraise@gmail.com."],
        [['pps', 'certificat', 'licence', 'medical'], "Le certificat médical n'est plus demandé. Il faut une licence FFA en cours de validité ou un PPS, le parcours de prévention santé en ligne (5 €, valable un an). Les conditions pour les mineurs sont dans le règlement."],
        [['march', 'rando'], "Oui, on peut aussi marcher. En 2026, les marches partaient entre 10 h et 11 h, avec inscription sur place le samedi et le dimanche matin. Programme 2027 à confirmer."],
        [['inscri', 'njuko', 'complet', 'places', 'dossard'], "Les inscriptions se font en ligne, sur Njuko. En 2026, elles fermaient le jeudi avant la course à 20 h, et il restait une inscription sur place le samedi s'il y avait encore des dossards. Ouverture 2027 à confirmer. Participants plafonnés à 4 200 en 2025."],
        [['benevol', 'aider', 'coup de main'], "Plus de 200 bénévoles font le Trail de la Fraise, certains depuis la première édition. Pour proposer votre aide, écrivez à traildelafraise@gmail.com."],
        [['date', 'quand', '2027', 'prochaine'], "La date de l'édition 2027 est à confirmer par l'organisation. La dernière édition, la 22e, s'est courue le dimanche 24 mai 2026 à Lecelles."],
        [['heure', 'horaire', 'programme'], "Les horaires 2027 ne sont pas encore publiés. En 2026, les premiers coureurs partaient à 8 h 30 et les marches entre 10 h et 11 h."],
        [['parking', 'garer', 'stationn', 'voiture', 'comment venir', 'gare'], "Le stationnement est limité autour du départ : mieux vaut arriver tôt. En 2026, un plan d'accès et de stationnement était envoyé avec la carte de retrait. Les gares de Rosult et de Saint-Amand-les-Eaux sont à 3 km."],
        [['depart', 'lecelles', 'lieu', 'adresse', 'situe', 'ou est', 'ou a lieu', 'ou se trouve', 'salle'], "En 2026, le départ était donné à Lecelles, derrière l'école du centre, à la salle des sports : 1787 route de Roubaix. Lieu 2027 à confirmer."],
        [['denivele', 'd+', 'plat', 'difficile'], "Le parcours est roulant. En 2026 : 10 m de dénivelé sur le 6 km, 50 m sur le 10 km, 70 m sur le 15 km et 100 m sur le 25 km."],
        [['gobelet', 'ravit', 'gourde', 'flasque'], "En 2026 : 1 ravitaillement sur le 6 km, 2 sur le 10 km, 3 sur le 15 km et 5 sur le 25 km. Aucun gobelet n'est distribué : chacun vient avec son contenant, et un gobelet rétractable est offert au retrait des dossards."],
        [['barriere', 'temps limite', 'delai', '4 h'], "D'après le règlement 2026, le temps maximum sur le 25 km est de 4 h."],
        [['25', 'mara'], "La Mara des bois, 25 km : la plus longue des cinq distances. En 2026 : 100 m de dénivelé, 5 ravitaillements, 4 h maximum, avec des bois, des vergers et un passage en Belgique. Horaire et tarif 2027 à confirmer."],
        [['15', 'cijosse'], "La Cijossé, 15 km. En 2026 : 70 m de dénivelé, 3 ravitaillements, des étangs, des vergers, des pépinières et le fort de Maulde. Horaire et tarif 2027 à confirmer."],
        [['10', 'guarigette', 'gariguette'], "La Guarigette, 10 km : le trail court. En 2026 : 50 m de dénivelé et 2 ravitaillements. Horaire et tarif 2027 à confirmer."],
        [['6 km', '6km', 'cigaline'], "La Cigaline, 6 km. En 2026 : 10 m de dénivelé, 1 ravitaillement, des pâtures, un passage à gué et un pont de singe. Horaire et tarif 2027 à confirmer."],
        [['3 km', '3km', 'charlotte'], "La Charlotte, 3 km : le format le plus court des cinq. Les catégories d'âge, l'horaire et le tarif 2027 sont à confirmer."],
        [['enfant', 'kid', 'jeune', 'famille', 'garderie', 'gonflable'], "En 2026, il y avait des courses de 1 km et de 2 km, sans classement et avec une récompense pour tous. Pas de garderie, mais des jeux gonflables, sous la responsabilité des parents."],
        [['chien', 'poussette', 'joelette', 'fauteuil', 'handi'], "Les chiens ne sont pas autorisés sur les parcours, et les poussettes n'y passent pas, même tout-terrain. Le parcours n'est pas praticable en fauteuil, mais il convient aux équipes de joëlettes."],
        [['douche', 'vestiaire', 'consigne', 'sac', 'wc', 'toilette'], "En 2026 : pas de vestiaires ni de douches, des WC à l'extérieur de la salle et une consigne à l'intérieur de la salle des sports."],
        [['distance', 'course', 'km', 'variete', 'choisir', 'format'], "Cinq distances : La Charlotte (3 km), La Cigaline (6 km), La Guarigette (10 km), La Cijossé (15 km) et La Mara des bois (25 km). Chaque course porte le nom d'une variété de fraise."],
        [['parcours', 'trace', 'gpx', 'chemin', 'terrain', 'boue', 'prive'], "Plus de 40 km de chemins sont préparés pour la course : chemins, champs, gués, forêt et rivières. Environ la moitié du parcours traverse des propriétés privées, ouvertes pour l'occasion."],
        [['dons', 'don ', 'clown', 'arcad', 'couleurs de vie', 'association', 'solidar', 'reverse', '58', 'cause'], "Les sommes collectées sont reversées à trois associations : Les Clowns de l'Espoir, Arcad et Couleurs de Vie. En 2025, les Clopains leur ont remis 58 000 €, un record. En 2024 : 50 000 €."],
        [['clopain', 'organis', 'qui sont'], "La course est organisée par l'association Les Clopains : une vingtaine d'amis qui courent ensemble le dimanche matin, entourés de plus de 200 bénévoles."],
        [['medecin', 'secours', 'securite', 'protection civile', 'blesse', 'kine'], "Six médecins et la Protection civile sont présents sur la course. En 2026, des kinés attendaient aussi les coureurs à l'arrivée."],
        [['manger', 'restaur', 'boire', 'repas', 'animation', 'buvette', 'biere'], "Il y a une petite restauration et un bar sur place, et des animations autour de l'arrivée."],
        [['medaille', 'recompense', 'podium'], "Pas de médaille pour tous les arrivants : l'organisation préfère garder cet argent pour les associations. Les trois premières femmes et les trois premiers hommes de chaque course sont récompensés, et chaque participant reçoit un gobelet réutilisable."],
        [['reglement'], "Le règlement 2026 est en ligne sur le site de la course (lien dans la partie « Questions »). Celui de 2027 n'est pas encore publié."],
        [['resultat', 'classement', 'chrono'], "En 2026, les résultats étaient publiés dès la fin de la course et accessibles avec le QR code du dossard. D'après la presse locale, le chronométrage était assuré par Nordsport Chronométrage."],
        [['challenge', 'evasion'], "Le Trail de la Fraise compte pour le Challenge Nord Évasion, qui réunit 14 trails du département du Nord."],
        [['coureur', 'participant', 'monde', 'jauge', 'limite', 'combien'], "4 200 participants : c'est le plafond fixé en 2025 pour des raisons de sécurité. En 2024, la course avait réuni 4 500 coureurs et marcheurs."],
        [['histoire', 'creation', 'depuis', 'edition', '2005', 'fete', 'origine'], "Le Trail de la Fraise est né en 2005, à l'occasion de la Fête de la fraise de Lecelles. La 22e édition s'est courue le 24 mai 2026."],
        [['contact', 'mail', 'telephone', 'joindre', 'appeler', 'ecrire', 'facebook', 'instagram'], "Vous pouvez écrire à traildelafraise@gmail.com. La course est aussi sur Facebook et Instagram : les liens sont en bas de page."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail de la Fraise."],
        [['merci'], "Avec plaisir. Bonne préparation !"],
    ]))

CSS = r'''
:root{color-scheme:light;--fraise:#C6283A;--confiture:#8B1A2A;--feuille:#2D6A45;--sousbois:#17382A;--encre:#1A2A22;--rose:#FBEFEC;--akene:#E8C25A;--gris:#56635B;--ligne:rgba(26,42,34,.16);--f:'Figtree',system-ui,-apple-system,'Segoe UI',sans-serif;--ft:'Bricolage Grotesque','Figtree',system-ui,sans-serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:var(--encre);font:17px/1.6 var(--f)}
a{color:inherit}
a:focus-visible,summary:focus-visible,button:focus-visible{outline:3px solid var(--akene);outline-offset:3px}
.w{max-width:1160px;margin:0 auto;padding:0 32px}
h1,h2,h3{font-family:var(--ft);font-weight:800;letter-spacing:-.02em;line-height:1.02;margin:0}
p{margin:0 0 14px}
.maq{background:#0f1f17;color:#fff;font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--akene)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 26px;background:var(--fraise);color:#fff;text-decoration:none;font:700 16.5px/1 var(--f);border-radius:999px;transition:background .15s}
.btn:hover{background:var(--confiture)}
.btn.clair{background:rgba(255,255,255,.14);box-shadow:inset 0 0 0 2px rgba(255,255,255,.8)}
.btn.clair:hover{background:rgba(255,255,255,.26)}
.btn.blanc{background:#fff;color:var(--confiture)}
.btn.blanc:hover{background:var(--rose)}
/* aplat de repli des emplacements photo : vert sous-bois semé d'akènes */
.ph{background-color:var(--sousbois);background-repeat:no-repeat,repeat,no-repeat;background-size:cover,34px 34px,cover;background-position:var(--cadre,center),0 0,center}
.hero{--cadre:center 40%}
.terrain .img{--cadre:60% center}
.band{--cadre:42% 70%}
.jour .img{--cadre:56% center}
/* en-tête */
.hero{position:relative;color:#fff;isolation:isolate;display:flex;flex-direction:column;min-height:min(760px,92vh)}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(95deg,rgba(15,34,24,.9) 0,rgba(15,34,24,.66) 44%,rgba(15,34,24,.12) 78%),linear-gradient(0deg,rgba(15,34,24,.6) 0,transparent 30%)}
.nav{display:flex;align-items:center;gap:30px;padding:24px 0}
.wm{font:800 23px/1 var(--ft);letter-spacing:-.02em;text-decoration:none;display:flex;align-items:center;gap:11px}
.wm i{width:15px;height:15px;border-radius:50% 50% 50% 50%/42% 42% 58% 58%;background:var(--fraise);box-shadow:0 -5px 0 -2px #5FA873;flex:none}
.nav ul{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:28px}
.nav ul a{text-decoration:none;font-weight:600;font-size:16px}
.nav ul a:hover{text-decoration:underline;text-underline-offset:5px}
.hero .in{margin:auto 0;padding:48px 0 150px;max-width:660px}
.hero .ou{font:600 18px/1.2 var(--f);margin:0 0 16px;color:var(--akene)}
.hero h1{font-size:clamp(60px,9.4vw,136px);line-height:.92;letter-spacing:-.035em}
.hero .lead{font-size:20px;line-height:1.5;margin:26px 0 32px;max-width:31em}
.hero .row{display:flex;gap:14px;flex-wrap:wrap}
/* point d'étape 2027 */
.etape{position:relative;z-index:2;margin-top:-92px}
.etape dl{margin:0;background:#fff;border-radius:18px;box-shadow:0 14px 40px rgba(23,56,42,.16);display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.etape div{padding:24px 26px 22px;border-left:1px solid var(--ligne)}
.etape div:first-child{border-left:0}
.etape dt{font-size:15px;color:var(--gris);margin-bottom:6px}
.etape dd{margin:0;font:700 21px/1.2 var(--ft);letter-spacing:-.01em}
.etape dd small{display:block;font:400 15px/1.4 var(--f);letter-spacing:0;color:var(--gris);margin-top:5px}
.etape .att dd{color:var(--fraise)}
/* sections */
.sec{padding:104px 0}
.sec h2{font-size:clamp(40px,5vw,68px)}
.sec .lead{max-width:38em;font-size:19px;color:var(--gris);margin:20px 0 0}
/* la règle des distances */
.regle{position:relative;height:150px;margin:64px 20px 18px 8px}
.regle::before{content:"";position:absolute;left:0;right:0;top:86px;height:4px;border-radius:2px;background:var(--encre)}
.regle .zero{position:absolute;left:0;top:104px;font-size:14.5px;color:var(--gris)}
.regle a{position:absolute;top:0;transform:translateX(-50%);text-decoration:none;text-align:center;white-space:nowrap}
.regle a b{display:block;font:800 46px/1 var(--ft);letter-spacing:-.03em;color:var(--fraise)}
.regle a b small{font:600 15px/1 var(--f);letter-spacing:0;color:var(--gris);margin-left:3px}
.regle a::after{content:"";display:block;width:22px;height:22px;border-radius:50%;background:var(--fraise);border:5px solid #fff;box-shadow:0 0 0 2px var(--fraise);margin:25px auto 0}
.regle a span{display:block;margin-top:12px;font-weight:600;font-size:15.5px}
.regle a:hover span{text-decoration:underline;text-underline-offset:4px}
.regle a.fin{transform:translateX(-100%);text-align:right}
.regle a.fin::after{margin-right:-11px}
.fiches{list-style:none;margin:40px 0 0;padding:0;border-top:2px solid var(--encre)}
.fiches li{display:grid;grid-template-columns:140px minmax(0,.85fr) minmax(0,1.15fr) minmax(0,1fr);gap:28px;align-items:baseline;padding:24px 0;border-bottom:1px solid var(--ligne);scroll-margin-top:20px}
.fiches .k{font:800 44px/1 var(--ft);letter-spacing:-.03em}
.fiches .k small{font:600 16px/1 var(--f);letter-spacing:0;color:var(--gris);margin-left:4px}
.fiches h3{font-size:25px;letter-spacing:-.015em}
.fiches p{margin:0;color:var(--gris)}
.fiches .ch{color:var(--encre);font-weight:600}
.note{font-size:15.5px;color:var(--gris);margin:22px 0 0;max-width:52em}
/* le terrain */
.terrain{background:var(--rose)}
.terrain .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.86fr);gap:72px;align-items:center}
.terrain .img{aspect-ratio:4/5;border-radius:18px}
.faits{list-style:none;margin:34px 0 0;padding:0}
.faits li{display:grid;grid-template-columns:132px minmax(0,1fr);gap:22px;align-items:baseline;padding:16px 0;border-top:1px solid var(--ligne)}
.faits b{font:800 30px/1 var(--ft);letter-spacing:-.02em;color:var(--feuille)}
.faits a{font-weight:600}
/* bandeau photo */
.band{height:clamp(280px,40vw,520px);display:flex;align-items:flex-end;position:relative;isolation:isolate}
.band::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(15,34,24,.72) 0,transparent 55%)}
.band p{margin:0 auto;padding:0 32px 34px;max-width:1160px;width:100%;color:#fff;font:800 clamp(28px,3.6vw,50px)/1.05 var(--ft);letter-spacing:-.02em}
/* les dons */
.dons{background:var(--confiture);color:#fff}
.dons .top{display:grid;grid-template-columns:auto minmax(0,1fr);gap:64px;align-items:end;margin-top:44px}
.dons .somme{font:800 clamp(70px,11.4vw,146px)/.86 var(--ft);letter-spacing:-.05em;margin:0;white-space:nowrap}
.dons .somme small{display:block;font:600 19px/1.4 var(--f);letter-spacing:0;margin-top:20px;color:var(--akene)}
.dons .top p{font-size:19px;margin:0;color:#F9E7E4;max-width:30em}
.assos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:72px;border-top:1px solid rgba(255,255,255,.3)}
.assos div{padding:26px 30px 0 0}
.assos div+div{padding-left:30px;border-left:1px solid rgba(255,255,255,.3)}
.assos h3{font-size:25px;margin-bottom:10px;color:var(--akene)}
.assos p{margin:0;color:#F9E7E4;font-size:16.5px}
.assos a{font-weight:600;color:#fff}
/* les clopains et le jour de la course */
.jour .w{display:grid;grid-template-columns:minmax(0,.86fr) minmax(0,1fr);gap:72px;align-items:center}
.jour .img{aspect-ratio:3/2;border-radius:18px}
.jour h2{font-size:clamp(36px,4.2vw,56px)}
.jour p{margin:18px 0 0}
.jour ul{margin:22px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 26px}
.jour li{padding-left:22px;position:relative;font-weight:600}
.jour li::before{content:"";position:absolute;left:0;top:.52em;width:10px;height:10px;border-radius:50%;background:var(--fraise)}
/* questions */
.faq{background:var(--rose)}
.faq .w{display:grid;grid-template-columns:minmax(0,.62fr) minmax(0,1fr);gap:72px;align-items:start}
.faq .cote{position:sticky;top:32px}
.faq .docs{list-style:none;margin:28px 0 0;padding:0}
.faq .docs li{padding:12px 0;border-top:1px solid var(--ligne)}
.faq .docs a{font-weight:600}
.faq .docs small{display:block;color:var(--gris);font-size:14.5px}
.faq .liste h3{font-size:22px;letter-spacing:-.01em;margin:38px 0 14px;color:var(--confiture)}
.faq .liste h3:first-child{margin-top:8px}
.q{background:#fff;border-radius:14px;margin-bottom:10px}
.q summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:18px;padding:19px 22px;font:700 18.5px/1.3 var(--ft);letter-spacing:-.01em}
.q summary::-webkit-details-marker{display:none}
.q summary::after{content:"+";flex:none;width:30px;height:30px;border-radius:50%;background:var(--rose);color:var(--confiture);display:grid;place-items:center;font:700 20px/1 var(--f);transition:transform .2s}
.q[open] summary::after{transform:rotate(45deg);background:var(--fraise);color:#fff}
.q p{margin:0;padding:0 22px 20px;max-width:40em}
.q p+p{margin-top:-8px}
.q a{font-weight:600}
/* pied */
footer{background:var(--sousbois);color:#fff;padding:72px 0 120px;font-size:16px}
footer .w{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) minmax(0,1.1fr);gap:48px}
footer h3{font-size:24px;margin:0 0 14px;color:var(--akene)}
footer p{margin:0 0 8px}
footer .gros{font:800 clamp(19px,1.75vw,23px)/1.2 var(--ft);letter-spacing:-.01em;overflow-wrap:anywhere}
footer .small{font-size:13.5px;opacity:.72}
@media(max-width:1020px){
 .nav ul{display:none}
 .etape dl{grid-template-columns:repeat(2,minmax(0,1fr))}
 .etape div:nth-child(3){border-left:0}
 .etape div:nth-child(n+3){border-top:1px solid var(--ligne)}
 .terrain .w,.jour .w,.faq .w,.dons .top{grid-template-columns:minmax(0,1fr);gap:40px}
 .dons .top{gap:28px}
 .terrain .img{aspect-ratio:16/10;order:-1}
 .faq .cote{position:static}
 .fiches li{grid-template-columns:120px minmax(0,1fr);gap:6px 28px}
 .fiches p{grid-column:2}
}
@media(max-width:760px){
 body{font-size:16px}
 .w{padding:0 20px}
 .hero{min-height:0;--cadre:24% center}
 .band{--cadre:40% 70%}
 .hero::before{background:linear-gradient(180deg,rgba(15,34,24,.72) 0,rgba(15,34,24,.58) 40%,rgba(15,34,24,.9) 100%)}
 .nav{padding:18px 0}
 .hero .in{padding:26px 0 190px}
 .hero .ou{margin-bottom:10px}
 .hero .lead{font-size:18px;margin:18px 0 24px}
 .hero .row .btn{flex:1 1 100%}
 .etape{margin-top:-76px}
 .etape dl{grid-template-columns:minmax(0,1fr)}
 .etape div{border-left:0;padding:18px 20px 16px}
 .etape div+div{border-top:1px solid var(--ligne)}
 .sec{padding:68px 0}
 .sec .lead{font-size:17.5px}
 .regle{height:96px;margin:44px 14px 6px 6px}
 .regle::before{top:62px}
 .regle .zero{top:78px;font-size:13.5px}
 .regle a b{font-size:28px}
 .regle a b small,.regle a span{display:none}
 .regle a::after{width:18px;height:18px;border-width:4px;margin-top:21px}
 .regle a.fin::after{margin-right:-9px}
 .fiches{margin-top:26px}
 .fiches li{grid-template-columns:minmax(0,1fr);gap:6px;padding:20px 0}
 .fiches .k{font-size:36px}
 .fiches p{grid-column:auto}
 .faits li{grid-template-columns:104px minmax(0,1fr);gap:16px}
 .faits b{font-size:25px}
 .band p{padding:0 20px 24px}
 .dons .somme small{font-size:17px}
 .assos{grid-template-columns:minmax(0,1fr);margin-top:48px;border-top:0}
 .assos div,.assos div+div{padding:22px 0 0;border-left:0;border-top:1px solid rgba(255,255,255,.3);margin-top:22px}
 .jour ul{grid-template-columns:minmax(0,1fr)}
 .q summary{padding:17px 18px;font-size:17.5px}
 .q p{padding:0 18px 18px}
 footer{padding:56px 0 120px}
 footer .w{grid-template-columns:minmax(0,1fr);gap:34px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

# aplat de repli : akènes clairs sur vert sous-bois, puis dégradé ; la photo, si elle existe, passe par-dessus
SEED = 'radial-gradient(circle at 50% 50%,rgba(232,194,90,.16) 0 1.6px,transparent 2.2px)'


def bg(name, grad):
    return 'background-image:%s,%s,%s' % (photo(name), SEED, grad)


HERO_BG = bg('hero.jpg', 'linear-gradient(150deg,#2D6A45 0%,#17382A 55%,#5A1620 125%)')
ELNON_BG = bg('elnon.jpg', 'linear-gradient(200deg,#2D6A45,#17382A)')
LECELLES_BG = bg('lecelles.jpg', 'linear-gradient(90deg,#17382A,#2D6A45 60%,#8B1A2A 130%)')
CLOPAINS_BG = bg('clopains.jpg', 'linear-gradient(20deg,#8B1A2A,#C6283A)')

regle = ''.join(
    '<a href="#d%d"%s style="left:%s%%"><b>%d<small>km</small></b><span>%s</span></a>' % (
        d['km'], ' class="fin"' if d['km'] == 25 else '', d['km'] * 4, d['km'], d['nm']) for d in D)
fiches = ''.join(
    '<li id="d%d"><span class="k">%d<small>km</small></span><h3>%s</h3><p>%s</p><p class="ch">%s</p></li>\n' % (d['km'], d['km'], d['nm'], d['tx'], d['ch']) for d in D)

# Questions : FAQ 2026 de l'organisation (PDF « Infos pratiques ») et règlement 2026, relus le 5 décembre 2026.
# Tout ce qui est propre à une édition est daté « en 2026 ».
FAQ = [
    ("Avant de s'inscrire", [
        ("Quand a lieu l'édition 2027 ?", "<p>La date est à confirmer par l'organisation. La dernière édition, la 22e, s'est courue le dimanche 24 mai 2026.</p>"),
        ("Comment s'inscrire ?", "<p>En ligne, sur Njuko. En 2026, les inscriptions fermaient le jeudi avant la course à 20 h, dans la limite des dossards disponibles, avec 1 € de frais de gestion bancaire.</p><p>Une inscription sur place restait possible le samedi de 10 h à 18 h s'il restait des dossards, mais pas le dimanche pour les coureurs. Ouverture 2027 à confirmer.</p>"),
        ("Faut-il un certificat médical ?", f"<p>Non, il n'est plus demandé. Il faut une licence FFA en cours de validité ou un PPS, le parcours de prévention santé à remplir en ligne : 5 €, valable un an.</p><p>Les conditions pour les mineurs sont détaillées dans le <a href=\"{REG26}\">règlement</a>.</p>"),
        ("Peut-on céder son dossard ou se faire rembourser ?", f"<p>D'après le règlement 2026, aucun transfert n'est possible sans en faire la demande à l'organisation, et une absence ou un abandon ne donnent pas lieu à remboursement. Pour un cas particulier : <a href=\"mailto:{MAIL}\">{MAIL}</a>.</p>"),
    ]),
    ("Le jour de la course", [
        ("Où est le départ ?", "<p>En 2026 : à Lecelles, derrière l'école du centre, à la salle des sports, 1787 route de Roubaix. Les gares de Rosult et de Saint-Amand-les-Eaux sont à 3 km. Lieu 2027 à confirmer.</p>"),
        ("Où et quand retirer son dossard ?", "<p>En 2026 : à la salle des sports, le samedi de 10 h à 18 h et le dimanche matin, avec la carte de retrait et une pièce d'identité.</p><p>On peut retirer le dossard d'un proche avec sa carte de retrait et une copie de sa pièce d'identité.</p>"),
        ("Où se garer ?", f"<p>Le stationnement est limité autour du départ : mieux vaut arriver tôt. En 2026, un plan d'accès et de stationnement était envoyé avec la carte de retrait. Le <a href=\"{STAT}\">dernier plan en ligne</a> date de 2025.</p>"),
        ("Y a-t-il des douches, des vestiaires, une consigne ?", "<p>En 2026 : pas de vestiaires ni de douches, des WC à l'extérieur de la salle et une consigne à l'intérieur de la salle des sports.</p>"),
        ("Peut-on manger sur place ?", "<p>Oui : petite restauration et bar sur place.</p>"),
    ]),
    ("Sur les parcours", [
        ("Quel dénivelé, combien de ravitaillements ?", "<p>En 2026 : 6 km, 10 m de dénivelé et 1 ravitaillement ; 10 km, 50 m et 2 ravitaillements ; 15 km, 70 m et 3 ravitaillements ; 25 km, 100 m et 5 ravitaillements. Le 25 km est limité à 4 h.</p>"),
        ("Faut-il apporter son gobelet ?", "<p>Oui. Aucun gobelet n'est distribué sur les parcours : chacun court avec son contenant, gobelet réutilisable, flasque ou bidon. En 2026, un gobelet rétractable était offert à chaque participant au retrait des dossards.</p>"),
        ("Chiens, poussettes, joëlettes : qui peut venir ?", "<p>Les chiens ne sont pas autorisés et les poussettes ne passent pas, même tout-terrain. Le parcours n'est pas praticable en fauteuil, mais il convient aux équipes de joëlettes.</p>"),
        ("Y a-t-il des secours ?", "<p>Six médecins et la Protection civile sont présents sur la course. En 2026, des kinés attendaient aussi les coureurs à l'arrivée.</p>"),
    ]),
    ("En famille", [
        ("Et pour les enfants ?", "<p>En 2026, il y avait des courses de 1 km et de 2 km, sans classement et avec une récompense pour tous. Il n'y a pas de garderie, mais des jeux gonflables, sous la responsabilité des parents.</p>"),
        ("Peut-on marcher plutôt que courir ?", "<p>Oui. En 2026, les marches partaient entre 10 h et 11 h, avec inscription sur place le samedi de 10 h à 18 h et le dimanche à partir de 9 h 30. Programme 2027 à confirmer.</p>"),
    ]),
    ("Après l'arrivée", [
        ("Où trouver les résultats ?", f"<p>En 2026, ils étaient publiés dès la fin de la course et accessibles avec le QR code du dossard. Les classements 2023 sont aussi sur <a href=\"{FIN}\">Finishers</a>.</p>"),
        ("Y a-t-il une médaille ?", "<p>Pas pour tous les arrivants : l'organisation préfère garder cet argent pour les associations. Les trois premières femmes et les trois premiers hommes de chaque course sont récompensés.</p>"),
        ("Comment devenir bénévole ?", f"<p>Plus de 200 bénévoles font la course, certains depuis la première édition. Pour proposer votre aide, écrivez à <a href=\"mailto:{MAIL}\">{MAIL}</a>.</p>"),
    ]),
]
faq = ''
for gi, (titre, qs) in enumerate(FAQ):
    faq += '<h3>%s</h3>\n' % titre
    for qi, (q, r) in enumerate(qs):
        faq += '<details class="q"%s><summary>%s</summary>%s</details>\n' % (' open' if gi == 0 and qi == 0 else '', q, r)

credits = (' ' + CREDITS) if CREDITS else ''

PAGE = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Trail de la Fraise, Lecelles : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;600;700&display=swap">
<style>{CSS}{chat_css}</style></head><body>

<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Trail de la Fraise. Ce n'est pas le site officiel.</span><a href="{SITE}">Site officiel</a></div>

<header class="hero ph" id="haut" style="{HERO_BG}" aria-label="Trail de la Fraise. En fond, la plaine de la Scarpe : prairies, peupliers et rivière"><div class="w" style="width:100%;display:flex;flex-direction:column;flex:1">
 <nav class="nav" aria-label="Navigation principale">
  <a class="wm" href="#haut"><i aria-hidden="true"></i>Trail de la Fraise</a>
  <ul><li><a href="#distances">Les 5 distances</a></li><li><a href="#terrain">Le terrain</a></li><li><a href="#dons">Les dons</a></li><li><a href="#questions">Questions</a></li><li><a href="#contact">Contact</a></li></ul>
 </nav>
 <div class="in">
  <p class="ou">Lecelles, Nord</p>
  <h1>Trail de<br>la Fraise</h1>
  <p class="lead">Cinq distances de 3 à 25 km à travers champs, gués et forêt. Une course née à la Fête de la fraise en 2005, dont les recettes vont à trois associations.</p>
  <div class="row"><a class="btn" href="#distances">Voir les 5 distances</a><a class="btn clair" href="#questions">Lire les questions fréquentes</a></div>
 </div>
</div></header>

<section class="etape" aria-label="Où en est l'édition 2027"><div class="w">
 <dl>
  <div class="att"><dt>Édition 2027</dt><dd>Date à confirmer</dd></div>
  <div><dt>Dernière édition</dt><dd>Dimanche 24 mai 2026<small>22e édition</small></dd></div>
  <div><dt>Inscriptions</dt><dd>En ligne, sur Njuko<small>Ouverture 2027 à confirmer</small></dd></div>
  <div><dt>Participants</dt><dd>4 200 au maximum<small>Plafond fixé en 2025 pour la sécurité</small></dd></div>
 </dl>
</div></section>

<section class="sec" id="distances"><div class="w">
 <h2>Cinq distances,<br>cinq variétés de fraise</h2>
 <p class="lead">Charlotte, Cigaline, Mara des bois… ici, chaque course porte le nom d'une fraise. Les voici à l'échelle, de la plus courte à la plus longue.</p>
 <div class="regle" role="group" aria-label="Les cinq distances placées à l'échelle, de 0 à 25 km"><span class="zero" aria-hidden="true">Départ</span>{regle}</div>
 <ul class="fiches">
{fiches} </ul>
 <p class="note">Terrain, dénivelés et ravitaillements : ceux de l'édition 2026. Horaires de départ et tarifs 2027 à confirmer. En 2026, les premiers coureurs partaient à 8 h 30 et les marches entre 10 h et 11 h.</p>
</div></section>

<section class="sec terrain" id="terrain"><div class="w">
 <div>
  <h2>Des chemins ouverts pour un seul dimanche</h2>
  <p class="lead">Environ la moitié du parcours traverse des propriétés privées, ouvertes exceptionnellement aux coureurs le jour de la course. On y trouve des chemins, des champs, des gués, de la forêt et des rivières.</p>
  <ul class="faits">
   <li><b>+ 40 km</b><span>de chemins préparés pour la course</span></li>
   <li><b>50 %</b><span>du parcours en propriétés privées, ouvertes pour l'occasion</span></li>
   <li><b>14 trails</b><span>au <a href="{CNE}">Challenge Nord Évasion</a>, dont le Trail de la Fraise fait partie</span></li>
  </ul>
 </div>
 <div class="img ph" style="{ELNON_BG}" role="img" aria-label="L'Elnon, petite rivière qui coule entre Rumegies et Lecelles, et sa berge de terre"></div>
</div></section>

<div class="band ph" style="{LECELLES_BG}" role="img" aria-label="L'entrée de Lecelles : un champ, des maisons de brique et le clocher du village"><p>Tout part de Lecelles, et tout y revient.</p></div>

<section class="sec dons" id="dons"><div class="w">
 <h2>On court pour elles</h2>
 <div class="top">
  <div class="somme">58 000 €<small>remis aux associations en 2025, un record</small></div>
  <div>
   <p>Les sommes collectées par le Trail de la Fraise sont reversées à trois associations. En 2024, les Clopains leur avaient déjà remis 50 000 €. C'est aussi pour cela qu'il n'y a pas de médaille pour tous à l'arrivée.</p>
  </div>
 </div>
 <div class="assos">
  <div><h3>Les Clowns de l'Espoir</h3><p>Des clowns et des marchands de sable dans les services pédiatriques des Hauts-de-France. Depuis 2019, les Clopains ont financé l'équivalent de sept duos de clowns sur un an. <a href="{CLOWNS}">Faire un don</a></p></div>
  <div><h3>Arcad</h3><p>Des colis alimentaires distribués dans 16 villages autour de Lecelles, et des cadeaux de Noël pour les enfants des familles aidées.</p></div>
  <div><h3>Couleurs de Vie</h3><p>Un accompagnement pour les personnes touchées par le cancer, pour rompre l'isolement.</p></div>
 </div>
</div></section>

<section class="sec jour" id="clopains"><div class="w">
 <div class="img ph" style="{CLOPAINS_BG}" role="img" aria-label="Les Clopains sur scène avec le chèque de 58 000 euros remis aux associations en 2025"></div>
 <div>
  <h2>Une vingtaine de Clopains, plus de 200 bénévoles</h2>
  <p>Les Clopains, ce sont des amis qui courent ensemble le dimanche matin. Ils organisent le Trail de la Fraise, né en 2005 à l'occasion de la Fête de la fraise de Lecelles. Certains bénévoles sont là depuis la première édition.</p>
  <ul>
   <li>6 médecins sur la course</li>
   <li>La Protection civile</li>
   <li>Des ravitaillements sur chaque parcours</li>
   <li>Des animations</li>
   <li>Petite restauration et bar</li>
   <li>Course affiliée à la FFA</li>
  </ul>
  <p><a class="btn" href="mailto:{MAIL}?subject=B%C3%A9n%C3%A9vole%20au%20Trail%20de%20la%20Fraise">Proposer son aide par mail</a></p>
 </div>
</div></section>

<section class="sec faq" id="questions"><div class="w">
 <div class="cote">
  <h2>Questions fréquentes</h2>
  <p class="lead">Les réponses pratiques sont celles de l'édition 2026. Elles seront mises à jour dès que l'organisation aura confirmé 2027.</p>
  <ul class="docs">
   <li><a href="{FAQ26}">Infos pratiques 2026</a><small>Le document d'origine, en PDF</small></li>
   <li><a href="{REG26}">Règlement 2026</a><small>PDF</small></li>
   <li><a href="{STAT}">Plan de stationnement</a><small>PDF, version 2025</small></li>
  </ul>
 </div>
 <div class="liste">
{faq} </div>
</div></section>

<footer id="contact"><div class="w">
 <div><h3>Écrire aux Clopains</h3><p class="gros"><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{FB}">Groupe Facebook</a> et <a href="{IG}">Instagram</a></p></div>
 <div><h3>L'organisation</h3><p>Association Les Clopains<br>1201 route de Roubaix<br>59226 Lecelles</p><p>Inscriptions sur Njuko, ouverture 2027 à confirmer. <a href="{NJ26}">Voir la page 2026</a></p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le 5 décembre 2026 sur traildelafraise.fr, dans les infos pratiques et le règlement 2026, complétées par Finishers, Runtrail et Miles Republic pour le nom et le terrain des courses.{credits}</p></div>
</div></footer>
{chat_html}
{chat_js}
</body></html>
'''

os.makedirs(DIR, exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(PAGE)
print(OUT, len(PAGE))
