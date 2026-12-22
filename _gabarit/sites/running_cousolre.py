"""Maquette Running Cousolre (Cousolre, Nord, Avesnois) : premier site du club et de ses deux courses.
Six pages : accueil, Trail de la Vallée de la Thure (dimanche 11 avril 2027), Thure by Night (novembre, date à annoncer),
infos pratiques, le club, contact. Mise en page propre : site clair, vert bocage, titres en Fraunces, héros en deux volets.
Sources, relevées le 21 décembre 2026 : fiches Miles Republic des deux courses. La date 2027 de la nocturne n'est pas publiée.
Photos : celles du club, publiées sur ces deux fiches.
Usage : python3 _gabarit/sites/running_cousolre.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from chatbot import block
from running_cousolre_style import CSS

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'running-cousolre')
JOUR = 'https://fr.milesrepublic.com/event/trail-de-la-vallee-de-la-thure-993'
NUIT = 'https://fr.milesrepublic.com/event/trail-de-la-vallee-de-la-thure-by-night-9319'
FB = 'https://www.facebook.com/Trail-de-la-Vall%C3%A9e-de-la-Thure-417815559061925/'
RELEVE = '21 décembre 2026'

# Trail de la Vallée de la Thure, dimanche 11 avril 2027 (h, nom, précision, km affiché, km pour la barre, tarif)
J = [
    ('8 h 30', 'La Thure Endurance 42', '+851 m · à partir de 20 ans', '42 km', 42, '42 €'),
    ('8 h 30', 'La Légende de la Thure 30', '+551 m · à partir de 20 ans', '30 km', 30, '30 €'),
    ('10 h 00', 'La Thure Aventure 16', '+396 m · à partir de 18 ans', '16 km', 16, '16 €'),
    ('10 h 30', 'La Thure Express 12,5', '+326 m · à partir de 16 ans', '12,5 km', 12.5, '12 €'),
    ('10 h 30', 'Randonnée', '8 ou 12 km au choix, à la marche', '8 ou 12 km', 12, '5 €'),
    ('12 h 00', 'Les Jeunes coureurs de la Thure', 'enfants nés de 2015 à 2017', '800 m', 0.8, 'Gratuit'),
    ('12 h 00', 'La Mini Aventure de la Thure', 'enfants nés de 2018 à 2022', '350 m', 0.35, 'Gratuit'),
]
# Thure by Night : formats de la fiche, la date 2027 n'est pas publiée
N = [
    ('18 h 00', 'Rando', '8 ou 12 km au choix, à la marche', '8 ou 12 km', 12, ''),
    ('18 h 30', 'Le grand Trail', '+360 m de dénivelé', '16 km', 16, ''),
    ('18 h 30', 'Le petit Trail', '+311 m de dénivelé', '12,5 km', 12.5, ''),
]
ARR_J = [('2023', 197), ('2024', 187), ('2025', 230), ('2026', 640)]
ARR_N = [('2022', 116), ('2023', 207), ('2024', 176), ('2025', 290), ('2026', 278)]

chat_css, chat_html, chat_js = block(dict(
    acc='#2E5E44', acc1='#4A8363', acc2='#1D3A2B', ink='#1A241E', bg='#F6F3EA', rgb='46,94,68',
    ini='RC', font="'Work Sans',system-ui,sans-serif", bottom=24,
    tz='Une question sur nos courses ?', small='Cousolre · Avesnois', title='Running Cousolre', ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant de <strong>Running Cousolre</strong>.</p><p>Trail de la Vallée de la Thure, Thure by Night, inscriptions, dossards… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question au club. En attendant, vous pouvez écrire à Running Cousolre sur sa page Facebook.",
    Q=[["📅 Dates", "Quelles sont les dates ?"], ["🏃 Distances", "Quelles sont les distances ?"], ["📝 Inscriptions", "Comment s'inscrire ?"],
       ["🎽 Dossards", "Où retirer mon dossard ?"], ["🌙 By Night", "Et la course de nuit ?"], ["🥤 Ravitos", "Y a-t-il des ravitaillements ?"], ["👧 Enfants", "Y a-t-il des courses enfants ?"]],
    R=[
        [['tarif', 'prix', 'cout', '€', 'euro', 'payer', 'combien ca'], "Tarifs du Trail de la Vallée de la Thure 2027 : 42 km : 42 € · 30 km : 30 € · 16 km : 16 € · 12,5 km : 12 € · randonnée : 5 € · courses enfants : gratuites. Les tarifs de la Thure by Night ne sont pas encore publiés."],
        [['nuit', 'night', 'nocturne', 'novembre', 'frontale', 'lampe', 'soupe'], "La Thure by Night se court début novembre, de nuit, à la frontale : un petit trail de 12,5 km (+311 m), un grand trail de 16 km (+360 m) et une rando de 8 ou 12 km. Soupe maison à l'arrivée. La date 2027 sera bientôt annoncée ; la dernière édition a eu lieu le 7 novembre 2026."],
        [['inscri', 'engag', 'miles', 'place'], "Les inscriptions au Trail de la Vallée de la Thure se font en ligne sur Miles Republic. Elles sont ouvertes depuis le 1er décembre 2026 et ferment le dimanche 11 avril 2027 à 8 h 00. Celles de la Thure by Night ouvriront quand la date sera annoncée."],
        [['retrait', 'dossard', 'identite', 'epingle'], "Retrait des dossards le dimanche 11 avril 2027, à partir de 7 h 00 et jusqu'à 15 minutes avant chaque départ, au complexe sportif de Cousolre. Pièce d'identité obligatoire, pour votre dossard comme pour celui d'un proche. Les épingles ne sont pas fournies."],
        [['ravit', 'manger', 'boire', 'eco-cup', 'ecocup', 'gobelet'], "Ravitaillements : 42 km, deux sur le parcours et un à l'arrivée ; 30 km, un sur le parcours et un à l'arrivée ; 16 km et 12,5 km, un à l'arrivée. Pensez à apporter votre éco-cup : pas de gobelets jetables."],
        [['materiel', 'equipement', 'obligatoire', 'sac'], "Aucun matériel n'est obligatoire sur le Trail de la Vallée de la Thure. Apportez simplement votre éco-cup pour les ravitaillements. Sur la Thure by Night, la lampe frontale est indispensable."],
        [['enfant', 'jeune', 'kid', 'mini', 'gratuit'], "Deux courses enfants gratuites, à 12 h 00 : la Mini Aventure de la Thure, 350 m, pour les enfants nés de 2018 à 2022, et les Jeunes coureurs de la Thure, 800 m, pour ceux nés de 2015 à 2017."],
        [['rando', 'marche'], "Une randonnée de 8 ou 12 km au choix part à 10 h 30 le dimanche 11 avril 2027 (5 €). La Thure by Night propose aussi une rando de 8 ou 12 km, départ à 18 h 00."],
        [['quel age', 'age min', 'mineur', ' ans'], "Âges minimums du Trail de la Vallée de la Thure : 20 ans pour le 42 km et le 30 km, 18 ans pour le 16 km, 16 ans pour le 12,5 km."],
        [['parking', 'garer', 'douche', 'vestiaire', 'consigne', 'toilette', 'medaille', 'lot'], "Sur place : parking réservé aux participants, vestiaires, douches, toilettes et consignes. Chaque coureur reçoit un lot et une médaille à l'arrivée."],
        [['heure', 'horaire', 'depart', 'programme'], "Dimanche 11 avril 2027 : 42 km et 30 km à 8 h 30, 16 km à 10 h 00, 12,5 km et randonnée à 10 h 30, courses enfants à 12 h 00. Départs et arrivées au complexe sportif de Cousolre."],
        [['quand', 'date', '2027', 'quel jour', 'prochaine', 'edition', 'avril'], "Le Trail de la Vallée de la Thure a lieu le dimanche 11 avril 2027 à Cousolre. La Thure by Night se court début novembre : la date 2027 sera bientôt annoncée."],
        [['42', 'marathon', 'endurance'], "La Thure Endurance 42 : 42 km, +851 m, départ à 8 h 30, à partir de 20 ans, 42 €. Deux ravitaillements sur le parcours et un à l'arrivée."],
        [['30', 'legende'], "La Légende de la Thure 30 : 30 km, +551 m, départ à 8 h 30, à partir de 20 ans, 30 €. Un ravitaillement sur le parcours et un à l'arrivée."],
        [['16', 'aventure'], "La Thure Aventure 16 : 16 km, +396 m, départ à 10 h 00, à partir de 18 ans, 16 €. Ravitaillement à l'arrivée."],
        [['12', 'express', 'court', 'petit'], "La Thure Express 12,5 : 12,5 km, +326 m, départ à 10 h 30, à partir de 16 ans, 12 €. Ravitaillement à l'arrivée."],
        [['denivele', 'parcours', 'trace', 'balis', 'terrain', 'difficile'], "Le terrain est vallonné et accidenté, sur des chemins balisés. Dénivelés positifs : 851 m sur le 42 km, 551 m sur le 30 km, 396 m sur le 16 km, 326 m sur le 12,5 km."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'], "Le Trail de la Vallée de la Thure propose quatre distances : 12,5 km, 16 km, 30 km et 42 km, plus une randonnée de 8 ou 12 km et deux courses enfants. La Thure by Night propose 12,5 km et 16 km de nuit, et une rando."],
        [['resultat', 'classement', 'chrono', 'combien de', 'participant', 'arrivant'], "Le chronométrage est assuré par Chronolap et les résultats sont publiés sur Miles Republic. Le Trail de la Vallée de la Thure a compté 640 arrivants en 2026, la Thure by Night 278 le 7 novembre 2026."],
        [["c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'ville', 'adresse', 'cousolre', 'venir', 'acces', 'complexe', 'gymnase'], "Les deux courses se déroulent à Cousolre, dans le Nord (Avesnois). Départs et arrivées du Trail de la Vallée de la Thure au complexe sportif de Cousolre."],
        [['club', 'running cousolre', 'organisat', 'qui'], "Running Cousolre est le club organisateur des deux courses : le Trail de la Vallée de la Thure en avril et la Thure by Night en novembre."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler', 'facebook'], "Vous pouvez écrire au club sur sa page Facebook, Trail de la Vallée de la Thure. Le lien est sur la page Contact."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur les courses de Running Cousolre."],
    ]))

NAV = [('index.html', 'Accueil'), ('trail-de-la-thure.html', 'Trail de la Thure'), ('thure-by-night.html', 'Thure by Night'),
       ('infos.html', 'Infos pratiques'), ('club.html', 'Le club'), ('contact.html', 'Contact')]

LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#1D3A2B"/><path d="M5 27c5-9 8-9 12-3s6 5 9-1 5-6 9 2" fill="none" stroke="#C9DDB9" stroke-width="3" stroke-linecap="round"/><path d="M5 33h30" stroke="#86A871" stroke-width="3" stroke-linecap="round"/></svg>'

COUNT_JS = '''<script>
{
 const T=Date.parse('2027-04-11T08:30:00+02:00');
 const tick=()=>{let s=Math.max(0,Math.floor((T-Date.now())/1000));
  document.getElementById('cj').textContent=Math.floor(s/86400);
  document.getElementById('ch').textContent=Math.floor(s%86400/3600);
  document.getElementById('cm').textContent=Math.floor(s%3600/60)};
 tick();setInterval(tick,30000);
}
</script>'''


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    return ('''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>''' + titre + ''' · Running Cousolre : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Work+Sans:wght@400;500;600&display=swap">
<style>''' + CSS + chat_css + '''</style></head><body>

<div class="maq"><span>Maquette de site réalisée par EventLyx pour Running Cousolre. Ce n'est pas un site officiel.</span><a href="''' + FB + '''">Page Facebook du club</a></div>

<header class="top"><div class="w">
 <a class="logo" href="index.html">''' + LOGO + '''<span><b>Running Cousolre</b><small>Vallée de la Thure · Avesnois</small></span></a>
 <ul class="nav">''' + nav + '''</ul>
</div></header>
''' + corps + '''
<footer><div class="w">
 <div><h3>Running Cousolre</h3><p>Cousolre (Nord), en Avesnois</p><p>Trail de la Vallée de la Thure · Thure by Night</p><p><a href="''' + FB + '''">Page Facebook du club</a></p></div>
 <div><h3>Liens utiles</h3><p><a href="''' + JOUR + '''">Inscriptions au trail du 11 avril 2027</a></p><p><a href="''' + NUIT + '''">Fiche de la Thure by Night</a></p><p>Chronométrage : Chronolap</p></div>
 <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le ''' + RELEVE + ''' sur les fiches Miles Republic des deux courses.</p>
 <p class="small">Photos : Running Cousolre, publiées sur ces fiches.</p></div>
</div></footer>
''' + chat_html + extra_js + chat_js + '''
</body></html>
''')


def departs(rows, maxi):
    return '<ul class="dep">' + ''.join(
        '<li><span class="h">%s</span><span class="n"><b>%s</b><span>%s</span></span><span class="k"><em>%s</em><i style="width:%d%%"></i></span><span class="p">%s</span></li>'
        % (h, n, d, k, max(3, round(v / maxi * 100 * .62)), p) for h, n, d, k, v, p in rows) + '</ul>'


def barres(rows):
    m = max(v for _, v in rows)
    return '<ul class="bars">' + ''.join('<li><b>%d</b><i style="height:%d%%"></i>%s</li>' % (v, round(v / m * 78), a) for a, v in rows) + '</ul>'


exec(open(os.path.join(HERE, 'running_cousolre_pages.py'), encoding='utf-8').read())

os.makedirs(DIR, exist_ok=True)
for fichier, titre, corps, js in PAGES:
    out = page(fichier, titre, corps, js)
    open(os.path.join(DIR, fichier), 'w', encoding='utf-8').write(out)
    print(os.path.join(DIR, fichier), len(out))
