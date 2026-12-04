#!/usr/bin/env python3
"""Claude Wrapped: baut 9 Slides (1080x1350) als HTML und rendert PNGs nach ./out
Aufruf: python3 build.py   (fx.js und base.css muessen im selben Ordner liegen)"""
import os, subprocess, json, shutil, sys

# ---------- NUR DIESEN BLOCK ANPASSEN ----------
DATA = {
 "handle": "@deinname", "jahr": "2026",
 "minuten": "29.412", "minuten_sub": "Das sind über 20 Tage am Stück.",
 "tokens": "5,9 Milliarden", "tokens_kurz": "5,9 Mrd.",
 "tokens_sub": "Nur 26 Millionen davon hat Claude selbst geschrieben.<br>Der Rest war Nachlesen.",
 "modelle": [["Opus 5","53 %"],["Fable 5","23 %"],["Opus 5.5","19 %"],["Sonnet 5.5","2 %"],["Opus 4.8","1 %"]],
 "modell1_sub": "53 % von allem, was Claude dir geschrieben hat",
 "aufgaben": [["Websites bauen","782"],["Reels schneiden","528"],["Animationen","200"],["Commit &amp; Push","162"],["Dev Server starten","99"]],
 "nacht": "544", "nacht_sub": "Deine stärkste Stunde war trotzdem 15 Uhr.",
 "wort": "MACH", "wort_n": "770", "wort_extra": "Und 99 Mal: „starte den dev server“",
 "serie": "44 Tage", "serie_sub": "Stärkster Tag: 21. August mit 123 Prompts.",
 "prompts": "4.034", "genre": "Vibe Coding",
 # Texte (bei anderer Sprache uebersetzen). {x} wird durch die Zahl ersetzt.
 "t": {
  "minuten": "Apropos Zeit: Du hast dieses Jahr {x} Minuten mit Claude verbracht",
  "tokens": "Dabei sind {x} Tokens durchgelaufen",
  "modelle_h": "Deine Top-Modelle", "aufgaben_h": "Damit hast du Claude am meisten beschäftigt", "einheit": "Prompts",
  "nacht": "Andere haben geschlafen.<br>Du hast {x} Prompts<br>nach Mitternacht geschickt",
  "wort_h": "Dein meistgesagtes Wort", "wort_n": "{x} Mal gesagt",
  "serie": "Deine längste Serie:<br>{x} am Stück<br>mit Claude",
  "k_modelle": "Top-Modelle", "k_aufgaben": "Top-Aufgaben", "k_minuten": "Minuten mit Claude", "k_tokens": "Tokens", "k_prompts": "Prompts", "k_genre": "Top-Genre",
 },
}
# ---------- AB HIER NICHTS AENDERN ----------

D=DATA; T=D["t"]
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"out"); os.makedirs(OUT,exist_ok=True)
def chrome():
    c=[os.environ.get("CHROME",""),"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge","/Applications/Brave Browser.app/Contents/MacOS/Brave Browser","/Applications/Chromium.app/Contents/MacOS/Chromium",
       r"C:\Program Files\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]
    c+=[shutil.which(n) or "" for n in ("google-chrome","google-chrome-stable","chromium","chromium-browser","microsoft-edge","brave-browser")]
    for p in c:
        if p and os.path.exists(p): return p
    sys.exit("Kein Chrome/Edge/Chromium gefunden. Pfad per Umgebungsvariable CHROME setzen.")
def b(x): return f"<b>{x}</b>"
BADGE='<div class="badge"><svg viewBox="-50 -50 100 100"><g fill="#cfeedd">'+"".join(f'<rect x="-7" y="-46" width="14" height="92" rx="7" transform="rotate({a})"/>' for a in (0,45,90,135))+'</g></svg></div>'
HEAD='<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><script src="fx.js"></script><style>%s</style></head><body>'
FOOT=f'<div class="foot">{D["handle"]}</div>'
BG='<canvas class="bg" id="c" width="540" height="675"></canvas>'
LIGHTFOOT='.foot{color:#eef7d6;opacity:1;text-shadow:0 0 8px rgba(10,8,32,.9),0 0 2px rgba(10,8,32,.9)}'
TXT_CSS='''.txt{position:absolute;left:%(pad)dpx;right:%(pad)dpx;top:50%%;transform:translateY(-58%%);text-align:center;font-weight:800;font-size:58px;line-height:1.22;letter-spacing:-.8px;color:#dcee5a}
.txt b{color:#fff;font-weight:900}.txt small{display:block;margin-top:38px;font-size:30px;font-weight:700;letter-spacing:0;opacity:.88;line-height:1.3}'''
def text_slide(text,sub,ring,pad=150):
    return HEAD%(TXT_CSS%{"pad":pad})+BG+f'<div class="txt">{text}<small>{sub}</small></div>'+FOOT+f"<script>rings(document.getElementById('c'),{json.dumps(ring)})</script></body></html>"
LOCKUP=f'<div class="row">{BADGE}<div class="lock l2">{D["jahr"]}WRAPPED</div></div>'
S={}
S["01-cover"]=HEAD%('''.wrap{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:6px}
.l1{font-size:226px;margin-left:-10px}.row{display:flex;align-items:center;gap:10px}.l2{font-size:116px}.badge{width:108px;height:108px}'''+LIGHTFOOT)+BG+f'<div class="wrap"><div class="lock l1">CLAUDE</div>{LOCKUP}</div>'+FOOT+"<script>marble(document.getElementById('c'),{seed:3.1,angle:-.55})</script></body></html>"
S["02-minuten"]=text_slide(T["minuten"].format(x=b(D["minuten"])),D["minuten_sub"],{"ax":.86,"ay":.275,"bw":.62})
S["03-tokens"]=text_slide(T["tokens"].format(x=b(D["tokens"])),D["tokens_sub"],{"ax":.95,"ay":.25,"bw":.30,"repeat":2,"wob":.14})
m=D["modelle"]; rest=m[1:5]; seeds=[7.3,12.9,21.4,30.2]
cover_fs=min(90,int(560/max(1,len(m[0][0]))))
S["04-modelle"]=HEAD%('''.h{position:absolute;left:0;right:0;top:64px;text-align:center;font-size:34px;font-weight:800;color:#dcee5a}
.cover{position:absolute;left:50%;top:150px;width:380px;height:380px;margin-left:-190px;border-radius:14px;overflow:hidden;box-shadow:0 18px 60px rgba(0,0,0,.6)}
.cover canvas{width:380px;height:380px;filter:blur(.8px)}.cover .in{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.cover .lock{font-size:'''+str(cover_fs)+'''px;-webkit-text-stroke:1.5px #0a0a0c}
.top{position:absolute;left:0;right:0;top:596px;text-align:center;font-size:68px;font-weight:900;letter-spacing:-2px}.top b{color:#dcee5a;margin-right:18px}
.tsub{position:absolute;left:0;right:0;top:690px;text-align:center;font-size:29px;font-weight:700;color:#dcee5a;opacity:.9}
.rows{position:absolute;left:190px;right:190px;top:790px}.r{display:flex;align-items:center;gap:26px;height:106px}
.r canvas{width:76px;height:76px;border-radius:8px;flex:none}.r .n{font-size:34px;font-weight:800;color:#dcee5a;width:26px;flex:none}
.r .t{font-size:42px;font-weight:800;letter-spacing:-.8px;flex:1;white-space:nowrap}.r .p{font-size:30px;font-weight:700;color:#dcee5a}''')+BG+f'<div class="h">{T["modelle_h"]}</div><div class="cover"><canvas id="m" width="380" height="380"></canvas><div class="in"><div class="lock">{m[0][0].upper()}</div></div></div><div class="top"><b>1</b>{m[0][0]}</div><div class="tsub">{D["modell1_sub"]}</div><div class="rows">'+"".join(f'<div class="r"><span class="n">{i+2}</span><canvas id="k{i}" width="76" height="76"></canvas><span class="t">{t}</span><span class="p">{p}</span></div>' for i,(t,p) in enumerate(rest))+'</div>'+FOOT+"<script>rings(document.getElementById('c'),{cx:.5,cy:.252,ax:.30,ay:.118,bw:.5,grain:36,glow:[0,0,0]});marble(document.getElementById('m'),{seed:5.7,angle:-.3,scale:1.7,grain:40,tmin:.36});"+"".join(f"marble(document.getElementById('k{i}'),{{seed:{seeds[i]},angle:{-0.9+i*0.5},scale:1.3,grain:40}});" for i in range(len(rest)))+"</script></body></html>"
a=D["aufgaben"][:5]; afs=min(54,int(54*21/max(len(t.replace('&amp;','&')) for t,_ in a)))
S["05-aufgaben"]=HEAD%('''.h{position:absolute;left:0;right:0;top:330px;text-align:center;font-size:34px;font-weight:800;color:#dcee5a}
.rows{position:absolute;left:150px;right:150px;top:418px}.r{display:flex;align-items:baseline;gap:26px;height:104px}
.r .n{font-size:40px;font-weight:800;color:#dcee5a;width:30px;flex:none}.r .t{font-size:'''+str(afs)+'''px;font-weight:900;letter-spacing:-1.4px;flex:1;white-space:nowrap}
.r .p{font-size:28px;font-weight:700;color:#dcee5a;white-space:nowrap}''')+BG+f'<div class="h">{T["aufgaben_h"]}</div><div class="rows">'+"".join(f'<div class="r"><span class="n">{i+1}</span><span class="t">{t}</span><span class="p">{p} {T["einheit"]}</span></div>' for i,(t,p) in enumerate(a))+'</div>'+FOOT+"<script>rings(document.getElementById('c'),{ax:.92,ay:.31,bw:.42,wob:.16})</script></body></html>"
S["06-nachteule"]=text_slide(T["nacht"].format(x=b(D["nacht"])),D["nacht_sub"],{"ax":.43,"ay":.95,"bw":.42,"wob":.14},pad=140)
wfs=min(330,int(1250/max(1,len(D["wort"]))))
S["07-wort"]=HEAD%('''.pill{position:absolute;left:50%;transform:translateX(-50%);background:#0a0a0c;color:#dcee5a;font-weight:800;border-radius:999px;white-space:nowrap;box-shadow:0 0 12px rgba(20,20,50,.5)}
.p1{top:372px;font-size:36px;padding:16px 36px}.p2{top:838px;font-size:36px;padding:16px 36px}.p3{top:936px;font-size:27px;padding:12px 28px;color:#fff}
.word{position:absolute;left:0;right:0;top:455px;height:330px;display:flex;align-items:center;justify-content:center;font-size:'''+str(wfs)+'''px;margin-left:-16px}'''+LIGHTFOOT)+BG+f'<div class="pill p1">{T["wort_h"]}</div><div class="lock word">{D["wort"].upper()}</div><div class="pill p2">{T["wort_n"].format(x=D["wort_n"])}</div>'+(f'<div class="pill p3">{D["wort_extra"]}</div>' if D.get("wort_extra") else "")+FOOT+"<script>marble(document.getElementById('c'),{seed:9.4,angle:.6})</script></body></html>"
S["08-serie"]=text_slide(T["serie"].format(x=b(D["serie"])),D["serie_sub"],{"ax":.50,"ay":.335,"bw":.30,"wob":.10,"glow":[0,0,0]},pad=215)
li=lambda rows:"".join(f"<li><b>{i+1}</b>{t}</li>" for i,(t,_) in enumerate(rows[:5]))
S["09-uebersicht"]=HEAD%'''.cover{position:absolute;left:50%;top:86px;width:400px;height:400px;margin-left:-200px;border-radius:14px;overflow:hidden;box-shadow:0 18px 60px rgba(0,0,0,.6)}
.cover canvas{width:400px;height:400px;filter:blur(.8px)}.cover .in{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.cover .l1{font-size:86px}.cover .row{display:flex;align-items:center;gap:5px}.cover .l2{font-size:43px}.cover .badge{width:42px;height:42px}.lock{-webkit-text-stroke:1.2px #0a0a0c}
.lists{position:absolute;left:96px;right:96px;top:560px;display:grid;grid-template-columns:1fr 1.12fr;gap:44px}
h3{font-size:27px;font-weight:700;color:#dcee5a;margin-bottom:12px}ol{list-style:none}
li{display:flex;align-items:baseline;gap:16px;font-size:36px;font-weight:800;line-height:1.48;letter-spacing:-.5px;white-space:nowrap}li b{font-weight:800;width:22px;flex:none;color:#dcee5a}
.stats{position:absolute;left:96px;right:96px;top:968px;display:grid;grid-template-columns:1fr 1.12fr;gap:44px;row-gap:26px}
.stats span{display:block;font-size:27px;font-weight:700;color:#dcee5a}.stats strong{display:block;font-size:66px;font-weight:900;letter-spacing:-2.5px;line-height:1.05;white-space:nowrap}'''+BG+f'<div class="cover"><canvas id="m" width="400" height="400"></canvas><div class="in"><div class="lock l1">CLAUDE</div>{LOCKUP}</div></div><div class="lists"><div><h3>{T["k_modelle"]}</h3><ol>{li(m)}</ol></div><div><h3>{T["k_aufgaben"]}</h3><ol>{li(a)}</ol></div></div><div class="stats"><div><span>{T["k_minuten"]}</span><strong>{D["minuten"]}</strong></div><div><span>{T["k_tokens"]}</span><strong>{D["tokens_kurz"]}</strong></div><div><span>{T["k_prompts"]}</span><strong>{D["prompts"]}</strong></div><div><span>{T["k_genre"]}</span><strong>{D["genre"]}</strong></div></div>'+FOOT+"<script>rings(document.getElementById('c'),{cx:.5,cy:.212,ax:.30,ay:.118,bw:.5,grain:36,glow:[0,0,0]});marble(document.getElementById('m'),{seed:3.1,angle:-.55,scale:1.7,grain:40})</script></body></html>"

C=chrome()
for name,html in S.items():
    p=os.path.join(HERE,f"s-{name}.html"); open(p,"w",encoding="utf-8").write(html)
    subprocess.run([C,"--headless=new","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=1","--window-size=1080,1350","--virtual-time-budget=9000",f"--screenshot={os.path.join(OUT,name+'.png')}","file://"+p.replace(os.sep,"/") if os.sep=="/" else "file:///"+p.replace(os.sep,"/")],stderr=subprocess.DEVNULL,check=True)
    print("ok",name)
