"""Generates index.html and compositions/sNN.html for THE SCROLL from the scene table in CLAUDE.md.
Run: python tools/build.py   (then apply grading with tools/grade.sh)"""
import json, os, math

SCENES = [  # (n, motion, text, cyan words)
 (1,"DRIFT","3:07 AM.",["3:07"]), (2,"DRIFT","Just one more.",["more."]), (3,"PULSE","Then another.",["another."]),
 (4,"PULSE","Welcome to the feed.",["feed."]), (5,"PULSE","Everything. All at once.",["once."]),
 (6,"PULSE","Remember this?",["Remember"]), (7,"PULSE","Later. Later. Later.",["Later.#3"]),
 (8,"PULSE","Where did the hours go?",["hours"]), (9,"PULSE","It doesn't feel like a trap.",["trap."]),
 (10,"PULSE+","That's how it works.",["works."]), (11,"BLACKOUT","1%",["1%"]), (12,"SLOW","Who is that?",["that?"]),
 (13,"STILL","Just stillness.",["stillness."]), (14,"SLOW","Stay here.",["here."]),
 (15,"DRIFT","The light was never in the screen.",["screen."]), (16,"DRIFT","Put it down.",["down."]),
 (17,"PAN","Boredom is the doorway.",["doorway."]), (18,"DRIFT","Begin.",["Begin."]), (19,"PANR","",[]),
 (20,"PAN","Your attention is your life.",["attention"]), (21,"DRIFT","Spend it where you want to grow.",["grow."]),
 (22,"TRIPTYCH","",[]), (23,"DRIFT","Look up.",["up."]), (24,"END","What will you build?",["build?"]),
]
SWIPES = [8.6,10.4,12.2,13.9,16.0,18.5,23.0,26.0,28.5,30.5,32.0,33.3,34.5,35.6,36.6,41.0,46.0,48.5,51.0,
          61.5,64.0,66.5,68.0,69.4,70.6,71.6,72.5,73.3,74.0]
SWIPE_SRC = [0.2,1.7,3.8,5.9,8.0]   # five different swipes inside swipe.mp3
X = 0.8                              # cross-dissolve length (scenes 15-24)

def timing(n):
    nom = (n-1)*7.5
    if n >= 15:
        return nom - X, 7.5 + X, X      # start, duration, local offset of the nominal start
    return nom, 7.5, 0.0

def seeded(i):  # deterministic pseudo-random in [-1,1]
    return math.sin(i*12.9898 + 78.233) * 43758.5453 % 2 - 1

def text_html(n, text, cyan):
    if not text: return ""
    words = text.split()
    spans = []
    for wi, w in enumerate(words):
        key = w + (f"#{wi+1}" if w == "Later." else "")
        cls = "w cy" if (w in cyan or key in cyan) else "w"
        spans.append(f'<span class="{cls}" id="s{n:02d}-w{wi}">{w}</span>')
    big = " big" if len(words) == 1 else ""
    return spans, big

def scene_file(n, motion, text, cyan):
    start, dur, off = timing(n)
    sid = f"s{n:02d}"
    img = f"assets/images/clean/s{n}.jpg"
    tl = []
    # ---- camera
    if motion == "TRIPTYCH":
        cam = f'''<div class="cam" id="{sid}-cam"><img id="{sid}-img" class="clip" data-start="0" data-duration="{dur}" src="{img}" alt=""></div>
    <div class="panel" id="{sid}-pa"><div class="pin" id="{sid}-pia"><img id="{sid}-ia" class="clip" data-start="0" data-duration="{dur}" src="{img}" alt="" style="left:0"></div></div>
    <div class="panel" id="{sid}-pb"><div class="pin" id="{sid}-pib"><img id="{sid}-ib" class="clip" data-start="0" data-duration="{dur}" src="{img}" alt="" style="left:-640px"></div></div>
    <div class="panel" id="{sid}-pc"><div class="pin" id="{sid}-pic"><img id="{sid}-ic" class="clip" data-start="0" data-duration="{dur}" src="{img}" alt="" style="left:-1280px"></div></div>'''
        tl.append(f'tl.fromTo("#{sid}-cam",{{opacity:0,scale:1.06}},{{opacity:1,scale:1.08,duration:{X},ease:"none"}},0);')
        tl.append(f'tl.to("#{sid}-cam",{{scale:1.09,duration:1.0,ease:"none"}},{X});')
        tl.append(f'tl.to("#{sid}-cam",{{opacity:0,duration:0.01}},2.0);')
        for k,(p,t0,t1) in enumerate([("a",2.0,4.1),("b",4.1,6.2),("c",6.2,dur)]):
            tl.append(f'tl.fromTo("#{sid}-p{p}",{{opacity:0}},{{opacity:1,duration:0.01}},{t0});')
            tl.append(f'tl.fromTo("#{sid}-pi{p}",{{scale:1.0}},{{scale:1.05,duration:{t1-t0:.2f},ease:"none"}},{t0});')
            if p != "c": tl.append(f'tl.to("#{sid}-p{p}",{{opacity:0,duration:0.01}},{t1});')
    else:
        cam = f'<div class="cam" id="{sid}-cam"{" data-hold" if motion=="STILL" else ""}><div class="shake" id="{sid}-shk"><img id="{sid}-img" class="clip" data-start="0" data-duration="{dur}" src="{img}" alt=""></div></div>'
        if motion in ("DRIFT","PULSE","PULSE+"):
            tl.append(f'tl.fromTo("#{sid}-cam",{{scale:1.06}},{{scale:1.13,duration:{dur},ease:"none"}},0);')
        elif motion == "SLOW":
            tl.append(f'tl.fromTo("#{sid}-cam",{{scale:1.06}},{{scale:1.10,duration:{dur},ease:"none"}},0);')
        elif motion in ("PAN","PANR"):
            a,b = (-1.5,1.5) if motion == "PAN" else (1.5,-1.5)
            tl.append(f'tl.fromTo("#{sid}-cam",{{scale:1.08,xPercent:{a}}},{{scale:1.08,xPercent:{b},duration:{dur},ease:"sine.inOut"}},0);')
        elif motion in ("STILL","END"):
            tl.append(f'tl.set("#{sid}-cam",{{scale:1.06}},0);')
        elif motion == "BLACKOUT":
            tl.append(f'tl.fromTo("#{sid}-cam",{{opacity:0,scale:1.06}},{{opacity:1,scale:1.07,duration:1.2,ease:"power1.out"}},2.5);')
            tl.append(f'tl.to("#{sid}-cam",{{scale:1.08,duration:3.9,ease:"none"}},3.7);')
            tl.append(f'tl.to("#{sid}-cam",{{opacity:0,duration:0.8,ease:"power1.in"}},6.6);')
        if n >= 15 and motion != "TRIPTYCH":
            tl.append(f'tl.fromTo("#{sid}-fade",{{opacity:0}},{{opacity:1,duration:{X},ease:"none"}},0);')
        if motion.startswith("PULSE"):
            amp = 1.6 if motion == "PULSE+" else 1.0
            for i, s in enumerate(SWIPES):
                lt = s - start
                if 0 <= lt < dur - 0.2:
                    dx, dy = seeded(i)*3*amp, seeded(i+50)*2.5*amp
                    tl.append(f'tl.to("#{sid}-shk",{{scale:{1+0.012*amp:.3f},x:{dx:.1f},y:{dy:.1f},duration:0.06,ease:"power2.out"}},{lt:.2f});')
                    tl.append(f'tl.to("#{sid}-shk",{{scale:1,x:0,y:0,duration:0.14,ease:"power2.inOut"}},{lt+0.06:.2f});')
    # ---- text
    txt = ""
    if text:
        spans, big = text_html(n, text, cyan)
        pos = ' style="top:28%"' if n == 1 else ''
        txt = f'<div class="card clip{big}" id="{sid}-card"{pos} data-start="0" data-duration="{dur}"><div class="line" id="{sid}-line">{" ".join(spans)}</div></div>'
        words = text.split()
        exit_end = dur - (X + 0.1 if n >= 14 and n < 24 else 0.1)
        if n == 7:   # one word per swipe beat
            for wi, s in enumerate([46.0, 48.5, 51.0]):
                tl.append(f'tl.fromTo("#{sid}-w{wi}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},{s-start:.2f});')
        elif n == 11:
            tl.append(f'tl.fromTo("#{sid}-w0",{{opacity:0}},{{opacity:1,duration:0.08}},3.0);')
            for k,t in enumerate([3.2,3.28,3.5,3.58]):
                tl.append(f'tl.to("#{sid}-w0",{{opacity:{0.2 if k%2==0 else 1},duration:0.01}},{t});')
            exit_end = 7.4
        else:
            t0 = off + (2.5 if n == 1 else (0.2 if n == 15 else 0.8))
            if len(words) <= 5:
                for wi in range(len(words)):
                    tl.append(f'tl.fromTo("#{sid}-w{wi}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},{t0+wi*0.12:.2f});')
            else:
                tl.append(f'tl.fromTo("#{sid}-line",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.6,ease:"power2.out"}},{t0:.2f});')
                tl.append(f'tl.set("#{sid}-card .w",{{opacity:1}},0);')
        if n == 24:
            exit_end = 178.0 - start
        if n == 15:   # key line: on screen from 105.2 s, held through the dissolve into Scene 16 (out by 112.4 s)
            exit_end = dur - 0.1
        tl.append(f'tl.to("#{sid}-line",{{opacity:0,duration:0.4,ease:"power1.in"}},{exit_end-0.4:.2f});')
    dot = ""
    if n == 24:
        dot = f'<div class="dot" id="{sid}-dot"></div>'
        d0 = 178.0 - start
        tl.append(f'tl.fromTo("#{sid}-dot",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.5,ease:"power2.out"}},{d0:.2f});')
        tl.append(f'tl.to("#{sid}-dot",{{scale:1.6,duration:0.35,ease:"power2.out"}},{d0+0.6:.2f});')
        tl.append(f'tl.to("#{sid}-dot",{{scale:1,duration:0.35,ease:"power2.in"}},{d0+0.95:.2f});')
        tl.append(f'tl.to("#{sid}-dot",{{opacity:0,duration:0.4,ease:"power1.in"}},{179.4-start:.2f});')
        tl.append(f'tl.to("#{sid}-cam",{{opacity:0,duration:1.2,ease:"power1.in"}},{d0-0.6:.2f});')
    tl.append(f'tl.set({{}},{{}},{dur});')
    fade_open = f'<div class="fade" id="{sid}-fade">' if (n >= 15 and motion != "TRIPTYCH") else '<div class="fade">'
    root_bg = "#0D0F14" if n < 15 else "transparent"
    return f'''<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{root_bg}; }}
    #root .fade {{ position:absolute; inset:0; }}
    #root .cam {{ position:absolute; inset:0; transform-origin:50% 50%; }}
    #root .shake {{ position:absolute; inset:0; transform-origin:50% 50%; }}
    #root .cam img {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
    #root .panel {{ position:absolute; top:0; left:640px; width:640px; height:1080px; overflow:hidden; opacity:0; }}
    #root .pin {{ position:absolute; inset:0; transform-origin:50% 50%; }}
    #root .pin img {{ position:absolute; top:0; width:1920px; height:1080px; }}
    #root .card {{ position:absolute; left:10%; right:10%; top:75%; height:16%; display:flex; align-items:center; justify-content:center; text-align:center; }}
    #root .line {{ font-family:"Inter",sans-serif; font-weight:700; font-size:70px; letter-spacing:0.01em; line-height:1.15; color:#FFFFFF; text-shadow:0 2px 12px rgba(0,0,0,0.65); }}
    #root .big .line {{ font-size:96px; font-weight:900; }}
    #root .w {{ display:inline-block; opacity:0; }}
    #root .cy {{ color:#00E5FF; text-shadow:0 0 14px rgba(0,229,255,0.55), 0 0 32px rgba(0,229,255,0.25), 0 2px 12px rgba(0,0,0,0.6); }}
    #root .dot {{ position:absolute; left:954px; top:534px; width:12px; height:12px; border-radius:50%; background:#00E5FF; box-shadow:0 0 12px 4px rgba(0,229,255,0.7), 0 0 40px 12px rgba(0,229,255,0.3); opacity:0; }}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
    {fade_open}
    {cam}
    </div>
    {txt}
    {dot}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    "+l for l in tl).lstrip()}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''

def audio_tags():
    A = []
    def a(id_, src, start, dur, vol, fin, fout, lane, mstart=0.0, rate=None):
        r = f' data-playback-rate="{rate}"' if rate else ""
        A.append(f'<audio id="{id_}" class="clip" src="assets/audio/{src}" data-start="{start}" data-duration="{dur}" data-media-start="{mstart}" data-volume="{vol}" data-fade-in="{fin}" data-fade-out="{fout}" data-track-index="{lane}"{r}></audio>')
    # clock-a: 1.0-22.5 (file is 7.7 s, so three stacked tags)
    a("clock-a1","clock.mp3",1.0,7.7,0.45,1.5,0.0,30); a("clock-a2","clock.mp3",8.7,7.7,0.45,0.0,0.0,30)
    a("clock-a3","clock.mp3",16.4,6.1,0.45,0.0,1.5,30)
    # clock-b: 52.5-60 at 1.6x (source 7.7 s -> 4.81 s per tag)
    a("clock-b1","clock.mp3",52.5,4.8,0.55,0.3,0.0,30,rate=1.6); a("clock-b2","clock.mp3",57.3,2.7,0.55,0.0,0.5,30,rate=1.6)
    for i, s in enumerate(SWIPES):
        a(f"swipe-{i+1:02d}","swipe.mp3",s,0.55,0.6,0.0,0.1,31,mstart=SWIPE_SRC[i % 5])
    a("rain","rain.mp3",80.0,55.0,0.40,3.0,4.0,32)
    a("heartbeat","heartbeat.mp3",90.0,21.4,0.50,2.0,3.0,33)
    a("piano-a","piano.mp3",105.0,25.8,0.60,4.0,0.5,34); a("piano-b","piano.mp3",130.0,25.8,0.60,0.5,0.5,35)
    a("piano-c","piano.mp3",155.0,25.0,0.60,0.5,6.0,34)
    return A

def index_html():
    hosts = []
    for n, motion, text, cyan in SCENES:
        start, dur, off = timing(n)
        lane = 1 if n < 15 else (2 if n % 2 else 1)
        hosts.append(f'<div id="s{n:02d}" data-composition-id="s{n:02d}" data-composition-src="compositions/s{n:02d}.html" data-start="{start:.1f}" data-duration="{dur:.1f}" data-track-index="{lane}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{n}"></div>')
    return f'''<!doctype html>
<html lang="en" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>THE SCROLL</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1920px; height:1080px; overflow:hidden; background:#0D0F14; }}
      #bg {{ position:absolute; inset:0; background:#0D0F14; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="180" data-width="1920" data-height="1080">
      <div id="bg"></div>
      {(chr(10)+"      ").join(hosts)}
      {(chr(10)+"      ").join(audio_tags())}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''

os.makedirs("compositions", exist_ok=True)
for sc in SCENES:
    with open(f"compositions/s{sc[0]:02d}.html", "w") as f: f.write(scene_file(*sc))
with open("index.html", "w") as f: f.write(index_html())
print("wrote index.html + 24 scenes")
