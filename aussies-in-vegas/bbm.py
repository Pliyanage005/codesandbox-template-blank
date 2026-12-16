# "Top 5 black belts, every weight" (men) in the belts-series format already on Instagram.
# Ratings, records and gyms are from ausbjjrankings.com as deployed on 15 Dec 2026 (site top 100 black belts + profile checks).
import io, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = [
 ('Feather', [('Liam Urwin','Absolute MMA','105-27',2342),('Michael De Marco','Team Perosh Mixed Martial Arts','51-17',2216),('Guilherme Luis Curzel Bernardi','Alliance BJJ Australia','26-13',2197),('Alan Brandao','A+BJJ Academy','74-34',2187),('Robert Diggle','Sydney West Martial Arts','16-9',2178)]),
 ('Light', [('David Stoilescu','Academy 411','55-12',2510),('Murilo Amaral','Alliance','31-7',2506),('Rodolfo Campani Nygaard','Gracie Barra Carlton','47-6',2373),('Thiago Ortiz','Ortiz Martial Arts Academy','59-18',2369),('Michael Messo','Australian Elite Team','60-36',2321)]),
 ('Middle', [('Josh Allsopp','Kumite Jiu Jitsu','118-9',2561),('Kaya Rudolph',"Ocean's Grappling",'43-7',2498),('Siraj Soufi','Absolute MMA','59-17',2439),('Ethan Cannon','De Been 100% Jiu Jitsu','245-35',2405),('Ariel Tabak','Kumite Jiu Jitsu','40-19',2372)]),
 ('Medium Heavy', [('Eduardo Tinoco','Gracie Barra Charlestown','11-1',2512),('Roberto Dib Frias','One Purpose BJJ','55-14',2447),('Lucas Kanard','Sydney Wrestling Academy','20-4',2406),('Pablo Torrealba','Scrappy MMA','64-6',2364),('William Dias','Clube Feijao','26-3',2331)]),
 ('Heavy', [('Augusto Cursino','Supreme Art Club','78-19',2429),('Vicente Cavalcanti','Southside Brazilian Jiu-Jitsu','45-7',2409),('Lincoln Hancock','Dominance','135-37',2403),('Werique Oliveira','Legacy','80-38',2344),('Marcelo Brito','SJJA Team','13-1',2320)]),
 ('Super Heavy', [('Anton Minenko','Garra Brazilian Jiu Jitsu Australia','83-14',2514),('Declan Moody','M16/Beachside Jiu-Jitsu','74-7',2489),('Daniel Schuardt','Precision MMA & Conditioning','79-18',2456),('Marcelo Gomide','TRINITY Australia','26-11',2424),('Sebastian Attard','Grappling Education','84-23',2396)]),
 ('Ultra Heavy', [('Josh Saunders','Sydney West Martial Arts','120-8',2575),('Belal Etiabari','Absolute MMA','22-4',2501),('Kirren Robson-Garth','Dominance','48-3',2467),('Thomas Messo','Australian Elite Team','42-15',2404),('Uros Culic','Arte Suave Brazilian Jiu Jitsu','106-22',2353)]),
]
TOTAL = 627  # 224 adults + 403 masters ranked on the site
F = ''.join(f"@font-face{{font-family:'Poppins'; font-weight:{w}; src:url(fonts/poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800,900))
CSS = F + """
*{box-sizing:border-box; margin:0; padding:0} body{background:#222}
section.slide{width:1080px; height:1440px; position:relative; overflow:hidden; margin:0 auto 30px; font-family:'Poppins'; color:#fff;
 background:radial-gradient(900px 620px at 50% 30%, #4a4744 0, #2a2826 45%, #171615 100%)}
/* mat pattern standing in for the photo */
section.slide:before{content:''; position:absolute; left:-200px; right:-200px; top:250px; height:620px; transform:perspective(900px) rotateX(58deg);
 background:repeating-linear-gradient(115deg,#d9d6d0 0 150px,#8d8a86 150px 300px); opacity:.16; -webkit-mask-image:linear-gradient(#0000,#000 30%,#000 60%,#0000); mask-image:linear-gradient(#0000,#000 30%,#000 60%,#0000)}
section.slide:after{content:''; position:absolute; inset:0; background:linear-gradient(#0000 40%, #121110 88%)}
section.slide>*{position:relative; z-index:2}
.logo{position:absolute!important; left:52px; top:184px; width:70px; height:70px; border-radius:16px; background:#0b0b0b; display:grid; place-items:center}
.logo i{width:34px; height:34px; border-radius:50%; background:#f4efe6}
.tag{position:absolute!important; right:122px; top:204px; font:600 24px/1 'Poppins'; letter-spacing:.12em}
h2{position:absolute!important; left:60px; right:130px; top:330px; font:900 104px/.95 'Poppins'; text-transform:uppercase; letter-spacing:-.02em; text-align:center}
h2.long{font-size:84px} .of{position:absolute!important; left:60px; right:130px; top:470px; text-align:center; font:500 30px/1 'Poppins'} .of b{font-weight:800}
.belt{position:absolute!important; left:50%; top:560px; margin-left:-165px; width:260px; height:34px; background:#0b0b0b; border:2px solid #3c3a38; border-radius:5px}
.belt:after{content:''; position:absolute; right:26px; top:-2px; bottom:-2px; width:60px; background:#c8102e}
.panel{position:absolute!important; left:52px; right:122px; top:660px; background:rgba(28,26,25,.9); border:1px solid #ffffff14; border-radius:30px; padding:10px 34px}
.r{display:grid; grid-template-columns:56px 1fr auto 116px; align-items:center; gap:0 10px; padding:15px 0; border-bottom:1px solid #ffffff1c} .r:last-child{border:0}
.r .n{font:800 36px/1 'Poppins'; color:#8f8c88} .r .nm{font:800 31px/1.1 'Poppins'} .r .g{font:500 22px/1.25 'Poppins'; color:#c9c5c0}
.r .wl{font:600 23px/1 'Poppins'; color:#c9c5c0; padding-right:14px} .r .rt{font:900 40px/1 'Poppins'; text-align:right}
.r.one .n,.r.one .rt{color:#ff5a1f}
.foot{position:absolute!important; left:52px; right:122px; top:1200px; text-align:center; font:500 23px/1.3 'Poppins'; letter-spacing:.03em}
.cov{position:absolute!important; left:60px; right:130px; top:640px; text-align:center}
.cov h1{font:900 138px/.98 'Poppins'; letter-spacing:-.02em; text-transform:uppercase} .cov h1.s{font-size:122px}
.cov p{font:800 42px/1.2 'Poppins'; margin-top:26px} .cov p b{color:#ff5a1f} .cov small{display:block; font:500 25px/1.4 'Poppins'; margin-top:22px; letter-spacing:.03em}
.end{position:absolute!important; left:60px; right:130px; top:420px; text-align:center}
.end h1{font:900 96px/1 'Poppins'; text-transform:uppercase; letter-spacing:-.02em} .end p{font:700 38px/1.3 'Poppins'; margin-top:40px} .end p b{color:#ff5a1f}
.end small{display:block; font:500 24px/1.5 'Poppins'; color:#c9c5c0; margin-top:60px}
"""
e = html.escape
top = lambda t: f'<div class="logo"><i></i></div><div class="tag">{t}</div>'
S = [f'<section class="slide">{top("MEN · AUSTRALIA")}<div class="belt" style="top:470px"></div><div class="cov"><h1>Top 5</h1><h1 class="s">Black belts</h1><p>Every <b>weight</b>.</p><small>Swipe to find your class →</small></div></section>']
for w, rows in DATA:
    rr = ''.join(f'<div class="r{" one" if i==0 else ""}"><div class="n">{i+1}</div><div><div class="nm">{e(n)}</div><div class="g">{e(g)}</div></div><div class="wl">{wl}</div><div class="rt">{rt}</div></div>' for i,(n,g,wl,rt) in enumerate(rows))
    S.append(f'<section class="slide">{top("BLACK BELTS · MEN")}<h2 class="{"long" if len(w)>8 else ""}">{w}</h2><div class="of">Top 5 of <b>{TOTAL}</b> ranked black belts</div><div class="belt"></div><div class="panel">{rr}</div><div class="foot">Elo ratings · ausbjjrankings.com</div></section>')
S.append(f'<section class="slide">{top("BLACK BELTS · MEN")}<div class="end"><h1>Not on it yet?</h1><p>Find your rating at<br><b>ausbjjrankings.com</b></p><small>Men, adults &amp; masters · black belt · 5+ bouts · active in the last 2 years · fought a state-level Australian event · weight classes with 5+ ranked</small></div></section>')
io.open(os.path.join(HERE,'bbm.html'),'w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>'+''.join(S))
