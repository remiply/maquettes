# Corps des six pages de la maquette Running Cousolre. Exécuté par running_cousolre.py (qui fournit J, N, departs, barres, liens…).

# ---------- accueil ----------
ACCUEIL = '''
<section class="hero">
 <div class="tx">
  <p class="kick">Club de course à pied · Cousolre, Nord</p>
  <h1>Deux trails dans la <em>vallée de la Thure</em></h1>
  <p class="lead">Running Cousolre organise chaque année deux rendez-vous sur les sentiers de l'Avesnois : un trail de printemps, de 12,5 à 42 km, et une course de nuit à la frontale en novembre.</p>
  <div class="acts"><a class="btn c" href="trail-de-la-thure.html">Le trail du 11 avril 2027</a><a class="btn l" href="thure-by-night.html">La Thure by Night</a></div>
  <div class="count" aria-label="Temps restant avant le premier départ du 11 avril 2027">
   <p>Premier départ du Trail de la Vallée de la Thure</p>
   <div><span><b id="cj">–</b>jours</span><span><b id="ch">–</b>heures</span><span><b id="cm">–</b>min</span></div>
  </div>
 </div>
 <div class="ph" style="background-image:url(hero.jpg)" role="img" aria-label="Un coureur monte un chemin creux bordé d'arbres aux jeunes feuilles vertes"><span>Sur le Trail de la Vallée de la Thure</span></div>
</section>

<section class="sec"><div class="w">
 <div class="sh"><p class="kick">Nos deux rendez-vous</p><h2>Un au printemps, de jour. Un à l'automne, de nuit.</h2></div>
 <div class="rdv">
  <a class="rv" href="trail-de-la-thure.html">
   <img src="duo.jpg" alt="Deux coureurs sur un sentier forestier, sous les arbres au printemps" width="843" height="1265" style="object-position:center 30%">
   <div class="b"><span class="sa">Printemps · de jour</span><h3>Trail de la Vallée de la Thure</h3><p class="dt">Dimanche 11 avril 2027</p>
   <p>Quatre distances sur un terrain vallonné et accidenté, une randonnée et deux courses enfants. Inscriptions ouvertes.</p>
   <ul class="km"><li>12,5 km</li><li>16 km</li><li>30 km</li><li>42 km</li></ul><span class="go">Distances, horaires, inscriptions →</span></div>
  </a>
  <a class="rv n" href="thure-by-night.html">
   <img src="arche.jpg" alt="Les coureurs, frontale allumée, sous l'arche lumineuse By Night, la ligne de départ bordée de flambeaux" width="1046" height="939" style="object-position:center top">
   <div class="b"><span class="sa">Automne · de nuit</span><h3>Thure by Night</h3><p class="dt">Début novembre · date bientôt annoncée</p>
   <p>Montées raides, descentes techniques, forêt et anciennes carrières de Cousolre, le tout à la frontale. Soupe maison à l'arrivée.</p>
   <ul class="km"><li>12,5 km</li><li>16 km</li><li>Rando 8 ou 12 km</li></ul><span class="go">Découvrir la course de nuit →</span></div>
  </a>
 </div>
</div></section>

<section class="sec vt"><div class="w">
 <div class="sh"><p class="kick">En chiffres</p><h2>Un trail qui a changé d'échelle</h2><p>En 2026, le Trail de la Vallée de la Thure a presque triplé son nombre d'arrivants.</p></div>
 <div class="nums">
  <div><b>640</b><span>arrivants au Trail de la Vallée de la Thure en 2026</span></div>
  <div><b>278</b><span>arrivants à la Thure by Night le 7 novembre 2026</span></div>
  <div><b>4</b><span>distances au printemps, de 12,5 à 42 km</span></div>
  <div><b>2</b><span>courses enfants gratuites, 350 m et 800 m</span></div>
 </div>
</div></section>

<section class="sec cr"><div class="w">
 <div class="duo">
  <figure><img src="husky.jpg" alt="Une coureuse souriante et son husky sur un sentier, au printemps" width="921" height="1400"><figcaption>Sur les sentiers du Trail de la Vallée de la Thure.</figcaption></figure>
  <div>
   <p class="kick">Le club</p>
   <h2>Running Cousolre, des coureurs qui organisent pour les coureurs</h2>
   <p>Le club trace, balise et accueille : un terrain qui ne fait pas de cadeaux, une organisation carrée, et une arrivée où l'on prend le temps de se retrouver.</p>
   <ul class="tick"><li>Un balisage clair et durable, pensé pour limiter l'impact sur l'environnement.</li><li>Pas de gobelets jetables : chacun vient avec son éco-cup.</li><li>Un chronométrage assuré par Chronolap.</li></ul>
   <div class="acts"><a class="btn" href="club.html">Découvrir le club</a><a class="btn l" href="contact.html">Nous contacter</a></div>
  </div>
 </div>
</div></section>
'''

# ---------- Trail de la Vallée de la Thure ----------
TRAIL = '''
<section class="hero">
 <div class="tx">
  <p class="kick">Dimanche 11 avril 2027 · Cousolre</p>
  <h1>Trail de la <em>Vallée de la Thure</em></h1>
  <p class="lead">Quatre formats, de 12,5 km au marathon trail, sur un terrain vallonné, parfois cassant, jamais monotone. Départs et arrivées au complexe sportif de Cousolre.</p>
  <div class="acts"><a class="btn c" href="''' + JOUR + '''">S'inscrire en ligne</a><a class="btn l" href="infos.html">Infos pratiques</a></div>
 </div>
 <div class="ph" style="background-image:url(duo.jpg);background-position:center 28%" role="img" aria-label="Deux coureurs sur un sentier forestier au printemps"><span>640 arrivants en 2026</span></div>
</section>

<section class="sec"><div class="w">
 <div class="sh"><p class="kick">Le programme du dimanche</p><h2>Sept départs, de 8 h 30 à midi</h2><p>Les longues distances partent ensemble, puis le 16 km, le 12,5 km et la randonnée. Les enfants ferment la matinée.</p></div>
 ''' + departs(J, 42) + '''
 <p class="note">Tarifs et dénivelés relevés le ''' + RELEVE + ''' sur la page d'inscription. Inscriptions en ligne jusqu'au dimanche 11 avril 2027 à 8 h 00.</p>
</div></section>

<section class="sec cr"><div class="w">
 <div class="duo r">
  <div>
   <p class="kick">Le parcours</p>
   <h2>Ici, les kilomètres se méritent</h2>
   <p>La vallée de la Thure est vallonnée et accidentée. Sur le 30 et le 42 km, tout se joue dans la gestion : relances, appuis, rythme. Sur les formats courts, c'est l'intensité qui fait la différence.</p>
   <p>Les chemins sont balisés pour éviter toute hésitation. Le profil, lui, demande de rester lucide jusqu'au bout.</p>
   <ul class="tick"><li>851 m de dénivelé positif sur le 42 km, 551 m sur le 30 km.</li><li>396 m sur le 16 km, 326 m sur le 12,5 km.</li><li>Aucun matériel obligatoire : pensez seulement à votre éco-cup.</li></ul>
  </div>
  <figure><img src="sentier.jpg" alt="Des coureurs en file sur un sentier étroit, au milieu des sous-bois" width="933" height="1400"><figcaption>Un sentier du parcours, au printemps.</figcaption></figure>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><p class="kick">Ravitaillements</p><h2>Là quand il faut, sans superflu</h2></div>
 <div class="g2">
  <div class="box"><table class="rav">
   <tr><th>Distance</th><th>Sur le parcours</th><th>À l'arrivée</th></tr>
   <tr><td>42 km</td><td>2</td><td>1</td></tr><tr><td>30 km</td><td>1</td><td>1</td></tr><tr><td>16 km</td><td>–</td><td>1</td></tr><tr><td>12,5 km</td><td>–</td><td>1</td></tr>
  </table></div>
  <div class="box"><h3>Pour tous les coureurs</h3><p>Un dossard, un lot participant et une médaille à l'arrivée.</p><p>Sur place : parking réservé, vestiaires, douches, consignes et toilettes.</p><p><a href="infos.html">Toutes les infos pratiques →</a></p></div>
 </div>
 <div class="bandeau" style="margin-top:28px"><div><h3>Les inscriptions sont ouvertes</h3><p>En ligne sur Miles Republic, jusqu'au dimanche 11 avril 2027 à 8 h 00.</p></div><a class="btn c" href="''' + JOUR + '''">S'inscrire</a></div>
</div></section>
'''

# ---------- Thure by Night ----------
BYNIGHT = '''
<section class="hero n">
 <div class="tx">
  <p class="kick">Début novembre · Cousolre</p>
  <h1>Thure <em>by Night</em></h1>
  <p class="lead">12,5 ou 16 km en pleine nuit, à la frontale : montées raides, descentes techniques, forêt et anciennes carrières de Cousolre. Et une soupe maison à l'arrivée.</p>
  <div class="acts"><a class="btn f" href="#formats">Voir les formats</a><a class="btn l" href="contact.html">Poser une question</a></div>
 </div>
 <div class="ph" style="background-image:url(arche.jpg);background-position:center 40%" role="img" aria-label="Les coureurs sous l'arche lumineuse By Night, la ligne de départ bordée de flambeaux"><span>Le départ, sous l'arche</span></div>
</section>

<section class="sec nt" style="padding-bottom:0"><div class="w">
 <div class="bandeau n"><div><h3>Édition 2027 : date bientôt annoncée</h3><p>La course a lieu début novembre. La dernière édition s'est courue le 7 novembre 2026.</p></div><a class="btn f" href="''' + FB + '''">Suivre l'annonce sur Facebook</a></div>
</div></section>

<section class="sec nt" id="formats"><div class="w">
 <div class="sh"><p class="kick">Les formats</p><h2>Deux trails et une rando, à la nuit tombée</h2><p>Les formats et les horaires ci-dessous sont ceux de la fiche de la course. Ils seront confirmés avec la date 2027.</p></div>
 ''' + departs(N, 16) + '''
</div></section>

<section class="sec nt" style="padding-top:0"><div class="w">
 <div class="duo">
  <figure><img src="feuilles.jpg" alt="Un coureur, frontale allumée, monte un chemin couvert de feuilles d'automne" width="1000" height="667" style="aspect-ratio:4/3"><figcaption>Dans les bois de Cousolre, de nuit.</figcaption></figure>
  <div>
   <p class="kick">Sur place</p>
   <h2>Du costaud, puis du réconfort</h2>
   <ul class="tick"><li>Un parcours technique : des montées qui brûlent les cuisses, des descentes qui testent l'équilibre.</li><li>Des passages en forêt et aux abords des anciennes carrières de Cousolre.</li><li>Une soupe maison et des ravitaillements sucrés et salés à l'arrivée.</li><li>Pas de gobelets jetables : apportez votre éco-cup et votre lampe frontale.</li></ul>
  </div>
 </div>
</div></section>

<section class="sec cr"><div class="w">
 <div class="gr">
  <div class="hist n"><h3>Arrivants de la Thure by Night</h3><p>De 116 arrivants en 2022 à 278 le 7 novembre 2026.</p>''' + barres(ARR_N) + '''</div>
  <div class="box"><h3>Et au printemps ?</h3><p>La version de jour, c'est le Trail de la Vallée de la Thure : quatre distances, de 12,5 à 42 km, le dimanche 11 avril 2027.</p><p><a class="btn" href="trail-de-la-thure.html" style="margin-top:8px">Voir le trail du 11 avril</a></p></div>
 </div>
</div></section>
'''

# ---------- infos pratiques ----------
INFOS = '''
<section class="pg"><div class="w">
 <p class="kick">Trail de la Vallée de la Thure · dimanche 11 avril 2027</p>
 <h1>Infos pratiques</h1>
 <p>Où retirer son dossard, où se garer, ce qu'il faut emporter : l'essentiel pour arriver l'esprit libre.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="g3">
  <div class="box"><p class="gd">7 h 00</p><h3>Retrait des dossards</h3><p>Le dimanche 11 avril, à partir de 7&nbsp;h&nbsp;00 et jusqu'à 15 minutes avant chaque départ, au complexe sportif de Cousolre.</p></div>
  <div class="box"><p class="gd">Pièce d'identité</p><h3>Obligatoire</h3><p>Pour retirer votre dossard, ou celui d'un proche. Les épingles à nourrice ne sont pas fournies : pensez aux vôtres.</p></div>
  <div class="box"><p class="gd">Éco-cup</p><h3>À glisser dans le sac</h3><p>Aucun matériel n'est obligatoire, mais il n'y a pas de gobelets jetables aux ravitaillements.</p></div>
 </div>
</div></section>

<section class="sec cr"><div class="w">
 <div class="sh"><p class="kick">Sur place</p><h2>Tout part du complexe sportif de Cousolre</h2><p>Départs, arrivées et retrait des dossards au même endroit.</p></div>
 <ul class="sv"><li>Parking réservé aux participants</li><li>Vestiaires</li><li>Douches</li><li>Consignes</li><li>Toilettes</li><li>Ravitaillements</li><li>Dossard</li><li>Lot participant</li><li>Médaille à l'arrivée</li></ul>
</div></section>

<section class="sec"><div class="w">
 <div class="g2">
  <div class="box"><h3>Inscriptions</h3><p>En ligne sur Miles Republic. Ouvertes depuis le 1er décembre 2026, elles ferment le dimanche 11 avril 2027 à 8 h 00.</p><p><a class="btn" href="''' + JOUR + '''" style="margin-top:8px">S'inscrire au trail</a></p></div>
  <div class="box"><h3>Âges minimums</h3><p>42 km et 30 km : à partir de 20 ans.<br>16 km : à partir de 18 ans.<br>12,5 km : à partir de 16 ans.</p><p>Courses enfants gratuites : 350 m (nés de 2018 à 2022) et 800 m (nés de 2015 à 2017).</p></div>
  <div class="box"><h3>Chronométrage et résultats</h3><p>Le chronométrage est assuré par Chronolap. Les résultats des éditions passées sont consultables sur la fiche Miles Republic de la course.</p></div>
  <div class="box"><h3>Thure by Night</h3><p>La course de nuit a lieu début novembre. La date 2027 sera bientôt annoncée ; les infos pratiques suivront.</p><p><a href="thure-by-night.html">Voir la Thure by Night →</a></p></div>
 </div>
</div></section>
'''

# ---------- le club ----------
CLUB = '''
<section class="pg"><div class="w">
 <p class="kick">Cousolre · Nord · Avesnois</p>
 <h1>Le club</h1>
 <p>Running Cousolre organise deux courses par an dans la vallée de la Thure : un trail de printemps et une course de nuit en novembre.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="trio">
  <img src="husky.jpg" alt="Une coureuse et son husky sur un sentier" width="921" height="1400">
  <img src="duo.jpg" alt="Deux coureurs sur un sentier forestier" width="843" height="1265" style="object-position:center 25%">
  <img src="sentier.jpg" alt="Des coureurs en file sur un sentier étroit" width="933" height="1400">
 </div>
</div></section>

<section class="sec cr"><div class="w">
 <div class="sh"><p class="kick">Notre façon d'organiser</p><h2>Un terrain exigeant, un accueil simple</h2></div>
 <div class="g3">
  <div class="box"><h3>Des parcours sans artifice</h3><p>Du vallonné, du cassant, des relances : des tracés qui mettent en valeur la préparation de chacun, du 12,5 km au marathon trail.</p></div>
  <div class="box"><h3>Le respect des sentiers</h3><p>Un balisage clair et durable, pensé pour limiter l'impact sur l'environnement, et pas de gobelets jetables aux ravitaillements.</p></div>
  <div class="box"><h3>De la place pour tous</h3><p>Une randonnée de 8 ou 12 km et deux courses enfants gratuites accompagnent les trails.</p></div>
 </div>
</div></section>

<section class="sec"><div class="w">
 <div class="sh"><p class="kick">D'année en année</p><h2>Les arrivants de nos deux courses</h2></div>
 <div class="gr">
  <div class="hist"><h3>Trail de la Vallée de la Thure</h3><p>640 arrivants en 2026, contre 230 un an plus tôt.</p>''' + barres(ARR_J) + '''</div>
  <div class="hist n"><h3>Thure by Night</h3><p>278 arrivants le 7 novembre 2026.</p>''' + barres(ARR_N) + '''</div>
 </div>
 <p class="note">Nombres d'arrivants publiés sur les fiches des deux courses. Chronométrage : Chronolap.</p>
</div></section>
'''

# ---------- contact ----------
CONTACT = '''
<section class="pg"><div class="w">
 <p class="kick">Running Cousolre</p>
 <h1>Contact</h1>
 <p>Une question sur une inscription, un dossard ou un parcours ? Le club répond sur sa page Facebook.</p>
</div></section>

<section class="sec"><div class="w">
 <div class="ct">
  <div class="carte">
   <p class="kick">Écrire au club</p>
   <h2>Sur la page Facebook du trail</h2>
   <p>C'est là que Running Cousolre publie ses annonces, dont la date de la prochaine Thure by Night, et répond aux messages.</p>
   <a class="btn c" href="''' + FB + '''">Ouvrir la page Facebook</a>
  </div>
  <div>
   <p class="kick">La réponse est peut-être déjà là</p>
   <div class="qr">
    <a href="trail-de-la-thure.html"><b>Quelle distance choisir ?</b><span>Les sept départs du 11 avril, avec horaires et tarifs.</span></a>
    <a href="infos.html"><b>Où et quand retirer mon dossard ?</b><span>Le dimanche dès 7 h 00, au complexe sportif.</span></a>
    <a href="thure-by-night.html"><b>C'est quand, la course de nuit ?</b><span>Début novembre, date bientôt annoncée.</span></a>
    <a href="''' + JOUR + '''"><b>Comment s'inscrire ?</b><span>En ligne, sur la page Miles Republic du trail.</span></a>
   </div>
  </div>
 </div>
</div></section>
'''

PAGES = [('index.html', 'Accueil', ACCUEIL, COUNT_JS), ('trail-de-la-thure.html', 'Trail de la Vallée de la Thure', TRAIL, ''),
         ('thure-by-night.html', 'Thure by Night', BYNIGHT, ''), ('infos.html', 'Infos pratiques', INFOS, ''),
         ('club.html', 'Le club', CLUB, ''), ('contact.html', 'Contact', CONTACT, '')]
