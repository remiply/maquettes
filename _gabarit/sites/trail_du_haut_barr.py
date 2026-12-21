"""Maquette Trail du Haut-Barr (Saverne, Bas-Rhin) : 8e édition, dimanche 7 mars 2027.
Vrai site à cinq pages : accueil (index.html), les courses et leurs parcours (courses.html), infos pratiques (infos.html),
le club (club.html), contact (contact.html). En-tête, pied de page, bandeau maquette et assistant identiques sur chaque page.
Mise en page propre : noir et blanc du logo des Trailers de la Rose sur papier clair, une seule touche de rose,
titres en Sofia Sans Extra Condensed. L'accueil s'organise autour du tableau des départs du dimanche matin ;
chaque course a sa carte et son profil, dessinés à partir de la trace officielle.
Sources, relevées le 21 décembre 2026 : règlement 2027 et pages du site trailduhautbarr.com, page d'inscription Sporkrono
(tarifs, horaires, état des places), fiche GoTrail, traces officielles (GPX du site, identiques aux tracés OpenRunner),
page HelloAsso et page Facebook des Trailers de la Rose. Les lieux traversés sont lus sur la trace (noms OpenStreetMap).
Les tracés simplifiés sont dans trail_du_haut_barr_traces.json.
Photos : site officiel du trail ; château du Haut-Barr : Wikimedia Commons (crédit dans le pied de page).
Usage : python3 _gabarit/sites/trail_du_haut_barr.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chatbot import block

ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'trail-du-haut-barr')
T = json.load(open(os.path.join(HERE, 'trail_du_haut_barr_traces.json'), encoding='utf-8'))
SITE = 'https://www.trailduhautbarr.com/'
SIGN = 'https://in.sporkrono-inscriptions.fr/thb2027/'
SPORK = 'https://sporkrono.fr/courses/2189792184/trail-du-haut-barr/'
REGL = SITE + 'documents/reglement-trail-du-haut-barr.pdf'
CARTE = 'https://framacarte.org/fr/map/saverne-trail-du-haut-barr_40306'
HELLO = 'https://www.helloasso.com/associations/les-trailers-de-la-rose'
FB = 'https://www.facebook.com/LesTrailersdelaRose'
FBT = 'https://www.facebook.com/trailHautBarr'
INSTA = 'https://www.instagram.com/TrailDuHautBarr/'
PPS = 'https://pps.athle.fr/'
OT = 'http://www.tourisme-saverne.fr/'
MAIL = 'trailers.rose@gmail.com'
RELEVE = '21 décembre 2026'

# Les quatre formats, dans l'ordre des départs du dimanche matin.
F = [
    dict(id='thb52', k='52km', code='THB 52', nm='Le trail long', km='52', dp='2 100', h='7 h 00', eur='42 €', ok=True,
         age="Né(e)s jusqu'en 2007 (à partir d'espoirs)", baton='Autorisés', eau='1 à 1,5 litre',
         rav='Trois : km 22, km 36 (Herrgott) et km 44 (Stambach, au retour)',
         bh='Km 22 à 10 h 30 · km 44 à 14 h 30 · arrivée à 16 h 00 au plus tard',
         gpx='thb-2027-52km.gpx', orun='https://www.openrunner.com/route-details/23141220',
         txt="La grande boucle : elle reprend le début du 29 km jusqu'à Stambach, puis part chercher la grotte Saint-Vit, "
             "le château de Greifenstein et le Saut du Prince Charles avant de revenir par le Brotsch, les Géroldseck et le Haut-Barr."),
    dict(id='thb29', k='29km', code='THB 29', nm='Le trail court', km='29', dp='1 200', h='9 h 00', eur='26 €', ok=False,
         age="Né(e)s jusqu'en 2007 (à partir d'espoirs)", baton='Autorisés', eau='1 à 1,5 litre',
         rav='Deux : km 7 et km 22 (Stambach)',
         bh='Km 22 à 13 h 00 · arrivée à 16 h 00 au plus tard',
         gpx='thb-2027-29km.gpx', orun='https://www.openrunner.com/route-details/23143531',
         txt="Le Brotsch d'entrée, puis le point haut du parcours au Geissfels, le château d'Ochsenstein et la descente sur Stambach. "
             "Le retour repasse par la tour du Brotsch avant d'enchaîner les ruines jusqu'au Haut-Barr."),
    dict(id='marche', k='marche', code='MNHB 7', nm='La marche nordique', km='7', dp='250', h='9 h 15', eur='10 €', ok=True,
         age="Pas de condition d'âge indiquée", baton='Les vôtres, évidemment', eau='0,5 litre',
         rav='Aucun ravitaillement sur le parcours',
         bh='Non chronométrée',
         gpx='thb-2027-marche.gpx', orun='',
         txt="La nouveauté 2027, née de l'ouverture d'une section marche nordique au club. Environ 7 km qui empruntent en partie "
             "les sentiers du 13 km. Pas de chrono, pas d'arbitre : on marche avec ses bâtons, sans courir."),
    dict(id='thb13', k='13km', code='THB 13', nm='Le trail sprint', km='13,5', dp='450', h='10 h 30', eur='16 €', ok=False,
         age="Né(e)s jusqu'en 2009 (à partir de juniors)", baton='Interdits', eau='0,5 litre',
         rav='Un : km 7 (Schaeferplatz)',
         bh='Arrivée à 16 h 00 au plus tard',
         gpx='thb-2027-13km.gpx', orun='https://www.openrunner.com/route-details/23143548',
         txt="Le format pour découvrir : la montée à la tour du Brotsch, le rocher du Brotsch, puis le retour par les deux Géroldseck, "
             "la tour du télégraphe Chappe et le château du Haut-Barr."),
]
BYK = {f['k']: f for f in F}

chat_css, chat_html, chat_js = block(dict(
    acc='#B4234C', acc1='#CC4A6E', acc2='#7E1432', ink='#17171A', bg='#F7F4EE', rgb='180,35,76',
    ini='THB', font="'Sofia Sans',system-ui,sans-serif", bottom=24,
    tz='Une question sur le trail ?', small='Dimanche 7 mars 2027', title='Trail du Haut-Barr',
    ph='Posez votre question…',
    hello="<p>Bonjour ! 👋 Je suis l'assistant du <strong>Trail du Haut-Barr</strong>.</p><p>Formats, places restantes, dossards, barrières horaires, matériel… posez-moi votre question !</p>",
    fallback="Je n'ai pas cette information. Sur le site en ligne, je transmets la question à l'organisation. En attendant, vous pouvez écrire à " + MAIL + ".",
    Q=[["📅 Date", "C'est quand ?"], ["🏃 Les formats", "Quelles sont les courses ?"], ["📝 Places", "Reste-t-il des places ?"],
       ["🎽 Dossards", "Où retirer mon dossard ?"], ["⏱️ Barrières", "Quelles sont les barrières horaires ?"],
       ["💶 Tarifs", "Quels sont les tarifs ?"], ["🎒 Matériel", "Quel matériel prévoir ?"], ["🥾 Marche", "Et la marche nordique ?"]],
    R=[
        [['tarif', 'prix', 'cout', '€', 'euro', 'payer', 'combien'], "Tarifs 2027 : 52 km : 42 € · 29 km : 26 € · 13 km : 16 € · marche nordique : 10 €. Ils comprennent les frais d'inscription en ligne et 1 € solidaire reversé au projet « En selle pour elles » de l'association Raid2Vous."],
        [['annul', 'rembours', 'transfer', 'revend', 'ceder', 'echang'], "Annulation ou transfert de dossard possibles jusqu'au dimanche précédant la course, depuis votre dossier Sporkrono, sans justificatif. En cas d'annulation, l'inscription est remboursée, hors 1 € de don et frais d'inscription en ligne."],
        [['complet', 'attente', 'place', 'reste', 'dispo'], "Au " + RELEVE + " : le 29 km et le 13 km sont complets, avec une liste d'attente ouverte sur Sporkrono. Il reste des places sur le 52 km et sur la marche nordique. Jauges : 500 places par course, 100 pour la marche."],
        [['sur place', 'jour j', 'dernier moment'], "Sauf annonce contraire sur les réseaux sociaux la semaine précédant l'épreuve, il n'y a pas d'inscription sur place. Les inscriptions en ligne ferment le mercredi 3 mars 2027 à 23 h 59."],
        [['inscri', 'sporkrono', 'engag'], "Les inscriptions se font en ligne sur Sporkrono, jusqu'au mercredi 3 mars 2027 à 23 h 59. Au " + RELEVE + " : places disponibles sur le 52 km et la marche nordique ; 29 km et 13 km complets, avec liste d'attente."],
        [['retrait', 'dossard'], "Les dossards se retirent en personne au stade du Haut-Barr, rue Jean de Manderscheid à Saverne, le dimanche matin à partir de 6 h 00 et jusqu'à 30 minutes avant le départ de votre épreuve."],
        [['barriere', 'limite', 'elimin', 'dnf', 'delai'], "Barrières horaires : 52 km : km 22 à 10 h 30 et km 44 à 14 h 30 · 29 km : km 22 à 13 h 00 · toutes épreuves : arrivée au plus tard à 16 h 00."],
        [['ravit', 'manger', 'gobelet', 'eco-cup', 'ecocup'], "Ravitaillements : 52 km : km 22, km 36 (Herrgott) et km 44 (Stambach) · 29 km : km 7 et km 22 (Stambach) · 13 km : km 7 (Schaeferplatz) · aucun sur la marche. Prévoyez votre gobelet : aucun n'est fourni, ni sur le parcours ni à l'arrivée."],
        [['baton'], "Les bâtons sont autorisés sur le 29 km, le 52 km et la marche nordique. Ils sont interdits sur le 13 km."],
        [['pps', 'certificat', 'licence', 'medical', 'mineur', 'etranger', 'document', 'papier'], "Pour les courses : licence FFA (Athlé Compétition, Entreprise, Running) ou Pass J'aime Courir en cours de validité ; à défaut, une attestation PPS de moins d'un an pour les majeurs, ou le questionnaire de santé pour les mineurs. Les coureurs de nationalité étrangère fournissent un certificat médical en français."],
        [['materiel', 'equipement', 'chaussure', 'sifflet', 'couverture', 'veste', 'eau', 'sac'], "Pas de liste obligatoire, mais du matériel conseillé : chaussures de trail cramponnées, réserve d'eau (1 à 1,5 l sur le 29 et le 52 km, 0,5 l sur le 13 km et la marche), vivres de course, couverture de survie, téléphone chargé, sifflet, coupe-vent, gants, bonnet et gobelet personnel."],
        [['quel age', 'age min', 'enfant', 'categorie', 'naissance', 'jeune', 'junior'], "Le 13 km est ouvert à partir des juniors (né(e)s jusqu'en 2009). Le 29 km et le 52 km sont ouverts à partir des espoirs (né(e)s jusqu'en 2007)."],
        [['douche', 'vestiaire', 'consigne', 'massage', 'buvette', 'restauration', 'repas'], "Vestiaires, consigne, douches, massages, buvette et restauration sont au complexe sportif Adrien Zeller, le gymnase en face du stade."],
        [['parking', 'garer', 'stationn', 'voiture'], "L'organisation publie une carte pratique avec les parkings gratuits de Saverne pour les participants, ceux des supporters et les points de ravitaillement. Le lien est sur la page Infos pratiques."],
        [['heberg', 'hotel', 'dormir', 'camping', 'logement'], "Pour l'hébergement, l'organisation renvoie vers l'Office de Tourisme de Saverne : tourisme-saverne.fr."],
        [['secour', 'securite', 'abandon', 'medecin'], "Les secours sont assurés par la Protection Civile, sur les parcours et au poste de secours principal à l'arrivée. En cas d'abandon, rejoignez le ravitaillement le plus proche et remettez votre dossard au chef de poste."],
        [['resultat', 'classement', 'chrono', 'podium', 'recompense', 'lot'], "Le chronométrage est assuré par Sporkrono, avec les classements en direct sur sporkrono.fr. Des lots récompensent les trois premiers au scratch de chaque course et les premiers de chaque catégorie d'âge FFA."],
        [['briefing', 'balis'], "Le briefing a lieu sur la ligne de départ, 10 minutes avant chaque épreuve. Le balisage y est expliqué : plâtre au sol, cônes, panneaux, peinture éphémère biodégradable ou rubalise."],
        [['quand', 'date', '2027', 'quel jour', 'prochaine', 'edition'], "La 8e édition du Trail du Haut-Barr a lieu le dimanche 7 mars 2027 à Saverne. Départs : 52 km à 7 h 00, 29 km à 9 h 00, marche nordique à 9 h 15, 13 km à 10 h 30."],
        [['heure', 'horaire', 'depart', 'programme'], "Dimanche 7 mars 2027 : dossards dès 6 h 00 · 52 km à 7 h 00 · 29 km à 9 h 00 · marche nordique à 9 h 15 · 13 km à 10 h 30 · dernières arrivées à 16 h 00."],
        [['marche', 'nordique'], "La marche nordique est la nouveauté 2027 : environ 7 km et 250 m de dénivelé, départ à 9 h 15, 10 €, 100 places. Elle n'est pas chronométrée et se fait sans ravitaillement. Il reste des places au " + RELEVE + "."],
        [['52', 'long', 'ultra', 'grande'], "Le 52 km : 2 100 m de dénivelé positif, départ à 7 h 00, 42 €. Trois ravitaillements (km 22, 36 et 44), barrières au km 22 à 10 h 30 et au km 44 à 14 h 30. Né(e)s jusqu'en 2007. Il reste des places au " + RELEVE + "."],
        [['29'], "Le 29 km : 1 200 m de dénivelé positif, départ à 9 h 00, 26 €. Deux ravitaillements (km 7 et km 22), barrière au km 22 à 13 h 00. Né(e)s jusqu'en 2007. Complet au " + RELEVE + ", liste d'attente ouverte."],
        [['13', 'sprint', 'petit', 'decouv'], "Le 13 km : 13,5 km et 450 m de dénivelé positif, départ à 10 h 30, 16 €. Un ravitaillement au km 7 (Schaeferplatz). Né(e)s jusqu'en 2009. Bâtons interdits. Complet au " + RELEVE + ", liste d'attente ouverte."],
        [['parcours', 'trace', 'gpx', 'denivele', 'passe', 'chateau', 'brotsch', 'geroldseck', 'ochsenstein', 'greifenstein'], "Les parcours partent du stade du Haut-Barr et montent d'abord à la tour du Brotsch. Tous reviennent par les ruines des Géroldseck, la tour du télégraphe Chappe et le château du Haut-Barr. Le 29 km et le 52 km passent aussi par le Geissfels et le château d'Ochsenstein. Cartes et profils sur la page Les courses."],
        [['course', 'distance', 'format', 'epreuve', 'km', 'trail'], "Trois courses et une marche : 52 km (2 100 m D+), 29 km (1 200 m D+), 13 km (450 m D+) et une marche nordique de 7 km (250 m D+), non chronométrée."],
        [["c'est ou", 'ou est', 'ou se', 'ou a lieu', 'lieu', 'adresse', 'saverne', 'stade', 'venir', 'acces'], "Départ et arrivée à Saverne (67700), au stade du Haut-Barr, rue Jean de Manderscheid."],
        [['club', 'trailers', 'rose', 'adher', 'association', 'benevol', 'organis'], "Le trail est organisé par Les Trailers de la Rose, association de Saverne fondée en 2014 et affiliée à la FFA, avec la Ville de Saverne comme co-organisatrice. L'organisation est 100 % bénévole. Adhésion au club sur HelloAsso."],
        [['contact', 'mail', 'joindre', 'ecrire', 'telephone', 'appeler'], "Vous pouvez écrire à l'organisation : " + MAIL + ". Le trail est aussi sur Facebook et Instagram."],
        [['bonjour', 'salut', 'hello', 'coucou'], "Bonjour ! Posez-moi votre question sur le Trail du Haut-Barr."],
    ]))


# ---------- cartes et profils, dessinés à partir de la trace officielle ----------
def carte(keys, wk=None, cls=''):
    """Carte SVG : une ou plusieurs traces superposées. wk = clé de la course dont on numérote les points de passage."""
    xs = [p[0] for k in keys for p in T[k]['pts']]
    ys = [p[1] for k in keys for p in T[k]['pts']]
    pad = 26
    x0, y0 = min(xs) - pad, min(ys) - pad
    w, h = max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
    o = ['<svg class="carte %s" viewBox="%.0f %.0f %.0f %.0f" role="img" aria-label="Tracé du parcours">' % (cls, x0, y0, w, h)]
    for k in keys:
        o.append('<polyline class="tr t-%s" points="%s"/>' % (k, ' '.join('%g,%g' % (p[0], p[1]) for p in T[k]['pts'])))
    r = max(w, h) / 62
    if wk:
        for v in T[wk]['rav']:
            o.append('<rect class="rv" x="%.1f" y="%.1f" width="%.1f" height="%.1f" transform="rotate(45 %.1f %.1f)"/>' % (v['x'] - r * .62, v['y'] - r * .62, r * 1.24, r * 1.24, v['x'], v['y']))
        vus = []
        for i, p in enumerate(T[wk]['wps'], 1):
            # deux passages au même endroit : on décale le second numéro
            dx = sum(1 for q in vus if abs(q[0] - p['x']) < r * 1.6 and abs(q[1] - p['y']) < r * 1.6) * r * 2.1
            vus.append((p['x'], p['y']))
            o.append('<g class="wp"><circle cx="%.1f" cy="%.1f" r="%.1f"/><text x="%.1f" y="%.1f" font-size="%.1f">%d</text></g>' % (p['x'] + dx, p['y'], r, p['x'] + dx, p['y'] + r * .38, r * 1.12, i))
    sx, sy = T[keys[0]]['start']
    o.append('<g class="sta"><circle cx="%.1f" cy="%.1f" r="%.1f"/><circle cx="%.1f" cy="%.1f" r="%.1f"/></g>' % (sx, sy, r * 1.25, sx, sy, r * .5))
    # échelle : 1 unité = 10 m
    L = 200 if w > 520 else 100
    o.append('<g class="ech"><path d="M%.0f %.0fh%d"/><text x="%.0f" y="%.0f" font-size="%.1f" text-anchor="end">%d km</text></g>' % (x0 + w - 14 - L, y0 + h - 14, L, x0 + w - 14, y0 + h - 22, r * 1.25, L // 100))
    o.append('</svg>')
    return ''.join(o)


def profil(k):
    d = T[k]
    W, H, L, B = 1000, 250, 46, 30
    lo, hi = (d['emin'] // 50) * 50, (d['emax'] // 50 + 1) * 50
    X = lambda km: L + (W - L - 8) * km / d['km']
    Y = lambda e: 34 + (H - B - 34) * (hi - e) / (hi - lo)
    pts = ' '.join('%.1f,%.1f' % (X(a), Y(b)) for a, b in d['prof'])
    o = ['<svg class="profil" viewBox="0 0 %d %d" role="img" aria-label="Profil altimétrique">' % (W, H)]
    for e in range(lo, hi + 1, 100 if hi - lo > 250 else 50):
        o.append('<path class="gr" d="M%d %.1fH%d"/><text class="ax" x="%d" y="%.1f" text-anchor="end">%d m</text>' % (L, Y(e), W - 8, L - 6, Y(e) + 4, e))
    pas = 10 if d['km'] > 30 else 5 if d['km'] > 10 else 1
    for km in range(0, int(d['km']) + 1, pas):
        o.append('<text class="ax" x="%.1f" y="%d" text-anchor="middle">%d km</text>' % (X(km), H - 8, km))
    o.append('<polygon class="aire" points="%.1f,%.1f %s %.1f,%.1f"/>' % (X(0), Y(lo), pts, X(d['km']), Y(lo)))
    o.append('<polyline class="ligne" points="%s"/>' % pts)
    for v in d['rav']:
        o.append('<path class="rvt" d="M%.1f %.1fV%.1f"/><rect class="rv" x="%.1f" y="%.1f" width="9" height="9" transform="rotate(45 %.1f %.1f)"/>' % (X(v['pos']), Y(v['ele']), Y(lo), X(v['pos']) - 4.5, Y(lo) - 4.5, X(v['pos']), Y(lo)))
    prev = -99
    for i, p in enumerate(d['wps'], 1):
        x = X(p['km'])
        y = Y(p['ele']) - 16
        if x - prev < 21:  # numéros trop serrés : on étage
            y -= 20
            prev = -99
        else:
            prev = x
        o.append('<g class="wp"><path d="M%.1f %.1fV%.1f"/><circle cx="%.1f" cy="%.1f" r="9.5"/><text x="%.1f" y="%.1f">%d</text></g>' % (x, y + 9, Y(p['ele']), x, y, x, y + 4, i))
    o.append('</svg>')
    return ''.join(o)


def passages(k):
    return '<ol class="pas">' + ''.join(
        '<li><b>%s</b><span>km %s · %d m</span></li>' % (p['n'], ('%.1f' % p['km']).replace('.', ','), p['ele']) for p in T[k]['wps']) + '</ol>'


CSS = r'''
:root{--papier:#F5F2EC;--blanc:#FFFDF9;--encre:#17171A;--gris:#66635D;--trait:#DCD6CA;--rose:#B4234C;--rose2:#F0A9BB;--f:'Sofia Sans',system-ui,sans-serif;--ft:'Sofia Sans Extra Condensed','Sofia Sans',system-ui,sans-serif}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--papier);color:var(--encre);font:18px/1.6 var(--f)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
p a,li a,dd a{text-decoration-color:var(--rose);text-decoration-thickness:2px;text-underline-offset:3px}
h1,h2,h3{font-family:var(--ft);font-weight:800;text-transform:uppercase;line-height:.95;margin:0;letter-spacing:.005em}
.w{max-width:1200px;margin:0 auto;padding:0 32px}
.maq{background:var(--encre);color:#EDE8DE;font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:var(--rose2)}
/* en-tête */
.top{position:sticky;top:0;z-index:15;background:rgba(255,253,249,.96);backdrop-filter:blur(8px);border-bottom:2px solid var(--encre)}
.top .w{display:flex;align-items:center;gap:26px;min-height:74px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none}
.logo img{width:54px;height:54px;mix-blend-mode:multiply}
.logo b{display:block;font:800 29px/.9 var(--ft);text-transform:uppercase;white-space:nowrap}
.logo small{display:block;font:600 12px/1.3 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris);margin-top:4px;white-space:nowrap}
nav{margin-left:auto}
.nav{list-style:none;margin:0;padding:0;display:flex;gap:2px}
.nav a{display:block;text-decoration:none;font:600 16px/1 var(--f);padding:12px 13px;white-space:nowrap;border-bottom:3px solid transparent}
.nav a:hover{border-color:var(--trait)}
.nav a[aria-current=page]{border-color:var(--rose)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 24px;background:var(--encre);color:var(--blanc);text-decoration:none;font:700 17px/1 var(--f);border:2px solid var(--encre);border-radius:4px;white-space:nowrap;transition:background .15s,color .15s}
.btn:hover{background:var(--rose);border-color:var(--rose)}
.btn.l{background:transparent;color:var(--encre)}
.btn.l:hover{background:var(--encre);color:var(--blanc);border-color:var(--encre)}
.btn.s{min-height:44px;padding:0 18px;font-size:16px}
.on-encre .btn{background:var(--blanc);color:var(--encre);border-color:var(--blanc)}
.on-encre .btn:hover{background:var(--rose2);border-color:var(--rose2)}
.on-encre .btn.l{background:transparent;color:var(--blanc);border-color:rgba(255,253,249,.6)}
.on-encre .btn.l:hover{background:var(--blanc);color:var(--encre)}
/* accueil : héros */
.hero .w{display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);gap:56px;align-items:center;padding-top:60px;padding-bottom:64px}
.kick{font:700 14px/1.3 var(--f);letter-spacing:.16em;text-transform:uppercase;color:var(--rose);margin:0 0 16px}
.hero h1{font-size:clamp(76px,10.6vw,158px);line-height:.84}
.hero .date{font:800 clamp(30px,3.6vw,46px)/1 var(--ft);text-transform:uppercase;margin:22px 0 14px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.hero .date span{font:600 16px/1 var(--f);letter-spacing:.08em;color:var(--gris)}
.hero .lead{font-size:20px;max-width:29em;margin:0 0 28px}
.acts{display:flex;gap:12px;flex-wrap:wrap}
.count{margin-top:34px;display:flex;align-items:center;gap:20px;flex-wrap:wrap;border-top:1px solid var(--trait);padding-top:22px}
.count p{margin:0;font:600 13.5px/1.35 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris);max-width:10em}
.count div{display:flex;gap:22px}
.count span{font:600 12.5px/1.2 var(--f);color:var(--gris);text-transform:uppercase;letter-spacing:.08em}
.count b{display:block;font:800 50px/.9 var(--ft);color:var(--encre);letter-spacing:0}
.hero figure{margin:0;position:relative}
.hero figure img{width:100%;aspect-ratio:5/5.2;object-fit:cover;object-position:74% 50%;border-radius:4px}
.hero figcaption{position:absolute;left:-18px;bottom:26px;background:var(--encre);color:var(--blanc);padding:12px 16px;font:600 14.5px/1.35 var(--f);max-width:15.5em;border-radius:4px}
.hero figcaption b{display:block;font:800 26px/1 var(--ft);text-transform:uppercase;color:var(--rose2);margin-bottom:3px}
/* tableau des départs */
.dep{background:var(--encre);color:var(--blanc)}
.dep .w{padding-top:64px;padding-bottom:70px}
.dep .sh p{color:#BDB8AE}
.tab{border-top:2px solid var(--blanc)}
.lg{display:grid;grid-template-columns:118px minmax(0,1.5fr) minmax(0,1fr) 76px minmax(0,1.25fr) 40px;gap:20px;align-items:center;padding:17px 4px;border-bottom:1px solid rgba(255,253,249,.2);text-decoration:none;transition:background .15s}
.lg:hover{background:rgba(255,253,249,.07)}
.lg .h{font:800 50px/.9 var(--ft)}
.lg .n b{display:block;font:800 31px/1 var(--ft);text-transform:uppercase}
.lg .n small{font:600 13px/1 var(--f);letter-spacing:.12em;text-transform:uppercase;color:var(--rose2)}
.lg .d{font:600 17px/1.3 var(--f)}
.lg .d small{display:block;font-weight:400;font-size:15px;color:#BDB8AE}
.lg .e{font:800 30px/1 var(--ft)}
.lg .fl{font:400 26px/1 var(--f);text-align:right}
.pst{display:inline-flex;align-items:center;gap:8px;font:700 13px/1.2 var(--f);letter-spacing:.07em;text-transform:uppercase}
.pst::before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:#E0526F}
.pst.ok::before{background:#58C886}
.pst small{display:block;font:400 14px/1.3 var(--f);letter-spacing:0;text-transform:none;color:#BDB8AE}
.st{display:flex;flex-direction:column;gap:3px}
.st small{font:400 14.5px/1.3 var(--f);color:#BDB8AE;padding-left:18px}
.tabn{margin:18px 0 0;font-size:15px;color:#BDB8AE}
/* sections */
.sec{padding:88px 0}
.sec.bl{background:var(--blanc)}
.sh{display:flex;justify-content:space-between;align-items:end;gap:18px 40px;flex-wrap:wrap;margin-bottom:38px}
.sh h2{font-size:clamp(46px,5.6vw,80px)}
.sh p{margin:0;max-width:31em;color:var(--gris)}
/* accueil : le terrain */
.ter{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:56px;align-items:center}
.ter .tx p{margin:0 0 1em}
.chf{list-style:none;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0;border-top:2px solid var(--encre)}
.chf li{padding:16px 0 14px;border-bottom:1px solid var(--trait);font-size:15.5px;line-height:1.35;color:var(--gris)}
.chf li:nth-child(odd){padding-right:18px;border-right:1px solid var(--trait)}
.chf li:nth-child(even){padding-left:18px}
.chf b{display:block;font:800 54px/.9 var(--ft);color:var(--encre)}
.mos{display:grid;grid-template-columns:1.35fr 1fr;grid-template-rows:1fr 1fr;gap:12px}
.mos img{width:100%;height:100%;object-fit:cover;border-radius:4px}
.mos img:first-child{grid-row:1/3;aspect-ratio:4/5;object-position:38% 50%}
.mos img:nth-child(2){aspect-ratio:4/3}
.mos img:nth-child(3){aspect-ratio:4/3;object-position:30% 50%}
/* accueil : la carte */
.pc{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:56px;align-items:center}
.cadre{background:var(--blanc);border:2px solid var(--encre);border-radius:4px;padding:16px}
.sec.bl .cadre{background:var(--papier)}
.carte{display:block;width:100%;height:auto;max-height:640px}
.carte .tr{fill:none;stroke:var(--encre);stroke-width:3.4;stroke-linejoin:round;stroke-linecap:round}
.carte.multi .t-52km{stroke:#B9B2A4}
.carte.multi .t-29km{stroke:var(--encre)}
.carte.multi .t-13km{stroke:var(--rose)}
.carte .wp circle{fill:var(--rose);stroke:var(--blanc);stroke-width:1.6}
.carte .wp text{fill:#fff;font-family:var(--f);font-weight:700;text-anchor:middle}
.carte .rv,.profil .rv{fill:var(--blanc);stroke:var(--encre);stroke-width:2.2}
.carte .sta circle:first-child{fill:var(--blanc);stroke:var(--encre);stroke-width:3}
.carte .sta circle:last-child{fill:var(--encre)}
.carte .ech path{stroke:var(--encre);stroke-width:2.4}
.carte .ech text{font-family:var(--f);font-weight:600;fill:var(--encre)}
.leg{list-style:none;margin:14px 0 0;padding:0;display:flex;gap:8px 20px;flex-wrap:wrap;font-size:14.5px;color:var(--gris)}
.leg li{display:flex;align-items:center;gap:8px}
.leg i{flex:none;width:26px;height:4px;border-radius:2px;background:var(--encre)}
.leg i.c52{background:#B9B2A4}.leg i.c13{background:var(--rose)}
.leg i.pt{width:13px;height:13px;border-radius:50%;background:var(--rose)}
.leg i.rav{width:10px;height:10px;border-radius:0;background:var(--blanc);border:2px solid var(--encre);transform:rotate(45deg);margin:0 2px}
.leg i.dp{width:14px;height:14px;border-radius:50%;background:var(--encre);border:3px solid var(--blanc);box-shadow:0 0 0 2px var(--encre);margin:0 2px}
.lieux{list-style:none;margin:26px 0 30px;padding:0;border-top:2px solid var(--encre)}
.lieux li{display:flex;justify-content:space-between;gap:16px;align-items:baseline;padding:11px 0;border-bottom:1px solid var(--trait)}
.lieux b{font:800 27px/1 var(--ft);text-transform:uppercase}
.lieux span{font-size:15px;color:var(--gris);text-align:right}
/* accueil : club + appel */
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
.duo img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:4px}
.duo h2{font-size:clamp(42px,4.8vw,68px);margin-bottom:18px}
.fin{background:var(--rose);color:#fff}
.fin .w{padding-top:60px;padding-bottom:62px;display:flex;justify-content:space-between;align-items:center;gap:26px 40px;flex-wrap:wrap}
.fin h2{font-size:clamp(44px,5.4vw,78px)}
.fin p{margin:10px 0 0;max-width:34em}
.fin .btn{background:#fff;color:var(--encre);border-color:#fff}
.fin .btn:hover{background:var(--encre);color:#fff;border-color:var(--encre)}
/* en-tête des pages intérieures */
.ph{border-bottom:2px solid var(--encre);background:var(--blanc)}
.ph .w{padding-top:54px;padding-bottom:44px}
.ph h1{font-size:clamp(64px,8.4vw,124px);line-height:.86}
.ph p{margin:16px 0 0;max-width:36em;font-size:20px}
.ancres{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.ancres a{display:flex;align-items:baseline;gap:9px;text-decoration:none;border:2px solid var(--encre);border-radius:4px;padding:8px 14px 7px;font:600 15px/1.2 var(--f)}
.ancres a b{font:800 26px/1 var(--ft)}
.ancres a:hover{background:var(--encre);color:var(--blanc)}
/* les courses */
.fiche{padding:76px 0;border-bottom:2px solid var(--encre);scroll-margin-top:76px}
.fiche:nth-of-type(even){background:var(--blanc)}
.fiche:nth-of-type(even) .cadre{background:var(--papier)}
.fh{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:52px;align-items:start}
.fh .code{font:700 14px/1 var(--f);letter-spacing:.16em;text-transform:uppercase;color:var(--rose);margin:0 0 12px}
.fh h2{font-size:clamp(52px,6.4vw,92px)}
.big{display:flex;gap:30px;flex-wrap:wrap;margin:22px 0 20px;padding:18px 0;border-top:2px solid var(--encre);border-bottom:1px solid var(--trait)}
.big div{font:600 13px/1.2 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris)}
.big b{display:block;font:800 60px/.9 var(--ft);color:var(--encre);letter-spacing:0;text-transform:none}
.big b small{font-size:.5em;margin-left:3px}
.dl{margin:22px 0 26px;display:grid;grid-template-columns:150px minmax(0,1fr);gap:0}
.dl dt,.dl dd{margin:0;padding:11px 0;border-bottom:1px solid var(--trait)}
.dl dt{font:700 12.5px/1.5 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris);padding-top:14px}
.etat{display:inline-flex;align-items:center;gap:9px;font:700 14px/1 var(--f);letter-spacing:.06em;text-transform:uppercase;padding:9px 13px;border-radius:4px;background:var(--encre);color:var(--blanc)}
.etat::before{content:"";width:10px;height:10px;border-radius:50%;background:#E0526F}
.etat.ok::before{background:#58C886}
.prf{margin-top:34px}
.prf h3{font-size:30px;margin-bottom:12px}
.profil{display:block;width:100%;height:auto}
.profil .gr{stroke:var(--trait);stroke-width:1}
.profil .ax{font:500 12.5px var(--f);fill:var(--gris)}
.profil .aire{fill:rgba(23,23,26,.09)}
.profil .ligne{fill:none;stroke:var(--encre);stroke-width:2.4;stroke-linejoin:round}
.profil .rvt{stroke:var(--encre);stroke-width:1.2;stroke-dasharray:3 4}
.profil .wp path{stroke:var(--rose);stroke-width:1.3}
.profil .wp circle{fill:var(--rose)}
.profil .wp text{fill:#fff;font:700 11.5px var(--f);text-anchor:middle}
.pscroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.pas{list-style:none;counter-reset:p;margin:22px 0 0;padding:0;columns:3;column-gap:34px}
.pas li{counter-increment:p;break-inside:avoid;display:grid;grid-template-columns:30px minmax(0,1fr);column-gap:10px;padding:9px 0;border-bottom:1px solid var(--trait)}
.pas li::before{content:counter(p);grid-row:1/3;width:27px;height:27px;border-radius:50%;background:var(--rose);color:#fff;font:700 13.5px/27px var(--f);text-align:center;margin-top:2px}
.pas b{font:800 23px/1.05 var(--ft);text-transform:uppercase}
.pas span{font-size:14.5px;color:var(--gris)}
.src{margin:20px 0 0;font-size:14.5px;color:var(--gris);max-width:62em}
/* infos pratiques */
.cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:start}
.cols h2,.un h2{font-size:clamp(42px,4.8vw,66px);margin-bottom:20px}
.jr{list-style:none;margin:0;padding:0;border-top:2px solid var(--encre)}
.jr li{display:grid;grid-template-columns:112px minmax(0,1fr);gap:18px;padding:14px 0;border-bottom:1px solid var(--trait);align-items:baseline}
.jr b{font:800 40px/.9 var(--ft)}
.jr span small{display:block;color:var(--gris);font-size:15.5px}
.tb{width:100%;border-collapse:collapse;border-top:2px solid var(--encre)}
.tb th{text-align:left;font:700 12.5px/1.2 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris);padding:12px 12px 12px 0;border-bottom:1px solid var(--trait)}
.tb td{padding:13px 12px 13px 0;border-bottom:1px solid var(--trait);vertical-align:top}
.tb td b{font:800 26px/1 var(--ft);text-transform:uppercase}
.tb .pst small{color:var(--gris)}
.box{background:var(--blanc);border:2px solid var(--encre);border-radius:4px;padding:26px 26px 22px}
.sec.bl .box{background:var(--papier)}
.box h3{font-size:32px;margin-bottom:12px}
.box p{margin:0 0 .8em}.box p:last-child{margin:0}
.tri{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.ck{list-style:none;margin:0;padding:0}
.ck li{position:relative;padding:8px 0 8px 28px;border-bottom:1px solid var(--trait)}
.ck li::before{content:"";position:absolute;left:2px;top:17px;width:12px;height:6px;border-left:3px solid var(--rose);border-bottom:3px solid var(--rose);transform:rotate(-45deg)}
.note{border-left:4px solid var(--rose);padding:4px 0 4px 18px;margin:24px 0 0}
.note b{font:800 26px/1 var(--ft);text-transform:uppercase;display:block;margin-bottom:4px}
.ban{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0;background:var(--encre);color:var(--blanc);border-radius:4px;overflow:hidden}
.ban img{width:100%;height:100%;min-height:300px;object-fit:cover}
.ban div{padding:40px 40px 36px}
.ban h2{font-size:clamp(40px,4.6vw,62px);margin-bottom:16px}
.ban p{margin:0 0 1em;color:#E4DFD5}
/* le club */
.clb{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:56px;align-items:center}
.clb img.g{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:4px}
.clb .lgo{display:flex;align-items:center;justify-content:center;background:#fff;border:2px solid var(--encre);border-radius:4px;padding:30px}
.clb .lgo img{width:min(100%,330px)}
.clb h2{font-size:clamp(42px,4.8vw,68px);margin-bottom:18px}
.vals{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:2px solid var(--encre);border-bottom:2px solid var(--encre)}
.vals li{padding:26px 20px 24px 0;font:800 clamp(30px,3.2vw,44px)/1 var(--ft);text-transform:uppercase}
.vals li+li{padding-left:22px;border-left:1px solid var(--trait)}
/* contact */
.ct{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:56px;align-items:start}
.ct h2{font-size:clamp(42px,4.8vw,66px);margin-bottom:18px}
.mel{display:inline-block;font:800 clamp(30px,4.2vw,58px)/1 var(--ft);text-decoration:none;border-bottom:4px solid var(--rose);padding-bottom:4px;margin:6px 0 26px;word-break:break-word}
.mel:hover{color:var(--rose)}
.rs{list-style:none;margin:0;padding:0;border-top:2px solid var(--encre)}
.rs a{display:flex;justify-content:space-between;gap:16px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--trait);text-decoration:none}
.rs b{font:800 27px/1 var(--ft);text-transform:uppercase}
.rs span{font-size:15.5px;color:var(--gris);text-align:right}
.rs a:hover b{color:var(--rose)}
.faq{display:grid;gap:10px}
.faq a{display:block;text-decoration:none;background:var(--blanc);border:2px solid var(--encre);border-radius:4px;padding:15px 18px 13px}
.faq a:hover{background:var(--encre);color:var(--blanc)}
.faq b{display:block;font:800 25px/1.05 var(--ft);text-transform:uppercase}
.faq span{font-size:15.5px;opacity:.75}
/* pied de page */
footer{background:var(--encre);color:#E4DFD5;font-size:15.5px}
footer .w{padding-top:56px;padding-bottom:30px}
.fg{display:grid;grid-template-columns:1.1fr .8fr 1.3fr;gap:44px}
footer img{width:170px;margin-bottom:16px}
footer h3{font-size:24px;color:var(--blanc);margin-bottom:12px}
footer ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}
footer a{color:var(--blanc);text-decoration-color:rgba(255,253,249,.35);text-underline-offset:3px}
footer p{margin:0 0 .8em}
.small{font-size:13.5px;color:#A9A49A}
.bas{margin-top:38px;padding-top:18px;border-top:1px solid rgba(255,253,249,.18);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
@media(max-width:1060px){
 .top .w{flex-wrap:wrap;gap:0 16px;min-height:0;padding-top:9px}
 .logo{margin-right:auto}
 nav{order:3;width:100%;overflow-x:auto;scrollbar-width:none;margin:6px -32px 0;padding:0 32px;width:calc(100% + 64px)}
 nav::-webkit-scrollbar{display:none}
 .nav{margin:0;width:max-content}
 .nav a{padding:10px 12px}
 .fiche{scroll-margin-top:120px}
}
@media(max-width:900px){
 .hero .w,.ter,.pc,.duo,.fh,.cols,.clb,.ct,.ban{grid-template-columns:minmax(0,1fr);gap:34px}

 .hero figure img{aspect-ratio:16/10;object-position:70% 40%}
 .hero figcaption{left:12px;bottom:12px}
 .hero .w{padding-top:26px;padding-bottom:48px}
 .lg{grid-template-columns:84px minmax(0,1fr) auto;gap:6px 16px;padding:18px 0}
 .lg .h{font-size:42px;grid-row:1/3;align-self:start}
 .lg .d{grid-column:2/4}
 .lg .e{grid-row:1;grid-column:3}
 .lg .st{grid-column:2/4}
 .lg .fl{display:none}
 .tri{grid-template-columns:minmax(0,1fr)}
 .pas{columns:2}
 .vals{grid-template-columns:repeat(2,minmax(0,1fr))}
 .vals li:nth-child(3){padding-left:0;border-left:0}
 .vals li:nth-child(n+3){border-top:1px solid var(--trait)}
 .fg{grid-template-columns:minmax(0,1fr);gap:30px}
 .sec{padding:64px 0}
 .fiche{padding:56px 0}
 .ban img{min-height:220px;max-height:300px}
 .pc .cadre{order:2}
}
@media(max-width:600px){
 body{font-size:17px}
 .w{padding:0 20px}
 nav{margin:6px -20px 0;padding:0 20px;width:calc(100% + 40px)}
 .logo img{width:44px;height:44px}
 .logo b{font-size:25px}
 .logo small{font-size:11px;letter-spacing:.06em}
 .btn.s{padding:0 14px;font-size:15px;min-height:42px}
 .hero h1{font-size:23.5vw}
 .hero .lead{font-size:18px}
 .count{gap:14px}
 .count div{gap:18px}
 .count b{font-size:44px}
 .acts .btn{flex:1 1 100%}
 .pas{columns:1}
 .dl{grid-template-columns:minmax(0,1fr)}
 .dl dt{border:0;padding:12px 0 0}
 .dl dd{padding-top:2px}
 .big{gap:22px}
 .big b{font-size:52px}
 .profil{min-width:640px}
 .jr li{grid-template-columns:84px minmax(0,1fr);gap:12px}
 .jr b{font-size:34px}
 .tb th:nth-child(3),.tb td:nth-child(3){display:none}
 .box{padding:22px 20px 18px}
 .ban div{padding:28px 22px 24px}
 .fin .btn{width:100%}
 .lieux span{font-size:14px}
 .maq{font-size:12px}
}
'''

NAV = [('index.html', 'Accueil'), ('courses.html', 'Les courses'), ('infos.html', 'Infos pratiques'), ('club.html', 'Le club'), ('contact.html', 'Contact')]

COUNT_JS = '''<script>
{
 const t=new Date('2027-03-07T07:00:00+01:00').getTime(),z=n=>String(n).padStart(2,'0');
 const tick=()=>{let s=Math.max(0,Math.floor((t-Date.now())/1000));
  document.getElementById('cj').textContent=Math.floor(s/86400);
  document.getElementById('ch').textContent=z(Math.floor(s%86400/3600));
  document.getElementById('cm').textContent=z(Math.floor(s%3600/60))};
 tick();setInterval(tick,30000);
}
</script>'''


def etat(f, cls='pst'):
    if f['ok']:
        return '<span class="%s ok">Places disponibles</span>' % cls
    return '<span class="%s">Complet</span>' % cls


def insec(html):
    """Espaces insécables dans le texte (jamais dans les balises) : 6 h 00, 52 km, 2 100 m, 42 €, 90 %."""
    import re
    def t(m):
        x = m.group(1)
        x = re.sub(r'(\d) (h) (\d\d)', '\\1\u00a0\\2\u00a0\\3', x)
        x = re.sub(r'(\d) (\d{3})(?!\d)', '\\1\u00a0\\2', x)
        x = re.sub(r'(\d) (km|m|€|%|litre|places)(?![a-zà-ü])', '\\1\u00a0\\2', x)
        x = re.sub(r'\bkm (\d)', 'km\u00a0\\1', x)
        return '>' + x.replace(' :', '\u00a0:').replace(' ?', '\u00a0?').replace('« ', '«\u00a0').replace(' »', '\u00a0»') + '<'
    return re.sub(r'>([^<]+)<', t, html)


def page(fichier, titre, corps, extra_js=''):
    nav = ''.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == fichier else '', t) for h, t in NAV)
    return '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>''' + titre + ''' · Trail du Haut-Barr 2027 : maquette de site par EventLyx</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sofia+Sans:wght@400;500;600;700&family=Sofia+Sans+Extra+Condensed:wght@700;800&display=swap">
<style>''' + CSS + chat_css + '''</style>
</head>
<body>
<div class="maq"><span>Maquette de refonte réalisée par EventLyx pour le Trail du Haut-Barr. Ce n'est pas le site officiel.</span><a href="''' + SITE + '''">Site actuel du trail</a></div>
<header class="top"><div class="w">
 <a class="logo" href="index.html"><img src="logo-tdlr.jpg" alt="Logo des Trailers de la Rose" width="54" height="54"><span><b>Trail du Haut-Barr</b><small>Saverne · 7 mars 2027</small></span></a>
 <nav aria-label="Navigation principale"><ul class="nav">''' + nav + '''</ul></nav>
 <a class="btn s" href="''' + SIGN + '''">S'inscrire</a>
</div></header>
<main>''' + insec(corps) + '''</main>
<footer><div class="w">
 <div class="fg">
  <div><img src="logo-thb.png" alt="Trail du Haut-Barr" width="170" height="105"><p>8e édition, dimanche 7 mars 2027.<br>Stade du Haut-Barr, rue Jean de Manderscheid, 67700 Saverne.</p><p>Organisé par Les Trailers de la Rose, avec la Ville de Saverne.</p></div>
  <div><h3>Le trail</h3><ul><li><a href="courses.html">Les courses et les parcours</a></li><li><a href="infos.html">Infos pratiques</a></li><li><a href="''' + REGL + '''">Règlement 2027 (PDF)</a></li><li><a href="''' + SIGN + '''">Inscriptions sur Sporkrono</a></li><li><a href="''' + SPORK + '''">Résultats des éditions passées</a></li><li><a href="mailto:''' + MAIL + '''">''' + MAIL + '''</a></li></ul></div>
  <div><h3>À propos de cette page</h3><p class="small">Maquette proposée par EventLyx. Informations relevées le ''' + RELEVE + ''' sur le site et le règlement 2027 du trail, la page d'inscription Sporkrono et les pages des Trailers de la Rose. Les lieux traversés sont lus sur la trace officielle.</p>
  <p class="small">Photos : Trail du Haut-Barr et Les Trailers de la Rose. Château du Haut-Barr : Adrian Farwell, CC BY 3.0, via Wikimedia Commons. Noms de lieux : © contributeurs OpenStreetMap.</p></div>
 </div>
 <div class="bas small"><span>Trail du Haut-Barr · Les Trailers de la Rose, Saverne</span><span>Maquette EventLyx, non officielle</span></div>
</div></footer>
''' + chat_html + extra_js + chat_js + '''
</body>
</html>
'''


def ligne(f):
    sous = '' if f['ok'] else "<small>Liste d'attente ouverte</small>"
    return ('<a class="lg" href="courses.html#%s"><span class="h">%s</span><span class="n"><small>%s</small><b>%s</b></span>'
            '<span class="d">%s km<small>%s m de dénivelé positif</small></span><span class="e">%s</span>'
            '<span class="st">%s%s</span><span class="fl" aria-hidden="true">→</span></a>') % (
        f['id'], f['h'], f['code'], f['nm'], f['km'], f['dp'], f['eur'], etat(f), sous)


ACCUEIL = '''
<section class="hero"><div class="w">
 <div>
  <p class="kick">8e édition · Saverne, Alsace</p>
  <h1>Trail du Haut-Barr</h1>
  <p class="date">Dimanche 7 mars 2027 <span>52 · 29 · 13 km · marche nordique</span></p>
  <p class="lead">Trois courses et une marche nordique sur les sentiers de Saverne : la forêt, des singles à profusion, des montées bien casse-pattes et des ruines de châteaux au bord du chemin.</p>
  <div class="acts"><a class="btn" href="''' + SIGN + '''">S'inscrire sur Sporkrono</a><a class="btn l" href="courses.html">Voir les parcours</a></div>
  <div class="count"><p>Départ du 52 km dans</p><div><span><b id="cj">0</b>jours</span><span><b id="ch">00</b>heures</span><span><b id="cm">00</b>minutes</span></div></div>
 </div>
 <figure><img src="hero.jpg" alt="Des coureurs du Trail du Haut-Barr passent au pied d'une tour en ruine, en grès rose" width="1000" height="666"><figcaption><b>29 et 13 km complets</b>Il reste des places sur le 52 km et la marche nordique.</figcaption></figure>
</div></section>

<section class="dep on-encre"><div class="w">
 <div class="sh"><h2>Les départs du dimanche</h2><p>Stade du Haut-Barr, rue Jean de Manderscheid. Dossards à partir de 6 h 00, jusqu'à 30 minutes avant votre départ.</p></div>
 <div class="tab">''' + ''.join(ligne(f) for f in F) + '''</div>
 <p class="tabn">État des places relevé sur Sporkrono le ''' + RELEVE + '''. Inscriptions en ligne jusqu'au mercredi 3 mars 2027 à 23 h 59, pas d'inscription sur place.</p>
</div></section>

<section class="sec"><div class="w ter">
 <div class="tx">
  <p class="kick">Le terrain</p>
  <h2 style="font-size:clamp(46px,5.6vw,80px);margin-bottom:22px">90 % de singles, entre forêt, rochers et ruines</h2>
  <p>De vrais parcours de trail, balisés, en pleine nature et en semi-autonomie : des sentiers étroits, des rochers remarquables et des ruines médiévales, avec de beaux points de vue sur les environs de Saverne.</p>
  <p>Les trois courses sont des compétitions avec barrières horaires, pensées pour des coureurs entraînés. La marche nordique, nouveauté 2027, se fait sans chrono.</p>
  <ul class="chf"><li><b>3 + 1</b>courses, et une marche nordique</li><li><b>2 100 m</b>de dénivelé positif sur le 52 km</li><li><b>500</b>places par course, 100 pour la marche</li><li><b>100 %</b>bénévole, depuis 2019</li></ul>
 </div>
 <div class="mos"><img src="vallee.jpg" alt="Un coureur dans les fougères, au-dessus d'un village de la vallée" width="1000" height="666"><img src="rochers.jpg" alt="Un coureur descend un sentier entre des rochers de grès couverts de mousse" width="1000" height="666"><img src="ruisseau.jpg" alt="Une coureuse longe un ruisseau en sous-bois" width="1000" height="666"></div>
</div></section>

<section class="sec bl"><div class="w pc">
 <div class="cadre">''' + carte(['52km', '29km', '13km'], cls='multi') + '''<ul class="leg"><li><i class="c52"></i>52 km</li><li><i></i>29 km</li><li><i class="c13"></i>13 km</li><li><i class="dp"></i>Stade du Haut-Barr</li></ul></div>
 <div>
  <p class="kick">Les parcours</p>
  <h2 style="font-size:clamp(46px,5.6vw,80px)">Du Brotsch au Haut-Barr</h2>
  <ul class="lieux"><li><b>Tour du Brotsch</b><span>première montée, pour tous les trails</span></li><li><b>Geissfels</b><span>point haut, vers 605 m · 29 et 52 km</span></li><li><b>Château d'Ochsenstein</b><span>29 et 52 km</span></li><li><b>Château de Greifenstein</b><span>52 km</span></li><li><b>Les deux Géroldseck</b><span>au retour, sur tous les formats</span></li><li><b>Château du Haut-Barr</b><span>dernière ruine avant l'arrivée</span></li></ul>
  <a class="btn" href="courses.html">Cartes, profils et points de passage</a>
 </div>
</div></section>

<section class="sec"><div class="w duo">
 <img src="depart.jpg" alt="Le peloton au départ d'une édition du Trail du Haut-Barr" width="1000" height="666">
 <div>
  <p class="kick">L'organisation</p>
  <h2>Un trail de club, tenu par ses bénévoles</h2>
  <p>Le Trail du Haut-Barr est organisé par Les Trailers de la Rose, association de Saverne affiliée à la Fédération Française d'Athlétisme. L'organisation est 100 % bénévole, et la Ville de Saverne, co-organisatrice, apporte son soutien logistique.</p>
  <p>Sur chaque inscription, 1 € est reversé au projet « En selle pour elles », porté par l'association Raid2Vous.</p>
  <div class="acts" style="margin-top:22px"><a class="btn l" href="club.html">Découvrir le club</a><a class="btn l" href="infos.html">Préparer sa journée</a></div>
 </div>
</div></section>

<section class="fin"><div class="w">
 <div><h2>Il reste des dossards</h2><p>Sur le 52 km et la marche nordique. Le 29 km et le 13 km sont complets, avec une liste d'attente sur Sporkrono.</p></div>
 <a class="btn" href="''' + SIGN + '''">S'inscrire sur Sporkrono →</a>
</div></section>
'''


def fiche(f):
    d = T[f['k']]
    liens = '<a href="%sdocuments/traces/%s">Trace GPX officielle</a>' % (SITE, f['gpx'])
    if f['orun']:
        liens += ' · <a href="%s">Voir sur OpenRunner</a>' % f['orun']
    att = '' if f['ok'] else " · liste d'attente ouverte sur Sporkrono"
    leg = '<li><i class="dp"></i>Départ et arrivée</li><li><i class="pt"></i>Points de passage</li>' + ('<li><i class="rav"></i>Ravitaillements</li>' if d['rav'] else '')
    return '''
<section class="fiche" id="''' + f['id'] + '''"><div class="w">
 <div class="fh">
  <div>
   <p class="code">''' + f['code'] + ''' · départ à ''' + f['h'] + '''</p>
   <h2>''' + f['nm'] + '''</h2>
   <div class="big"><div><b>''' + f['km'] + '''<small>km</small></b>distance</div><div><b>''' + f['dp'] + '''<small>m</small></b>dénivelé positif</div><div><b>''' + f['eur'].replace(' €', '<small>€</small>') + '''</b>inscription</div></div>
   <p>''' + f['txt'] + '''</p>
   <dl class="dl">
    <dt>Ravitaillements</dt><dd>''' + f['rav'] + '''</dd>
    <dt>''' + ('Barrières' if f['k'] != 'marche' else 'Chrono') + '''</dt><dd>''' + f['bh'] + '''</dd>
    <dt>Âge</dt><dd>''' + f['age'] + '''</dd>
    <dt>Bâtons</dt><dd>''' + f['baton'] + '''</dd>
    <dt>Eau conseillée</dt><dd>''' + f['eau'] + '''</dd>
    <dt>Places</dt><dd>''' + etat(f, 'etat') + att + '''</dd>
   </dl>
   <div class="acts"><a class="btn" href="''' + SIGN + '''">''' + ("S'inscrire" if f['ok'] else "Rejoindre la liste d'attente") + '''</a></div>
  </div>
  <div><div class="cadre">''' + carte([f['k']], wk=f['k']) + '''<ul class="leg">''' + leg + '''</ul></div></div>
 </div>
 <div class="prf">
  <h3>Profil et points de passage</h3>
  <div class="pscroll">''' + profil(f['k']) + '''</div>
  ''' + passages(f['k']) + '''
  <p class="src">Kilométrages et altitudes approximatifs, lus sur la trace officielle. ''' + liens + '''.</p>
 </div>
</div></section>'''


COURSES = '''
<section class="ph"><div class="w">
 <p class="kick">Dimanche 7 mars 2027</p>
 <h1>Les courses</h1>
 <p>Trois trails et une marche nordique, tous au départ du stade du Haut-Barr. Chaque format a sa carte, son profil et ses points de passage.</p>
 <div class="ancres">''' + ''.join('<a href="#%s"><b>%s</b>%s · %s km</a>' % (f['id'], f['h'], f['nm'], f['km']) for f in F) + '''</div>
</div></section>
''' + ''.join(fiche(f) for f in F) + '''
<section class="sec"><div class="w">
 <div class="note"><b>Des tracés qui peuvent bouger</b>Le kilométrage et le dénivelé sont donnés à titre indicatif. L'organisation se réserve le droit de modifier les tracés selon la météo ou les autorisations officielles. Les bâtons sont interdits sur le 13 km, autorisés sur les autres formats.</div>
</div></section>
'''

INFOS = '''
<section class="ph"><div class="w">
 <p class="kick">Préparer sa journée</p>
 <h1>Infos pratiques</h1>
 <p>Inscriptions, dossards, barrières horaires, matériel, services sur place : l'essentiel du règlement 2027, sans le lire en entier.</p>
</div></section>

<section class="sec" id="inscriptions"><div class="w cols">
 <div>
  <h2>Inscriptions</h2>
  <table class="tb"><thead><tr><th>Format</th><th>Tarif</th><th>Jauge</th><th>Places</th></tr></thead><tbody>''' + ''.join(
    '<tr><td><b>%s km</b></td><td>%s</td><td>%s places</td><td>%s%s</td></tr>' % (
        f['km'], f['eur'], '100' if f['k'] == 'marche' else '500', etat(f), '' if f['ok'] else "<br><small style=\"color:var(--gris)\">liste d'attente</small>") for f in F) + '''</tbody></table>
  <p class="src">État des places relevé sur Sporkrono le ''' + RELEVE + '''.</p>
  <div class="acts" style="margin-top:22px"><a class="btn" href="''' + SIGN + '''">S'inscrire sur Sporkrono</a></div>
 </div>
 <div>
  <h2>À savoir</h2>
  <ul class="ck">
   <li>Inscription en ligne uniquement, jusqu'au <strong>mercredi 3 mars 2027 à 23 h 59</strong>.</li>
   <li>Pas d'inscription sur place, sauf annonce contraire sur les réseaux sociaux la semaine précédente.</li>
   <li>Le tarif comprend les frais d'inscription en ligne et 1 € solidaire reversé au projet « En selle pour elles » de l'association Raid2Vous.</li>
   <li>Annulation ou transfert de dossard possibles jusqu'au dimanche précédant la course, depuis votre dossier Sporkrono, sans justificatif.</li>
   <li>Si l'organisation doit annuler l'épreuve, vous choisissez entre le report et le remboursement intégral.</li>
  </ul>
 </div>
</div></section>

<section class="sec bl" id="documents"><div class="w">
 <div class="sh"><h2>Le bon justificatif</h2><p>Pour les trois courses, l'inscription n'est validée qu'avec l'une de ces pièces, à déposer lors de l'inscription en ligne.</p></div>
 <div class="tri">
  <div class="box"><h3>Licencié FFA</h3><p>Licence Athlé Compétition, Athlé Entreprise, Athlé Running ou Pass « J'aime Courir », en cours de validité le jour de la course.</p></div>
  <div class="box"><h3>Majeur non licencié</h3><p>Une attestation du Parcours de Prévention Santé (PPS), réalisée au maximum un an avant la course.</p><p><a href="''' + PPS + '''">Faire son PPS en ligne →</a></p></div>
  <div class="box"><h3>Mineur</h3><p>Le questionnaire de santé spécifique, rempli avec les personnes exerçant l'autorité parentale. Il est disponible sur la plateforme d'inscription.</p></div>
 </div>
 <p class="src">Coureurs de nationalité étrangère : un certificat médical de non contre-indication à la course à pied en compétition, rédigé en français ou accompagné d'une traduction certifiée. Âges : 13 km à partir des juniors (né(e)s jusqu'en 2009), 29 et 52 km à partir des espoirs (né(e)s jusqu'en 2007).</p>
</div></section>

<section class="sec" id="jour-j"><div class="w cols">
 <div>
  <h2>Le dimanche, heure par heure</h2>
  <ol class="jr">
   <li><b>6 h 00</b><span>Ouverture du retrait des dossards<small>Au stade du Haut-Barr, en personne, jusqu'à 30 minutes avant votre départ.</small></span></li>
   <li><b>7 h 00</b><span>Départ du 52 km<small>Briefing sur la ligne, 10 minutes avant chaque départ.</small></span></li>
   <li><b>9 h 00</b><span>Départ du 29 km</span></li>
   <li><b>9 h 15</b><span>Départ de la marche nordique</span></li>
   <li><b>10 h 30</b><span>Départ du 13 km<small>Barrière du 52 km au km 22.</small></span></li>
   <li><b>13 h 00</b><span>Barrière du 29 km au km 22</span></li>
   <li><b>14 h 30</b><span>Barrière du 52 km au km 44</span></li>
   <li><b>16 h 00</b><span>Dernières arrivées<small>Passé ce délai, les coureurs sont classés DNF.</small></span></li>
  </ol>
 </div>
 <div>
  <h2>Sur place</h2>
  <div class="box"><h3>Stade du Haut-Barr</h3><p>Départ, arrivée et retrait des dossards.<br>Rue Jean de Manderscheid, 67700 Saverne.</p><p><a href="https://www.google.com/maps/search/?api=1&amp;query=Stade+du+Haut-Barr+Saverne">Ouvrir dans Google Maps →</a></p></div>
  <div class="box" style="margin-top:20px"><h3>Complexe sportif Adrien Zeller</h3><p>Le gymnase en face du stade : vestiaires, consigne, douches, massages, buvette et restauration.</p></div>
  <div class="box" style="margin-top:20px"><h3>Se garer</h3><p>L'organisation publie une carte avec les parkings gratuits pour les participants, ceux des supporters, les points de ravitaillement et le parcours de l'échauffement groupé.</p><p><a href="''' + CARTE + '''">Ouvrir la carte pratique →</a></p></div>
 </div>
</div></section>

<section class="sec bl" id="materiel"><div class="w cols">
 <div>
  <h2>Matériel conseillé</h2>
  <p>Il n'y a pas de liste obligatoire : chacun choisit sa tenue selon la météo de la veille. L'organisation peut toutefois refuser le départ à un participant dont l'équipement n'est pas adapté aux conditions du jour.</p>
  <ul class="ck">
   <li>Chaussures de trail cramponnées, en bon état</li>
   <li>Réserve d'eau : 1 à 1,5 litre sur le 29 et le 52 km, 0,5 litre sur le 13 km et la marche</li>
   <li>Vivres de course</li>
   <li>Couverture de survie, sifflet, téléphone chargé avec le numéro des secours</li>
   <li>Coupe-vent, gants, bonnet ou bandeau, tour de cou</li>
   <li>Petite pharmacie personnelle</li>
  </ul>
  <p class="src">Par temps froid ou humide : collant long, sous-couche en mérinos, veste thermique et veste imperméable respirante.</p>
 </div>
 <div>
  <div class="note" style="margin-top:0"><b>Pensez à votre gobelet</b>Depuis sa création en 2019, le trail suit une charte de réduction des déchets : aucun gobelet n'est fourni, ni sur les ravitaillements, ni à l'arrivée.</div>
  <div class="note"><b>Bâtons</b>Autorisés sur le 29 km, le 52 km et la marche nordique. Interdits sur le 13 km.</div>
  <div class="note"><b>Secours et abandon</b>La Protection Civile est présente sur les parcours et au poste de secours de l'arrivée. En cas d'abandon, rejoignez le ravitaillement le plus proche et remettez votre dossard au chef de poste : l'organisation vous ramène.</div>
  <div class="note"><b>Résultats</b>Chronométrage par puce assuré par Sporkrono, classements en direct sur <a href="''' + SPORK + '''">sporkrono.fr</a>. Lots pour les trois premiers au scratch de chaque course et les premiers de chaque catégorie d'âge FFA.</div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="ban"><img src="brume.jpg" alt="Les collines boisées de Saverne dans la brume, une tour au sommet" width="1080" height="608">
  <div><h2>Venir de loin ?</h2><p>Hôtels, chambres d'hôtes, camping : pour l'hébergement, l'organisation renvoie vers l'Office de Tourisme de Saverne.</p><p>Le règlement complet de l'édition 2027 est disponible en PDF.</p>
  <div class="acts on-encre" style="margin-top:22px"><a class="btn" href="''' + REGL + '''">Lire le règlement</a><a class="btn l" href="''' + OT + '''">Office de Tourisme</a></div></div>
 </div>
</div></section>
'''

CLUB = '''
<section class="ph"><div class="w">
 <p class="kick">L'organisateur</p>
 <h1>Les Trailers de la Rose</h1>
 <p>Une association de Saverne, fondée en 2014, consacrée à la galopade en forêt et en montagne. Une centaine de passionné(e)s, du coureur loisir à l'ultra-traileur.</p>
</div></section>

<section class="sec"><div class="w clb">
 <div>
  <p class="kick">Depuis 2014</p>
  <h2>Courir ensemble, à tous les niveaux</h2>
  <p>Créée par un groupe d'amis passionnés de course à pied, l'association rassemble des coureurs et des coureuses de tous niveaux et de toutes distances, autour de Saverne et de ses environs.</p>
  <p>Affilié à la Fédération Française d'Athlétisme depuis 2019, le club propose des licences sportives et des entraînements conviviaux chaque semaine, en nature ou sur piste : pour s'initier, se perfectionner, ou simplement pour le plaisir de courir entre amis.</p>
  <p>Une section marche nordique a ouvert au sein du club : c'est elle qui a donné naissance à la marche du Trail du Haut-Barr 2027.</p>
 </div>
 <div class="lgo"><img src="logo-tdlr.jpg" alt="Logo des Trailers de la Rose : une rose au-dessus de sommets, et les lettres TDLR" width="517" height="517"></div>
</div></section>

<section class="sec bl"><div class="w">
 <div class="sh"><h2>Les maîtres-mots du club</h2><p>Que chacun puisse s'épanouir dans le respect de ses envies.</p></div>
 <ul class="vals"><li>Lien social</li><li>Convivialité</li><li>Santé par le sport</li><li>Performance heureuse</li></ul>
</div></section>

<section class="sec"><div class="w clb">
 <img class="g" src="club.jpg" alt="Des membres des Trailers de la Rose, en tenue de course, posent ensemble" width="911" height="528">
 <div>
  <p class="kick">Saison 2026 / 2027</p>
  <h2>Rejoindre le club</h2>
  <p>L'adhésion se fait en ligne sur HelloAsso, avec ou sans licence FFA. Les actualités du club, ses sorties et ses événements sont sur sa page Facebook.</p>
  <div class="acts" style="margin-top:22px"><a class="btn" href="''' + HELLO + '''">Adhérer sur HelloAsso</a><a class="btn l" href="''' + FB + '''">Le club sur Facebook</a></div>
 </div>
</div></section>

<section class="fin"><div class="w">
 <div><h2>Et chaque année, un trail</h2><p>Le Trail du Haut-Barr est organisé par les bénévoles du club, avec le soutien logistique de la Ville de Saverne. 8e édition le dimanche 7 mars 2027.</p></div>
 <a class="btn" href="courses.html">Voir les courses →</a>
</div></section>
'''

CONTACT = '''
<section class="ph"><div class="w">
 <p class="kick">Une question ?</p>
 <h1>Contact</h1>
 <p>L'organisation est bénévole : le plus simple est d'écrire au club. L'assistant, en bas à droite, répond tout de suite aux questions courantes.</p>
</div></section>

<section class="sec"><div class="w ct">
 <div>
  <h2>Écrire à l'organisation</h2>
  <a class="mel" href="mailto:''' + MAIL + '''?subject=Trail%20du%20Haut-Barr%202027">''' + MAIL + '''</a>
  <ul class="rs">
   <li><a href="''' + FBT + '''"><b>Facebook</b><span>la page du Trail du Haut-Barr</span></a></li>
   <li><a href="''' + INSTA + '''"><b>Instagram</b><span>@TrailDuHautBarr</span></a></li>
   <li><a href="''' + FB + '''"><b>Le club</b><span>Les Trailers de la Rose sur Facebook</span></a></li>
   <li><a href="''' + SIGN + '''"><b>Inscriptions</b><span>votre dossier sur Sporkrono</span></a></li>
  </ul>
  <p class="src">Départ et arrivée : stade du Haut-Barr, rue Jean de Manderscheid, 67700 Saverne.</p>
 </div>
 <div>
  <h2>Avant d'écrire</h2>
  <div class="faq">
   <a href="infos.html#inscriptions"><b>Reste-t-il des places ?</b><span>L'état des inscriptions, format par format.</span></a>
   <a href="infos.html#documents"><b>Licence, PPS : que fournir ?</b><span>Le bon justificatif selon votre situation.</span></a>
   <a href="infos.html#jour-j"><b>À quelle heure, et où ?</b><span>Dossards, départs et barrières horaires.</span></a>
   <a href="courses.html"><b>Quel format choisir ?</b><span>Cartes, profils et points de passage.</span></a>
   <a href="infos.html#materiel"><b>Que mettre dans le sac ?</b><span>Le matériel conseillé, et le gobelet.</span></a>
  </div>
 </div>
</div></section>

<section class="sec bl"><div class="w clb">
 <img class="g" src="chateau.jpg" alt="Le château du Haut-Barr, perché sur ses rochers de grès au-dessus de la plaine d'Alsace" width="1200" height="1600" style="aspect-ratio:16/11;object-position:50% 46%">
 <div>
  <p class="kick">Saverne, Bas-Rhin</p>
  <h2>Au pied du Haut-Barr</h2>
  <p>Le trail porte le nom du château qui domine Saverne. Tous les parcours, marche comprise, y passent juste avant de redescendre vers l'arrivée.</p>
  <div class="acts" style="margin-top:22px"><a class="btn l" href="infos.html#jour-j">Venir le jour de la course</a></div>
 </div>
</div></section>
'''

PAGES = [('index.html', 'Accueil', ACCUEIL, COUNT_JS), ('courses.html', 'Les courses', COURSES, ''),
         ('infos.html', 'Infos pratiques', INFOS, ''), ('club.html', 'Le club', CLUB, ''), ('contact.html', 'Contact', CONTACT, '')]

if __name__ == '__main__':
    os.makedirs(DIR, exist_ok=True)
    for fichier, titre, corps, js in PAGES:
        with open(os.path.join(DIR, fichier), 'w', encoding='utf-8') as fh:
            fh.write(page(fichier, titre, corps, js))
        print('écrit', fichier)
