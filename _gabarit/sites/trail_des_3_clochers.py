"""Maquette Trail des 3 Clochers (Ambrières-les-Vallées, Mayenne) : édition du dimanche 28 mars 2027.
Premier vrai site de la course, qui n'a aujourd'hui qu'une page d'inscription Strayde et la page Facebook du club.
Vrai site à cinq pages : accueil (index.html), les trails (trails.html, une section par distance), les randos (randos.html),
infos pratiques (infos.html), contact (contact.html). En-tête, pied de page, bandeau maquette et assistant identiques partout.
Mise en page propre : site clair, bleu et jaune du logo de l'Athlétique Club Ambrières, titres en Archivo Narrow.
L'accueil s'ouvre sur un héros en deux volets puis sur le tableau des huit départs de la matinée, de 8 h 00 à 10 h 05.
Sources, relevées le 21 décembre 2026 : page Strayde de l'événement (épreuves, horaires, tarifs, places restantes),
règlement 2027 publié sur Strayde, page Facebook de l'Athlétique Club Ambrières (contact du club).
Deux écarts entre la page Strayde et le règlement sont signalés dans les pages (tarif de la rando 10 km, heure d'ouverture des dossards).
Photos : Wikimedia Commons (crédits dans le pied de page). La mise en forme est dans trail_des_3_clochers.css.
Usage : python3 _gabarit/sites/trail_des_3_clochers.py"""
import os, sys
from string import Template
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'trail-des-3-clochers')
SIGN = 'https://www.strayde.com/trail-des-3-clochers'
REGL = 'https://www.strayde.com/datas/2026/D4ZHzeSonXPOs4H5/docs/reglement-trail-des-3-clochers-2027_1.pdf'
BENE = 'https://www.strayde.com/volunteers/D4ZHzeSonXPOs4H5'
FB = 'https://www.facebook.com/ac.ambrieres'
CARTE = 'https://www.google.com/maps/search/?api=1&query=Parc+de+loisirs+de+Vaux+53300+Ambri%C3%A8res-les-Vall%C3%A9es'
MAIL = 'ac.ambrieres53@gmail.com'
TEL = '06 25 94 40 63'
RELEVE = '21 décembre 2026'

# Les huit épreuves. an = année de naissance la plus récente admise ; pl = places restantes au relevé (non affichées pour les randos).
T = [
    dict(id='50', race=1448, km=50, dp='800 m', h='8 h 00', eur='39 €', maj='3 €', an=2007, pl=117,
         txt="La grande boucle, et le premier départ de la matinée. Une barrière horaire est placée au kilomètre 32."),
    dict(id='35', race=1449, km=35, dp='450 m', h='9 h 00', eur='30 €', maj='3 €', an=2007, pl=111,
         txt="Le long format sans barrière horaire : 35 km de bocage, départ une heure après le 50 km."),
    dict(id='25', race=1450, km=25, dp='300 m', h='9 h 20', eur='24 €', maj='3 €', an=2009, pl=91,
         txt="Le format intermédiaire, 25 km et 300 m de dénivelé positif."),
    dict(id='18', race=1451, km=18, dp='240 m', h='9 h 40', eur='17 €', maj='3 €', an=2009, pl=106,
         txt="18 km et 240 m de dénivelé positif, pour une matinée de course sans se lever trop tôt."),
    dict(id='10', race=1452, km=10, dp='150 m', h='10 h 00', eur='12 €', maj='3 €', an=2011, pl=127,
         txt="Le format court, et le dernier départ des trails : 10 km et 150 m de dénivelé positif."),
]
R = [
    dict(id='r25', race=1453, km=25, h='8 h 05', eur='9 €', maj='1 €', an=2011,
         txt="La grande rando part juste après le 50 km, à 8 h 05."),
    dict(id='r18', race=1454, km=18, h='8 h 15', eur='8 €', maj='1 €', an=2016,
         txt="18 km à marcher, départ à 8 h 15."),
    dict(id='r10', race=1455, km=10, h='10 h 05', eur='7 €', maj='1 €', an=2019,
         txt="La rando familiale, départ à 10 h 05, juste après le 10 km trail."),
]

AGES = "Années de naissance admises : trails 50 et 35 km, 2007 et avant ; trails 25 et 18 km, 2009 et avant ; trail 10 km et rando 25 km, 2011 et avant ; rando 18 km, 2016 et avant ; rando 10 km, 2019 et avant."
chat_css, chat_html, chat_js = block(dict(
    acc='#184098', acc1='#2A56B8', acc2='#0F2559', ink='#141B2E', bg='#F5F6FA', rgb='24,64,152',
    ini='T3C', font="'Public Sans',system-ui,sans-serif", bottom=24,
    tz='Une question sur le trail ?', small='Dimanche 28 mars 2027', title='Trail des 3 Clochers',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail des 3 Clochers</strong>.</p><p>Distances, horaires, tarifs, dossards, restauration… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'organisation. En attendant : Jean-Noël Landemaine, " + TEL + " ou " + MAIL + ".",
    Q=[["📅 Date", "C'est quand ?"], ["🏃 Les trails", "Quels sont les trails ?"], ["🥾 Les randos", "Et les randos ?"], ["💶 Tarifs", "Quels sont les tarifs ?"],
       ["🎽 Dossards", "Où retirer mon dossard ?"], ["📝 Inscriptions", "Comment s'inscrire ?"], ["🍽️ Restauration", "Peut-on manger sur place ?"], ["💛 EnoSia", "Pour quelle association ?"]],
    R=[
        [['tarif', 'prix', 'cout', 'combien', '€', 'euro', 'payer', 'paiement', 'majoration'], "Tarifs en ligne (hors frais de gestion Strayde) : trails 50 km : 39 € · 35 km : 30 € · 25 km : 24 € · 18 km : 17 € · 10 km : 12 €. Randos 25 km : 9 € · 18 km : 8 € · 10 km : 7 € sur la page d'inscription (6 € dans le règlement). Le jour même : + 3 € pour les trails, + 1 € pour les randos."],
        [['restaur', 'manger', 'repas', 'buvette', 'boire', 'pique', 'dejeun'], "Buvette et restauration sur place, au Parc de loisirs de Vaux, avec une aire de pique-nique."],
        [['barriere', 'repli', 'km 32', 'kilometre 32'], "Sur le 50 km, une barrière horaire est placée au kilomètre 32 : il faut y passer avant 12 h 30. Après, vous êtes dirigé vers la fin du parcours du 35 km, soit 39 km au total."],
        [['sur place', 'jour meme', 'jour j', 'dernier moment'], "Inscription possible sur place le dimanche 28 mars à partir de 7 h 30 au Parc de Vaux, au plus tard 45 minutes avant le départ. Attention : seulement quelques dossards, et une majoration de 3 € (trails) ou 1 € (randos)."],
        [['reste', 'place', 'complet', 'limite'], "Places restantes relevées le " + RELEVE + " sur Strayde : 50 km, 117 · 35 km, 111 · 25 km, 91 · 18 km, 106 · 10 km, 127. Les places sont limitées ; le compteur des randos n'est pas affiché."],
        [['inscri', 'strayde', 'engag'], "Les inscriptions se font en ligne sur Strayde. Il reste possible de s'inscrire sur place le matin, à partir de 7 h 30 et au plus tard 45 minutes avant le départ, avec seulement quelques dossards et une majoration."],
        [['retrait', 'dossard'], "Retrait des dossards le jour de la course, au Parc de loisirs de Vaux, jusqu'à 20 minutes avant votre départ. Ouverture à 7 h 30 d'après la page d'inscription, 7 h 40 d'après le règlement."],
        [['enosia', 'association', 'cause', 'profit', 'solidaire', 'don'], "Le Trail des 3 Clochers est organisé au profit de l'association EnoSia. Je n'ai pas plus de détails pour le moment : l'organisation pourra vous en dire plus."],
        [['benevol', 'aider', 'coup de main'], "L'organisation cherche des bénévoles : un questionnaire est en ligne sur Strayde, le lien est sur la page Contact."],
        [['ravit', 'eau'], "Des points d'eau sont prévus sur chaque parcours, et un ravitaillement attend tous les coureurs à l'arrivée."],
        [['baton'], "Oui, les bâtons sont autorisés sur toutes les épreuves."],
        [['chrono', 'classement', 'resultat'], "Les trails sont chronométrés par Smil'Events27. Les randos, elles, se font sans chrono ni classement."],
        [['quel age', 'age min', 'mineur', 'enfant', 'naissance', 'jeune', 'famille'], AGES],
        [['annul', 'rembours'], "En cas de force majeure ou de conditions mettant en danger les participants, l'organisation peut annuler l'épreuve. Dans ce cas, le règlement ne prévoit aucun remboursement."],
        [['reglement', 'assurance', 'code de la route'], "Le règlement 2027 est publié sur la page Strayde de l'événement. À retenir : respect du code de la route sur les voies publiques, et assurance individuelle accident vivement recommandée."],
        [['certificat', 'pps', 'licence', 'medical'], "Le règlement 2027 ne précise pas les justificatifs demandés : le formulaire d'inscription Strayde vous indique ce qu'il faut fournir. En cas de doute, contactez l'organisation au " + TEL + "."],
        [['parking', 'garer', 'stationn', 'douche', 'vestiaire', 'consigne'], "Je n'ai pas cette information pour le moment. L'organisation vous répondra : " + TEL + " ou " + MAIL + "."],
        [['quand', 'date', '2027', 'quel jour', 'prochaine', 'edition'], "Le Trail des 3 Clochers a lieu le dimanche 28 mars 2027 à Ambrières-les-Vallées, en Mayenne. Premier départ à 8 h 00, dernier à 10 h 05."],
        [['heure', 'horaire', 'depart', 'programme'], "Dimanche 28 mars 2027 : 50 km à 8 h 00 · rando 25 km à 8 h 05 · rando 18 km à 8 h 15 · 35 km à 9 h 00 · 25 km à 9 h 20 · 18 km à 9 h 40 · 10 km à 10 h 00 · rando 10 km à 10 h 05."],
        [['rando', 'marche'], "Trois randos, sans chrono ni classement : 25 km (départ 8 h 05, 9 €), 18 km (8 h 15, 8 €) et 10 km (10 h 05, 7 € sur la page d'inscription). Bâtons autorisés."],
        [['50'], "Trail 50 km : 800 m de dénivelé positif, départ à 8 h 00, 39 €. Né(e)s en 2007 et avant. Barrière horaire au kilomètre 32, à 12 h 30."],
        [['35'], "Trail 35 km : 450 m de dénivelé positif, départ à 9 h 00, 30 €. Né(e)s en 2007 et avant."],
        [['25'], "Trail 25 km : 300 m de dénivelé positif, départ à 9 h 20, 24 €. Né(e)s en 2009 et avant. Il existe aussi une rando de 25 km, départ à 8 h 05, 9 €."],
        [['18'], "Trail 18 km : 240 m de dénivelé positif, départ à 9 h 40, 17 €. Né(e)s en 2009 et avant. Il existe aussi une rando de 18 km, départ à 8 h 15, 8 €."],
        [['10'], "Trail 10 km : 150 m de dénivelé positif, départ à 10 h 00, 12 €. Né(e)s en 2011 et avant. Il existe aussi une rando de 10 km, départ à 10 h 05."],
        [['parcours', 'trace', 'gpx', 'denivele', 'balis', 'bocage'], "Les parcours traversent le bocage autour d'Ambrières-les-Vallées. Dénivelés positifs : 800 m (50 km), 450 m (35 km), 300 m (25 km), 240 m (18 km), 150 m (10 km). Les tracés ne sont pas encore publiés."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'], "Cinq trails : 50 km (800 m D+), 35 km (450 m D+), 25 km (300 m D+), 18 km (240 m D+) et 10 km (150 m D+). Et trois randos de 25, 18 et 10 km."],
        [["c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'adresse', 'vaux', 'venir', 'acces', 'ambrieres'], "Départ et arrivée au Parc de loisirs de Vaux, 53300 Ambrières-les-Vallées (Mayenne). Les dossards s'y retirent aussi."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler', 'organisat', 'club', 'facebook'], "L'épreuve est organisée par l'Athlétique Club Ambrières. Renseignements : Jean-Noël Landemaine, " + TEL + " ou " + MAIL + ". Le club est aussi sur Facebook."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail des 3 Clochers."],
    ]))

CSS = open(os.path.join(HERE, 'trail_des_3_clochers.css'), encoding='utf-8').read()
K = dict(sign=SIGN, regl=REGL, bene=BENE, fb=FB, carte=CARTE, mail=MAIL, tel=TEL, telh='+33625944063', releve=RELEVE)


def tpl(s, **k):
    return Template(s).substitute(dict(K, **k))


NAV = [('index.html', 'Accueil'), ('trails.html', 'Les trails'), ('randos.html', 'Les randos'), ('infos.html', 'Infos pratiques'), ('contact.html', 'Contact')]

COUNT_JS = '''<script>
{
 const T=Date.parse('2027-03-28T08:00:00+02:00');
 const tick=()=>{let s=Math.max(0,Math.floor((T-Date.now())/1000));
  document.getElementById('cj').textContent=Math.floor(s/86400);
  document.getElementById('ch').textContent=Math.floor(s%86400/3600);
  document.getElementById('cm').textContent=Math.floor(s%3600/60)};
 tick();setInterval(tick,30000);
}
</script>'''


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    return tpl('''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>$titre · Trail des 3 Clochers 2027 : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Narrow:wght@600;700&family=Public+Sans:wght@400;500;600;700&display=swap">
<style>$css$chat_css</style></head><body>

<div class="maq"><span>Maquette de site réalisée par EventLyx pour le Trail des 3 Clochers. Ce n'est pas le site officiel.</span><a href="$sign">Page d'inscription officielle</a></div>

<header class="top"><div class="w">
 <a class="logo" href="index.html"><img src="logo.png" alt="Logo de l'Athlétique Club Ambrières" width="226" height="223"><span><b>Trail des 3 Clochers</b><small>Ambrières-les-Vallées · Mayenne</small></span></a>
 <ul class="nav">$nav</ul>
 <a class="btn" href="$sign">S'inscrire</a>
</div></header>
$corps
<footer><div class="w">
 <div><h3>L'organisation</h3><p>Athlétique Club Ambrières</p><p>6 place du Château, 53300 Ambrières-les-Vallées</p><p>Jean-Noël Landemaine · <a href="tel:$telh">$tel</a></p><p><a href="mailto:$mail">$mail</a></p></div>
 <div><h3>Liens officiels</h3><p><a href="$sign">Inscriptions sur Strayde</a></p><p><a href="$regl">Règlement 2027 (PDF)</a></p><p><a href="$fb">Page Facebook du club</a></p><p>Chronométrage : Smil'Events27</p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le $releve sur la page Strayde de l'événement, le règlement 2027 et la page Facebook de l'Athlétique Club Ambrières.</p>
 <p class="small">Photos, Wikimedia Commons : vue générale et église d'Ambrières-les-Vallées, bourg de Couesmes-Vaucé, Simon de l'Ouest (CC BY-SA 4.0) ; gadage du parc de loisirs de Vaux, JYB Devot (CC BY-SA 4.0).</p></div>
</div></footer>
$chat_html
$extra_js
$chat_js
</body></html>
''', titre=titre, css=CSS, chat_css=chat_css, nav=nav, corps=corps, chat_html=chat_html, extra_js=extra_js, chat_js=chat_js)


# ---------- accueil : les huit départs dans l'ordre de la matinée ----------
def minutes(v):
    a, b = v['h'].split(' h ')
    return int(a) * 60 + int(b)


tous = sorted([dict(v, trail=True, page='trails.html') for v in T] + [dict(v, trail=False, page='randos.html') for v in R], key=minutes)
departs = ''.join('''<li><a href="%(page)s#%(id)s"><span class="h">%(h)s</span><span class="g%(gc)s">%(g)s</span>
 <span class="k" style="--p:%(p)d"><b>%(km)d km</b><i></i></span><span class="d">%(d)s</span><span class="e">%(eur)s</span><span class="fl" aria-hidden="true">→</span></a></li>
''' % dict(v, gc='' if v['trail'] else ' r', g='Trail' if v['trail'] else 'Rando', p=v['km'] * 2,
           d=(v['dp'] + '<small>dénivelé +</small>') if v['trail'] else 'Sans chrono') for v in tous)

ACCUEIL = tpl('''
<section class="hero">
 <div class="tx">
  <p class="kick">Trails et randos dans le bocage du Nord-Mayenne</p>
  <h1>Trail des <span>3 Clochers</span></h1>
  <p class="date">Dimanche 28 mars 2027</p>
  <p class="lead">Cinq trails de 10 à 50 km et trois randos de 10 à 25 km, au départ du Parc de loisirs de Vaux, à Ambrières-les-Vallées.</p>
  <div class="acts"><a class="btn" href="$sign">S'inscrire sur Strayde</a><a class="btn l" href="trails.html">Voir les distances</a></div>
  <div class="count" aria-label="Temps restant avant le premier départ">
   <p>Premier départ, 8 h 00</p>
   <div><span><b id="cj">–</b>jours</span><span><b id="ch">–</b>heures</span><span><b id="cm">–</b>min</span></div>
  </div>
 </div>
 <div class="ph"><img src="hero.jpg" alt="Le bourg d'Ambrières-les-Vallées et le clocher de son église, vus des hauteurs" width="1800" height="1350"></div>
</section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Huit départs en une matinée</h2><p>Du 50 km à 8 h 00 à la rando de 10 km à 10 h 05 : tout le monde part et revient au Parc de loisirs de Vaux.</p></div>
 <ol class="dep">
$departs </ol>
 <p class="note">Tarifs en ligne, hors frais de gestion Strayde. Le jour même : + 3 € pour les trails, + 1 € pour les randos, dans la limite de quelques dossards.</p>
</div></section>

<section class="cause"><div class="w">
 <div><p class="kick">Une course solidaire</p><h2>Au profit de l'association EnoSia</h2></div>
 <div>
  <p>Le Trail des 3 Clochers est un événement sportif et convivial, organisé au profit de l'association EnoSia.</p>
  <p>Coureur ou marcheur, chaque dossard compte.</p>
  <div class="acts" style="margin-top:20px"><a class="btn b" href="$sign">Je m'inscris</a><a class="btn l" href="contact.html#benevoles">Devenir bénévole</a></div>
 </div>
</div></section>

<section class="sec alt"><div class="w">
 <div class="duo">
  <figure><img style="aspect-ratio:2/1;object-position:50% 100%" src="bocage.jpg" alt="Prairies, haies et clocher d'un village du bocage du Nord-Mayenne" width="1600" height="1043"><figcaption>Le bocage du Nord-Mayenne, ici à Couesmes-Vaucé, à quelques kilomètres d'Ambrières.</figcaption></figure>
  <div>
   <h2>100 % bocage</h2>
   <p>Des parcours nature, dans la campagne mayennaise, pour les sportifs aguerris comme pour ceux qui viennent simplement prendre l'air.</p>
   <ul>
    <li>Points d'eau sur tous les parcours, ravitaillement à l'arrivée.</li>
    <li>Bâtons autorisés sur toutes les épreuves.</li>
    <li>Buvette, restauration et aire de pique-nique sur place.</li>
   </ul>
   <div class="acts"><a class="btn b" href="infos.html">Lire les infos pratiques</a></div>
  </div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Une question ?</h2><p>L'assistant en bas à droite répond tout de suite. Pour le reste, l'organisation répond par téléphone ou par mail.</p></div>
 <div class="acts"><a class="btn b" href="contact.html">Contacter l'organisation</a><a class="btn l" href="randos.html">Voir les randos</a></div>
</div></section>
''', departs=departs)

# ---------- les trails : une section par distance ----------
BARRIERE = '<p class="bh"><b>Barrière horaire au kilomètre 32</b>Il faut y passer avant 12 h 30 pour continuer sur le 50 km. Après 12 h 30, vous êtes dirigé vers la fin du parcours du 35 km, soit 39 km au total.</p>'
sections_t = ''.join(tpl('''<section class="dist" id="$id"><div class="w">
 <div><div class="n">$km<small>km</small></div><p>Trail · $dp de dénivelé +</p></div>
 <div class="b">
  <h2>Trail $km km</h2>
  <p>$txt</p>
  <dl class="dl">
   <div><dt>Départ</dt><dd>$h<small>dimanche 28 mars</small></dd></div>
   <div><dt>Dénivelé +</dt><dd>$dp</dd></div>
   <div><dt>Tarif en ligne</dt><dd>$eur<small>+ frais de gestion · + $maj le jour même</small></dd></div>
   <div><dt>Ouvert aux</dt><dd>$an et avant<small>année de naissance</small></dd></div>
  </dl>
  $bh
  <span class="pl">$pl places restantes au $releve</span><a class="btn b" href="$sign/races/$race">S'inscrire au $km km</a>
 </div>
</div></section>
''', bh=BARRIERE if v['id'] == '50' else '', **v) for v in T)

TRAILS = tpl('''
<section class="pt"><div class="w">
 <p class="kick">Dimanche 28 mars 2027 · Parc de loisirs de Vaux</p>
 <h1>Les trails</h1>
 <p>Cinq distances chronométrées, de 10 à 50 km, sur des parcours 100 % bocage. Départ et arrivée au même endroit.</p>
 <div class="sauts">$sauts</div>
</div></section>
$sections
<section class="sec"><div class="w">
 <div class="sh"><h2>Sur les cinq trails</h2><p>Ce que prévoit le règlement 2027.</p></div>
 <div class="three">
  <div class="box"><h3>Ravitaillements</h3><p>Points d'eau sur chaque parcours, et un ravitaillement à l'arrivée pour toutes les courses.</p></div>
  <div class="box"><h3>Matériel</h3><p>Les bâtons sont autorisés. Prévoyez une tenue qui ne craint pas d'être abîmée.</p></div>
  <div class="box"><h3>Sur la route</h3><p>Les coureurs respectent le code de la route lorsqu'ils empruntent des voies publiques.</p></div>
 </div>
 <p class="note">Chronométrage : Smil'Events27. Le règlement complet est en ligne : <a href="$regl">règlement 2027 (PDF)</a>.</p>
</div></section>
''', sauts=''.join('<a href="#%s">%d km</a>' % (v['id'], v['km']) for v in T), sections=sections_t)

# ---------- les randos ----------
sections_r = ''.join(tpl('''<section class="dist" id="$id"><div class="w">
 <div><div class="n">$km<small>km</small></div><p>Rando · sans chrono</p></div>
 <div class="b">
  <h2>Rando $km km</h2>
  <p>$txt</p>
  <dl class="dl">
   <div><dt>Départ</dt><dd>$h<small>dimanche 28 mars</small></dd></div>
   <div><dt>Classement</dt><dd>Aucun<small>ni chrono, ni classement</small></dd></div>
   <div><dt>Tarif en ligne</dt><dd>$eur<small>$sous</small></dd></div>
   <div><dt>Ouverte aux</dt><dd>$an et avant<small>année de naissance</small></dd></div>
  </dl>
  <a class="btn b" href="$sign/races/$race">S'inscrire à la rando $km km</a>
 </div>
</div></section>
''', sous=("tarif de la page d'inscription ; le règlement indique 6 €" if v['id'] == 'r10' else '+ frais de gestion · + ' + v['maj'] + ' le jour même'), **v) for v in R)

RANDOS = tpl('''
<section class="pt"><div class="w">
 <p class="kick">Dimanche 28 mars 2027 · Parc de loisirs de Vaux</p>
 <h1>Les randos</h1>
 <p>Trois parcours à marcher, de 10 à 25 km, sans chrono ni classement. Même départ et même arrivée que les trails.</p>
 <div class="sauts">$sauts</div>
</div></section>
$sections
<section class="sec"><div class="w">
 <div class="duo">
  <div>
   <h2>Marcher à son rythme</h2>
   <p>Les randos partagent l'ambiance de la matinée : points d'eau sur les circuits, bâtons autorisés, puis buvette et restauration au retour.</p>
   <p>La rando de 10 km est ouverte aux enfants nés en 2019 et avant, celle de 18 km à ceux nés en 2016 et avant.</p>
   <div class="acts" style="margin-top:20px"><a class="btn b" href="infos.html">Infos pratiques</a><a class="btn l" href="trails.html">Voir les trails</a></div>
  </div>
  <figure><img src="eglise.jpg" alt="L'église d'Ambrières-les-Vallées et son clocher sous un ciel bleu" width="1600" height="1200"><figcaption>L'église d'Ambrières-les-Vallées.</figcaption></figure>
 </div>
</div></section>
''', sauts=''.join('<a href="#%s">%d km</a>' % (v['id'], v['km']) for v in R), sections=sections_r)

# ---------- infos pratiques ----------
lignes = ''.join('<tr><td>%s %d km</td><td>%s</td><td>%s</td><td>+ %s</td><td>%d et avant</td></tr>'
                 % ('Trail' if v['trail'] else 'Rando', v['km'], v['h'], v['eur'] + (' *' if v['id'] == 'r10' else ''), v['maj'], v['an']) for v in tous)

INFOS = tpl('''
<section class="pt"><div class="w">
 <p class="kick">Avant de venir</p>
 <h1>Infos pratiques</h1>
 <p>S'inscrire, retirer son dossard, se restaurer, trouver le Parc de loisirs de Vaux : l'essentiel pour le dimanche 28 mars 2027.</p>
 <div class="sauts"><a href="#inscriptions">Inscriptions</a><a href="#dossards">Dossards</a><a href="#restauration">Restauration</a><a href="#lieu">Le lieu</a></div>
</div></section>

<section class="sec" id="inscriptions"><div class="w">
 <div class="sh"><h2>Inscriptions</h2><p>En ligne de préférence : les places sont limitées, et il n'y aura que quelques dossards le matin même.</p></div>
 <div class="two">
  <div class="box"><h3>En ligne, sur Strayde</h3><p>Le plus simple et le moins cher. Les tarifs s'entendent hors frais de gestion de la plateforme.</p><p><a class="btn" href="$sign">Ouvrir la page d'inscription</a></p></div>
  <div class="box"><h3>Sur place, le matin</h3><p>Au Parc de Vaux à partir de 7 h 30, au plus tard 45 minutes avant le départ.</p><p>Majoration de 3 € pour les trails et de 1 € pour les randos. Seulement quelques dossards.</p></div>
 </div>
 <div class="tbw" style="margin-top:34px"><table class="tb">
  <tr><th>Épreuve</th><th>Départ</th><th>Tarif en ligne</th><th>Le jour même</th><th>Né(e)s en</th></tr>
  $lignes
 </table></div>
 <p class="note">* Rando 10 km : 7 € sur la page d'inscription, 6 € dans le règlement. Places restantes sur les trails au $releve : 50 km, 117 · 35 km, 111 · 25 km, 91 · 18 km, 106 · 10 km, 127.</p>
</div></section>

<section class="sec alt" id="dossards"><div class="w">
 <div class="sh"><h2>Retrait des dossards</h2><p>Tout se passe le matin de la course, au Parc de loisirs de Vaux.</p></div>
 <div class="three">
  <div class="box"><h3>Quand</h3><p class="gd">Dès 7 h 30</p><p>Le jour de la course. La page d'inscription annonce 7 h 30, le règlement 7 h 40.</p></div>
  <div class="box"><h3>Jusqu'à</h3><p class="gd">20 min avant</p><p>Le retrait ferme 20 minutes avant le départ de votre épreuve.</p></div>
  <div class="box"><h3>Où</h3><p class="gd">Parc de Vaux</p><p>Parc de loisirs de Vaux, 53300 Ambrières-les-Vallées.</p></div>
 </div>
</div></section>

<section class="sec" id="restauration"><div class="w">
 <div class="sh"><h2>Restauration et ravitaillements</h2><p>De quoi tenir sur le parcours, et de quoi rester après l'arrivée.</p></div>
 <div class="three">
  <div class="box"><h3>Sur le parcours</h3><p>Des points d'eau sur chacun des circuits, trails comme randos.</p></div>
  <div class="box"><h3>À l'arrivée</h3><p>Un ravitaillement pour toutes les courses.</p></div>
  <div class="box"><h3>Au parc</h3><p>Buvette et restauration sur place, avec une aire de pique-nique.</p></div>
 </div>
</div></section>

<section class="sec alt" id="lieu"><div class="w">
 <div class="duo">
  <figure><img src="vaux.jpg" alt="Un ancien gadage en granit, broyeur à pommes à meule de pierre, sur la pelouse du parc de loisirs de Vaux" width="1600" height="1016"><figcaption>Le parc de loisirs de Vaux et son ancien gadage, un broyeur à pommes.</figcaption></figure>
  <div>
   <h2>Le Parc de loisirs de Vaux</h2>
   <p>Départ et arrivée de toutes les épreuves, retrait des dossards, buvette et restauration : tout est au même endroit, à Ambrières-les-Vallées (53300).</p>
   <div class="acts" style="margin:20px 0"><a class="btn b" href="$carte">Voir sur la carte</a></div>
   <p class="note">Stationnement, vestiaires et douches ne sont pas encore précisés par l'organisation.</p>
  </div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>À savoir</h2><p>Quelques points du règlement 2027, à lire avant de s'inscrire.</p></div>
 <div class="two">
  <div class="box"><h3>Annulation</h3><p>En cas de force majeure ou de conditions mettant en danger les participants, l'organisation peut annuler l'épreuve. Aucun remboursement n'est alors possible.</p></div>
  <div class="box"><h3>Assurance</h3><p>L'organisation est assurée en responsabilité civile. Une assurance individuelle accident est vivement recommandée à chaque participant.</p></div>
  <div class="box"><h3>Droit à l'image</h3><p>En participant, vous autorisez les organisateurs à utiliser les photos et vidéos prises pendant l'événement.</p></div>
  <div class="box"><h3>Le texte complet</h3><p>Le règlement 2027 est publié sur la page Strayde de l'événement.</p><p><a href="$regl">Ouvrir le règlement (PDF) →</a></p></div>
 </div>
</div></section>
''', lignes=lignes)

# ---------- contact ----------
CONTACT = tpl('''
<section class="pt"><div class="w">
 <p class="kick">L'organisation</p>
 <h1>Contact</h1>
 <p>Le Trail des 3 Clochers est organisé par l'Athlétique Club Ambrières, club d'athlétisme et de running créé en 2016 et ouvert à tous, quels que soient le niveau et les objectifs.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="ct">
  <div class="carte">
   <p class="kick">Renseignements sur le trail</p>
   <h2>Jean-Noël Landemaine</h2>
   <a class="gd" href="tel:$telh">$tel</a>
   <a class="gd" href="mailto:$mail" style="margin-top:4px">$mail</a>
   <p>Athlétique Club Ambrières, 6 place du Château, 53300 Ambrières-les-Vallées.</p>
   <a class="btn" href="mailto:$mail?subject=Trail%20des%203%20Clochers%202027">Envoyer un mail</a>
  </div>
  <div>
   <p class="kick" style="color:var(--bleu)">La réponse est peut-être déjà là</p>
   <div class="qr">
    <a href="trails.html"><b>Quelle distance choisir ?</b><span>Les cinq trails, avec dénivelés, horaires et tarifs.</span></a>
    <a href="infos.html#dossards"><b>Où et quand retirer mon dossard ?</b><span>Le matin même, au Parc de loisirs de Vaux.</span></a>
    <a href="infos.html#inscriptions"><b>Peut-on s'inscrire sur place ?</b><span>Oui, avec quelques dossards et une majoration.</span></a>
    <a href="$fb"><b>Suivre le club</b><span>La page Facebook de l'Athlétique Club Ambrières.</span></a>
   </div>
  </div>
 </div>
</div></section>

<section class="sec alt" id="benevoles"><div class="w">
 <div class="sh"><h2>Devenir bénévole</h2><p>Une matinée comme celle-là ne tient que grâce aux bénévoles. L'organisation a mis un questionnaire en ligne.</p></div>
 <div class="acts"><a class="btn b" href="$bene">Répondre au questionnaire bénévole</a></div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><h2>Les pages officielles</h2><p>Pour s'inscrire, consulter la liste des inscrits ou lire le règlement.</p></div>
 <div class="three">
  <div class="box"><h3>Inscriptions</h3><p>La page de l'événement sur Strayde.</p><p><a href="$sign">Ouvrir Strayde →</a></p></div>
  <div class="box"><h3>Liste des inscrits</h3><p>Mise à jour par la plateforme d'inscription.</p><p><a href="$sign/registration-list">Voir la liste →</a></p></div>
  <div class="box"><h3>Règlement 2027</h3><p>Le texte complet, en PDF.</p><p><a href="$regl">Ouvrir le règlement →</a></p></div>
 </div>
</div></section>
''')

PAGES = [('index.html', 'Accueil', ACCUEIL, COUNT_JS), ('trails.html', 'Les trails', TRAILS, ''), ('randos.html', 'Les randos', RANDOS, ''),
         ('infos.html', 'Infos pratiques', INFOS, ''), ('contact.html', 'Contact', CONTACT, '')]
os.makedirs(DIR, exist_ok=True)
for fichier, titre, corps, js in PAGES:
    out = page(fichier, titre, corps, js)
    open(os.path.join(DIR, fichier), 'w', encoding='utf-8').write(out)
    print(os.path.join(DIR, fichier), len(out))
