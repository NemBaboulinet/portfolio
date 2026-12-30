css='''*{box-sizing:border-box;margin:0;padding:0}
body{background:linear-gradient(to top right,#000 55%,#223306) fixed #000;color:#fff;font:17px/1.55 system-ui,sans-serif}
.w{max-width:1060px;margin:auto;padding:0 32px}
nav{display:flex;gap:28px;align-items:center;padding-top:22px;padding-bottom:22px;font-size:14px;color:#ffffff99}
nav b{margin-right:auto;font:700 16px monospace;color:#9be800;letter-spacing:.1em}
h1{font-size:54px;line-height:1.08;letter-spacing:-.02em}h2{font-size:30px;margin-bottom:22px}h3{font-size:19px;margin-bottom:6px}
p{color:#ffffffa6}.g{color:#9be800}
.btn{display:inline-block;background:#9be800;color:#000;font-weight:700;border-radius:8px;padding:13px 22px;margin-top:26px}
section{padding-top:56px;padding-bottom:56px}
.cols{display:grid;gap:28px}.c2{grid-template-columns:1fr 1fr;align-items:center}.c3{grid-template-columns:repeat(3,1fr)}.c4{grid-template-columns:repeat(4,1fr)}
.win{background:#0a0c07;border:1px solid #9be80033;border-radius:12px;overflow:hidden;box-shadow:0 20px 40px #0008}
.bar{height:36px;background:#12140d;display:flex;align-items:center;gap:8px;padding:0 14px;font:12px monospace;color:#ffffff66}
.bar i{width:10px;height:10px;border-radius:50%;background:#ff5f56}.bar i+i{background:#ffbd2e}.bar i+i+i{background:#27c93f}
.in{padding:24px}
.photo{width:100%;border-radius:12px;display:block}
.line{border-top:1px solid #ffffff1f;padding-top:16px}
.field{border:1px solid #ffffff1f;border-radius:8px;padding:11px 14px;color:#ffffff59;margin-bottom:12px;font-size:15px}
footer{border-top:1px solid #ffffff14;font-size:13px;color:#ffffff66;padding-top:22px;padding-bottom:30px}'''

def win(t,body): return f'<div class="win"><div class="bar"><i></i><i></i><i></i>&nbsp;&nbsp;{t}</div><div class="in">{body}</div></div>'
nav='<nav class="w"><b>GREP.STUDIO</b><span>Services</span><span>Réalisations</span><span>Qui suis-je</span><span class="g">Me contacter</span></nav>'
foot='<footer class="w">GREP.STUDIO · Kevin BYTEBIER · Épernay · Mentions légales · Profil développeur</footer>'
needs=[('Être visible en ligne','Un site clair, à votre image, lisible sur téléphone.'),('Ne plus tout faire à la main','E-mails, recopies, tâches qui reviennent chaque semaine.'),('Un outil pour votre métier','Quand le tableur ne suffit plus.'),('Réparer l’existant','Sans forcément tout refaire.')]
steps=['On en discute','Je vous propose une solution','Je réalise, vous suivez','Mise en ligne et prise en main']
S='<section class="w"><h2>Ce que je peux faire pour vous</h2><div class="cols c4">'+''.join(f'<div class="line"><h3>{a}</h3><p>{b}</p></div>' for a,b in needs)+'</div></section>'
E='<section class="w"><h2>Comment ça se passe</h2><div class="cols c4">'+''.join(f'<div class="line"><h3 class="g">{i}</h3><p>{s}</p></div>' for i,s in enumerate(steps,1))+'</div></section>'
R='<section class="w"><h2>Une réalisation</h2><div class="cols c2"><img class="photo" src="poster.jpg"><div><h3>Un portail pour le suivi agricole</h3><p>La création d’une tâche, refondue en un seul formulaire qui s’adapte à la tâche choisie.</p></div></div></section>'
Q='<section class="w"><div class="cols" style="grid-template-columns:170px 1fr;align-items:center"><img class="photo" src="kbPortfolio.png"><div><h2 style="margin-bottom:8px">Du brûleur au clavier</h2><p>Plus de 15 ans dans la technique, le management et l’aérostation. Aujourd’hui développeur, avec le goût du travail préparé et des explications claires.</p></div></div></section>'
C='<section class="w" style="text-align:center"><h2>Et si on en parlait ?</h2><p>Pas besoin d’un cahier des charges : quelques lignes suffisent.</p><span class="btn">Parlons de votre projet</span></section>'
intro='Je suis Kevin, développeur indépendant à Épernay. Vous expliquez avec vos mots, je m’occupe de la technique.'
title='Des sites et des outils sur mesure pour votre activité'
cta='<span class="btn">Parlons de votre projet</span>'

# 1 Rencontre
h1=f'<section class="w"><div class="cols" style="grid-template-columns:1.4fr 1fr;align-items:center"><div><h1>Bonjour, moi c’est Kevin.<br><span class="g">Je fabrique vos outils numériques.</span></h1><p style="margin-top:20px">Développeur indépendant à Épernay. Vous expliquez avec vos mots, je m’occupe de la technique.</p>{cta}</div><img class="photo" src="kbPortfolio.png"></div></section>'
# 2 Avant/après
note=lambda t,r,x:f'<div style="background:#e8dfa0;color:#222;padding:14px 18px;margin:0 0 -4px {x}px;width:80%;transform:rotate({r}deg);box-shadow:0 4px 10px #0009;font-family:cursive">{t}</div>'
rows=''.join(f'<p style="display:flex;justify-content:space-between;border-bottom:1px solid #ffffff14;padding:10px 0"><span>{a}</span><span class="g">{b}</span></p>' for a,b in [('Mme Roux · sam. 9','acompte reçu'),('Mariage Leroy · mar. 12','acompte reçu'),('M. Petit · ven. 15','à relancer')])
h2=f'<section class="w" style="text-align:center"><h1>Moins de post-it,<br><span class="g">plus de temps pour votre métier.</span></h1><p style="margin-top:16px">{intro}</p>{cta}<div class="cols" style="grid-template-columns:1fr 50px 1fr;align-items:center;margin-top:48px;text-align:left"><div>{note("Mme Roux — bouquet samedi ??",-3,0)}{note("rappeler le mariage du 12 !!",2,50)}{note("acompte Petit : payé ?",-1,15)}</div><h1 class="g">→</h1>{win("vos commandes · exemple",rows)}</div></section>'
# 3 Message
form='<h3>Racontez-moi votre besoin</h3><p style="margin-bottom:14px;font-size:14px">Avec vos mots.</p><div class="field">Votre e-mail</div><div class="field" style="height:120px">« Je perds mes soirées à recopier mes commandes… »</div><span class="btn" style="margin:0;display:block;text-align:center">Envoyer</span>'
h3=f'<section class="w"><div class="cols c2"><div><h1>{title}</h1><p style="margin-top:20px">{intro}</p><p class="g" style="margin-top:22px">● Disponible, dans la Marne et à distance</p></div>{win("nouveau message",form)}</div></section>'
# 4 Besoins
items=''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid #ffffff26;padding:22px 0"><div><h2 style="margin:0">{a}</h2><p>{b}</p></div><h2 class="g" style="margin:0">→</h2></div>' for a,b in needs)
h4=f'<section class="w"><h1 style="margin-bottom:10px">De quoi avez-vous <span class="g">besoin ?</span></h1><p style="margin-bottom:30px">{intro}</p>{items}</section>'
# 5 Devis
lines=''.join(f'<div style="display:flex;justify-content:space-between;border-top:1px dashed #0005;padding:12px 0"><span>{a}</span><span>☐</span></div>' for a,_ in needs)
h5=f'<section class="w"><div class="cols c2"><div><h1>Un projet clair,<br><span class="g">dès le premier échange.</span></h1><p style="margin-top:20px">{intro}</p>{cta}</div><div style="background:#f4f2ea;color:#1c1d18;padding:34px;font:15px/1.5 monospace;transform:rotate(1.5deg);box-shadow:0 20px 40px #000c"><b>GREP.STUDIO</b><br>Votre demande<br><br>{lines}<div style="border-top:1px dashed #0005;padding-top:14px">Autre : ______________________</div></div></div></section>'

pages=[('1-rencontre','La rencontre',h1+S+R+E+C),('2-avant-apres','Avant / après',h2+S+E+Q+C),('3-message','Écrivez-moi',h3+S+R+Q),('4-besoins','Par besoin',h4+E+R+Q+C),('5-devis','La feuille de devis',h5+R+E+Q+C)]
for f,n,b in pages:
    open(f+'.html','w').write(f'<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{n}</title><style>{css}</style>{nav}{b}{foot}</html>')
links=''.join(f'<a href="{f}.html" style="color:#000;text-decoration:none"><span class="btn" style="margin-right:12px">{i}. {n}</span></a>' for i,(f,n,_) in enumerate(pages,1))
cards=''.join(f'<a href="{f}.html" style="color:#fff;text-decoration:none"><h3>{i}. {n}</h3><img class="photo" style="border:1px solid #9be80044;margin-bottom:30px" src="{f}.png"></a>' for i,(f,n,_) in enumerate(pages,1))
open('index.html','w').write(f'<!doctype html><meta charset="utf-8"><title>5 landing pages</title><style>{css}</style><section class="w"><h2>5 landing pages GREP.STUDIO</h2><div class="cols c2" style="align-items:start">{cards}</div></section>')
