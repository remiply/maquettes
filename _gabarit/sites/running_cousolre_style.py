"""Feuille de style de la maquette Running Cousolre (voir running_cousolre.py)."""
CSS = r'''
:root{--foret:#1D3A2B;--bocage:#2E5E44;--pre:#86A871;--creme:#F4F0E4;--papier:#FBF9F3;--encre:#1A241E;--gris:#5C6A60;--jac:#5458A6;--flamme:#F0892B;--nuit:#0D1411;--nuit2:#16201B;--trait:rgba(26,36,30,.14);--f:'Work Sans',system-ui,sans-serif;--ft:'Fraunces',Georgia,serif}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--papier);color:var(--encre);font:17.5px/1.6 var(--f)}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--ft);font-weight:600;line-height:1.05;letter-spacing:-.01em;margin:0}
.w{max-width:1160px;margin:0 auto;padding:0 32px}
.maq{background:var(--encre);color:var(--creme);font-size:13px;padding:7px 16px;display:flex;gap:14px;justify-content:space-between;flex-wrap:wrap}
.maq a{color:#C9DDB9}
/* en-tête */
.top{position:sticky;top:0;z-index:15;background:rgba(251,249,243,.95);backdrop-filter:blur(8px);border-bottom:1px solid var(--trait)}
.top .w{display:flex;align-items:center;gap:24px;min-height:72px}
.logo{text-decoration:none;display:flex;align-items:center;gap:11px;line-height:1}
.logo svg{width:38px;height:38px;flex:none}
.logo b{display:block;font:600 22px/1 var(--ft);color:var(--foret)}
.logo small{display:block;font:500 11.5px/1 var(--f);color:var(--gris);letter-spacing:.09em;text-transform:uppercase;margin-top:5px}
.nav{list-style:none;margin:0 0 0 auto;padding:0;display:flex;gap:2px}
.nav a{display:block;text-decoration:none;font:500 15.5px/1 var(--f);padding:11px 13px;border-radius:8px;white-space:nowrap}
.nav a:hover{background:var(--creme)}
.nav a[aria-current=page]{background:var(--foret);color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 24px;border-radius:8px;background:var(--foret);color:#fff;text-decoration:none;font:600 16.5px/1 var(--f);border:0;transition:background .15s}
.btn:hover{background:var(--bocage)}
.btn.c{background:var(--creme);color:var(--foret)}
.btn.c:hover{background:#fff}
.btn.l{background:transparent;color:inherit;box-shadow:inset 0 0 0 1.5px currentColor}
.btn.l:hover{background:rgba(127,127,127,.14)}
.btn.f{background:var(--flamme);color:var(--nuit)}
.btn.f:hover{background:#FFA245}
.kick{font:600 13.5px/1.3 var(--f);letter-spacing:.14em;text-transform:uppercase;margin:0 0 16px;color:var(--bocage)}
.acts{display:flex;gap:12px;flex-wrap:wrap}
/* héros en deux volets : texte sur vert, photo à droite */
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:var(--foret);color:var(--creme)}
.hero .tx{padding:76px 56px 68px max(32px,calc((100vw - 1160px)/2 + 32px));display:flex;flex-direction:column;justify-content:center}
.hero .kick{color:#B9D3A6}
.hero h1{font-size:clamp(46px,5.6vw,84px)}
.hero h1 em{font-style:italic;font-weight:500;color:#C9DDB9}
.hero .lead{font-size:19.5px;max-width:29em;margin:22px 0 28px;color:#E3E8DA}
.hero .ph{position:relative;min-height:560px;background:#16261D center/cover no-repeat}
.hero .ph span{position:absolute;left:16px;bottom:14px;font-size:13px;background:rgba(13,20,17,.72);color:#fff;padding:5px 10px;border-radius:6px}
.hero.n{background:var(--nuit);color:#F1EDE2}
.hero.n .kick{color:var(--flamme)}
.hero.n h1 em{color:var(--flamme)}
.count{margin-top:34px;padding-top:24px;border-top:1px solid rgba(244,240,228,.22);display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.count p{margin:0;font:500 14px/1.4 var(--f);color:#C9DDB9;max-width:12em}
.count div{display:flex;gap:22px}
.count span{font:500 12.5px/1.2 var(--f);letter-spacing:.08em;text-transform:uppercase;color:#C9DDB9}
.count b{display:block;font:600 44px/1 var(--ft);color:#fff;letter-spacing:0}
/* sections */
.sec{padding:88px 0}
.sec.cr{background:var(--creme)}
.sec.vt{background:var(--foret);color:var(--creme)}
.sec.nt{background:var(--nuit);color:#F1EDE2}
.sh{max-width:44em;margin-bottom:40px}
.sh h2{font-size:clamp(34px,4.2vw,54px)}
.sh p{margin:14px 0 0;color:var(--gris);font-size:18.5px}
.vt .sh p,.nt .sh p{color:#C7D2C4}
.vt .kick{color:#B9D3A6}.nt .kick{color:var(--flamme)}
/* accueil : les deux rendez-vous */
.rdv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.rv{display:flex;flex-direction:column;border-radius:14px;overflow:hidden;text-decoration:none;background:#fff;box-shadow:0 0 0 1px var(--trait);transition:transform .15s,box-shadow .15s}
.rv:hover{transform:translateY(-3px);box-shadow:0 0 0 1px var(--trait),0 14px 30px rgba(26,36,30,.12)}
.rv img{width:100%;aspect-ratio:16/10;object-fit:cover}
.rv .b{padding:26px 28px 28px;display:flex;flex-direction:column;flex:1}
.rv .sa{font:600 13px/1 var(--f);letter-spacing:.13em;text-transform:uppercase;color:var(--bocage)}
.rv h3{font-size:34px;margin:12px 0 6px}
.rv .dt{font:600 19px/1.3 var(--f);margin:0 0 12px}
.rv p{margin:0 0 18px;color:var(--gris)}
.rv .km{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 22px;padding:0;list-style:none}
.rv .km li{font:600 15px/1 var(--f);padding:8px 11px;border-radius:6px;background:var(--creme)}
.rv .go{margin-top:auto;font-weight:600;color:var(--bocage)}
.rv.n{background:var(--nuit);color:#F1EDE2;box-shadow:none}
.rv.n .sa,.rv.n .go{color:var(--flamme)}
.rv.n p{color:#B9C4B8}
.rv.n .km li{background:var(--nuit2)}
/* chiffres */
.nums{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:rgba(244,240,228,.2);border-radius:12px;overflow:hidden}
.nums div{background:var(--foret);padding:26px 24px}
.nums b{display:block;font:600 54px/1 var(--ft);color:#fff}
.nums span{display:block;margin-top:8px;color:#C7D2C4;font-size:16px;line-height:1.4}
/* histogramme des arrivants */
.gr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.hist{background:#fff;border-radius:14px;padding:28px 28px 22px;box-shadow:0 0 0 1px var(--trait)}
.hist h3{font-size:25px}
.hist>p{margin:6px 0 0;color:var(--gris);font-size:15.5px}
.bars{display:flex;align-items:flex-end;gap:14px;height:210px;margin-top:22px;padding:0;list-style:none}
.bars li{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%;font:500 14px/1 var(--f);color:var(--gris)}
.bars i{display:block;width:100%;border-radius:6px 6px 0 0;background:var(--pre);margin:7px 0 9px}
.bars li:last-child i{background:var(--bocage)}
.bars b{font:600 19px/1 var(--f);color:var(--encre)}
.hist.n .bars i{background:#C9A27A}.hist.n .bars li:last-child i{background:var(--flamme)}
/* bloc image + texte */
.duo{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:56px;align-items:center}
.duo.r{grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr)}
.duo figure{margin:0}
.duo figure img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:14px}
.duo figcaption{font-size:14px;color:var(--gris);margin-top:9px}
.nt .duo figcaption{color:#9FAA9F}
.duo h2{font-size:clamp(32px,3.9vw,50px);margin-bottom:16px}
.duo p{margin:0 0 14px}
.tick{list-style:none;margin:18px 0 24px;padding:0;display:grid;gap:11px}
.tick li{padding-left:28px;position:relative}
.tick li::before{content:"";position:absolute;left:2px;top:.52em;width:13px;height:7px;border-left:2.5px solid var(--bocage);border-bottom:2.5px solid var(--bocage);transform:rotate(-45deg)}
.nt .tick li::before{border-color:var(--flamme)}
/* en-tête de page intérieure */
.pg{background:var(--creme);border-bottom:1px solid var(--trait)}
.pg .w{padding-top:64px;padding-bottom:54px}
.pg h1{font-size:clamp(42px,5.6vw,74px)}
.pg p{margin:16px 0 0;max-width:36em;font-size:19.5px;color:var(--gris)}
/* courses : lignes de départ */
.dep{list-style:none;margin:0;padding:0;border-top:2px solid var(--encre)}
.dep li{display:grid;grid-template-columns:104px minmax(0,1.5fr) minmax(0,1.2fr) 96px;gap:8px 24px;align-items:center;padding:22px 0;border-bottom:1px solid var(--trait)}
.dep .h{font:600 30px/1 var(--ft);white-space:nowrap}
.dep .n b{display:block;font:600 24px/1.15 var(--ft)}
.dep .n span{color:var(--gris);font-size:15.5px}
.dep .k{display:flex;align-items:center;gap:12px}
.dep .k em{font:600 17px/1 var(--f);font-style:normal;white-space:nowrap;min-width:6.6em}
.dep .k i{display:block;height:10px;border-radius:5px;background:var(--pre);min-width:8px}
.dep .p{font:600 19px/1 var(--f);text-align:right;white-space:nowrap}
.nt .dep{border-top-color:#F1EDE2}
.nt .dep li{border-bottom-color:rgba(241,237,226,.16)}
.nt .dep .n span{color:#B9C4B8}
.nt .dep .k i{background:var(--flamme)}
.note{font-size:15px;color:var(--gris);margin:18px 0 0}
.nt .note,.vt .note{color:#B9C4B8}
/* cartes */
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.box{background:#fff;border-radius:14px;padding:26px 26px 24px;box-shadow:0 0 0 1px var(--trait)}
.box h3{font-size:25px;margin-bottom:10px}
.box p{margin:0 0 10px}
.box p:last-child{margin-bottom:0}
.box .gd{font:600 38px/1 var(--ft);color:var(--bocage);margin:0 0 10px}
.vt .box{background:rgba(244,240,228,.08);box-shadow:none}
.nt .box{background:var(--nuit2);box-shadow:none}
.nt .box .gd{color:var(--flamme)}
.sv{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--trait);border-radius:12px;overflow:hidden;box-shadow:0 0 0 1px var(--trait)}
.sv li{background:#fff;padding:16px 18px;font-weight:500}
.rav{width:100%;border-collapse:collapse}
.rav th,.rav td{text-align:left;padding:13px 0;border-bottom:1px solid var(--trait)}
.rav th{font:600 13px/1.2 var(--f);letter-spacing:.1em;text-transform:uppercase;color:var(--gris)}
.rav td:first-child{font:600 20px/1.2 var(--ft)}
.bandeau{border-radius:14px;padding:30px 32px;display:flex;align-items:center;gap:18px 32px;flex-wrap:wrap;background:var(--foret);color:var(--creme)}
.bandeau div{flex:1;min-width:260px}
.bandeau h3{font-size:28px;margin-bottom:6px}
.bandeau p{margin:0;color:#C7D2C4}
.bandeau.n{background:var(--nuit2);color:#F1EDE2;box-shadow:inset 0 0 0 1px rgba(240,137,43,.5)}
.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.pair img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:14px}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.trio img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:14px}
/* contact */
.ct{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:48px;align-items:start}
.carte{background:var(--foret);color:var(--creme);border-radius:16px;padding:36px 34px}
.carte .kick{color:#B9D3A6}
.carte h2{font-size:clamp(30px,3.6vw,44px)}
.carte p{margin:14px 0 0;color:#DCE3D5}
.carte .btn{margin-top:24px}
.qr{display:grid;gap:12px}
.qr a{display:block;text-decoration:none;background:#fff;border-radius:12px;padding:18px 20px;box-shadow:0 0 0 1px var(--trait);transition:background .15s}
.qr a:hover{background:var(--creme)}
.qr b{display:block;font:600 18px/1.3 var(--f)}
.qr span{color:var(--gris);font-size:15.5px}
/* pied */
footer{background:var(--encre);color:#D9DED4;padding:60px 0 110px;font-size:15.5px}
footer .w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}
footer h3{font:600 13px/1 var(--f);letter-spacing:.13em;text-transform:uppercase;color:#B9D3A6;margin:0 0 14px}
footer p{margin:0 0 8px}
footer .small{font-size:13.5px;color:#A9B3A8;line-height:1.55}
@media(max-width:1020px){
 .hero{grid-template-columns:minmax(0,1fr)}
 .hero .tx{padding:56px 32px 52px}
 .hero .ph{min-height:0;aspect-ratio:16/10;order:-1}
 .hero.n .ph{aspect-ratio:1046/880;background-position:center top!important}
 .nums{grid-template-columns:repeat(2,minmax(0,1fr))}
 .duo,.duo.r,.ct{grid-template-columns:minmax(0,1fr);gap:32px}
 .duo figure{max-width:560px}
 .g3{grid-template-columns:minmax(0,1fr)}
 .nav a{padding:10px 9px;font-size:15px}
}
@media(max-width:860px){
 .top .w{flex-wrap:wrap;gap:8px 16px;min-height:0;padding-top:12px;padding-bottom:10px}
 .nav{margin:0 -18px;padding:0 18px;width:calc(100% + 36px);overflow-x:auto;scrollbar-width:none;gap:4px}
 .nav::-webkit-scrollbar{display:none}
}
@media(max-width:760px){
 body{font-size:17px}
 .w{padding:0 18px}
 .hero .tx{padding:40px 18px 44px}
 .hero .lead{font-size:18px}
 .acts .btn{flex:1;min-width:190px}
 .count b{font-size:36px}
 .sec{padding:58px 0}
 .sh{margin-bottom:28px}
 .rdv,.gr,.g2,.pair{grid-template-columns:minmax(0,1fr)}
 .rv h3{font-size:29px}
 .rv .b{padding:22px 20px 24px}
 .nums b{font-size:42px}
 .nums div{padding:20px 16px}
 .bars{gap:8px;height:180px}
 .hist{padding:22px 18px 18px}
 .pg .w{padding-top:44px;padding-bottom:38px}
 .pg p{font-size:18px}
 .dep li{grid-template-columns:84px minmax(0,1fr) auto;gap:6px 14px;padding:18px 0}
 .dep .h{font-size:21px}
 .dep .k em{min-width:0}
 .rav th,.rav td{padding-right:12px}
 .dep .n b{font-size:21px}
 .dep .k{grid-column:2/4;grid-row:2}
 .dep .p{grid-column:3;grid-row:1}
 .sv{grid-template-columns:repeat(2,minmax(0,1fr))}
 .trio{grid-template-columns:repeat(2,minmax(0,1fr))}
 .trio img:last-child{display:none}
 .bandeau{padding:24px 20px}
 .carte{padding:28px 22px}
 footer .w{grid-template-columns:minmax(0,1fr);gap:28px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''
