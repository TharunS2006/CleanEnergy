"""10 s vector-animation test in the One Light Films style (no images: every shape is SVG)."""
import math
W, H, D = 1920, 1080, 10.0
def rnd(i):  # deterministic pseudo-random 0..1
    return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1

def card(x, y, w, h, rot, op, i):
    lw = w * 0.62
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f})" opacity="{op:.2f}">'
            f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w*0.12:.0f}" fill="#7FEFFF" filter="url(#glow)"/>'
            f'<rect x="{-w/2+w*0.1:.0f}" y="{-h/2+h*0.12:.0f}" width="{w*0.8:.0f}" height="{h*0.42:.0f}" rx="{w*0.06:.0f}" fill="#BFF8FF"/>'
            f'<rect x="{-w/2+w*0.1:.0f}" y="{h*0.08:.0f}" width="{lw:.0f}" height="{max(3,h*0.05):.0f}" rx="2" fill="#3FB9CC"/>'
            f'<rect x="{-w/2+w*0.1:.0f}" y="{h*0.2:.0f}" width="{lw*0.7:.0f}" height="{max(3,h*0.05):.0f}" rx="2" fill="#3FB9CC"/></g>')

layers = []  # (id, speed px/s, card w, x range, opacity, count)
spec = [("far", 70, 46, (770, 1150), 0.0, 1), ("mid", 150, 88, (560, 1360), 0.5, 14), ("near", 330, 170, (200, 1720), 0.7, 10)]
for k, (lid, sp, cw, (x0, x1), op, n) in enumerate(spec):
    span = sp * D
    cards = []
    for i in range(n):
        x = x0 + rnd(k * 100 + i) * (x1 - x0)
        # keep near cards out of the centre so the figure stays readable
        if lid == "near" and 760 < x < 1160: x = 760 - 120 if rnd(k * 50 + i) < 0.5 else 1160 + 120
        y = -span + rnd(k * 200 + i) * (H + span)
        cards.append(card(x, y, cw, cw * 1.65, (rnd(k * 300 + i) - 0.5) * 16, op * (0.7 + 0.3 * rnd(i)), i))
    layers.append((lid, span, "".join(cards)))

walls = '''
<defs>
 <linearGradient id="wallL" x1="0" x2="1"><stop offset="0" stop-color="#151a23"/><stop offset="1" stop-color="#232b39"/></linearGradient>
 <linearGradient id="wallR" x1="1" x2="0"><stop offset="0" stop-color="#151a23"/><stop offset="1" stop-color="#232b39"/></linearGradient>
 <linearGradient id="shaft" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#00E5FF" stop-opacity="0.28"/><stop offset="1" stop-color="#00E5FF" stop-opacity="0"/></linearGradient>
 <radialGradient id="spill" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#00E5FF" stop-opacity="0.55"/><stop offset="1" stop-color="#00E5FF" stop-opacity="0"/></radialGradient>
 <linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3442" stop-opacity="0"/><stop offset="1" stop-color="#2a3442" stop-opacity="0.75"/></linearGradient>
 <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="soft"><feGaussianBlur stdDeviation="22"/></filter>
</defs>
<image href="assets/images/bg_s4.jpg" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
'''
# geometric architecture on both walls (blocks + stairs)
arch = []
for side in (0, 1):
    pts = "0,0 720,170 720,860 0,1080" if side == 0 else "1920,0 1200,170 1200,860 1920,1080"
    arch.append(f'<polygon points="{pts}" fill="url(#{"wallL" if side == 0 else "wallR"})"/>')
    for j in range(7):
        bx = 60 + j * 95; by = 120 + (rnd(side * 40 + j) * 520)
        bw, bh = 70 + rnd(j + 9) * 40, 120 + rnd(j + 19) * 160
        if side: bx = 1920 - bx - bw
        arch.append(f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="#10141b" opacity="0.85"/>')
        arch.append(f'<rect x="{bx+8:.0f}" y="{by+12:.0f}" width="{bw*0.35:.0f}" height="{bh*0.4:.0f}" rx="{bw*0.17:.0f}" fill="#0b0e13"/>')
    for s in range(9):  # stairs
        sx = 260 + s * 34 if side == 0 else 1660 - s * 34 - 60
        arch.append(f'<rect x="{sx}" y="{760 - s*26}" width="60" height="26" fill="#1a212c" stroke="#0e1218" stroke-width="2"/>')
floor = '<polygon points="720,860 1200,860 1920,1080 0,1080" fill="#11151c"/><rect x="760" y="880" width="400" height="200" fill="#151a22" opacity="0.6"/>'

figure = '''
<g id="fig" transform="translate(960,1012) scale(0.56)">
  <ellipse cx="0" cy="4" rx="78" ry="12" fill="#000" opacity="0.5"/>
  <g id="legL"><rect x="-38" y="-125" width="32" height="125" rx="10" fill="#07080b"/><rect x="-44" y="-14" width="42" height="16" rx="8" fill="#07080b"/></g>
  <g id="legR"><rect x="6" y="-125" width="32" height="125" rx="10" fill="#07080b"/><rect x="2" y="-14" width="42" height="16" rx="8" fill="#07080b"/></g>
  <g id="body">
    <g id="armL"><rect x="-82" y="-282" width="28" height="135" rx="13" fill="#07080b"/></g>
    <g id="armR"><rect x="54" y="-282" width="28" height="135" rx="13" fill="#07080b"/></g>
    <path d="M-70,-290 Q-76,-210 -52,-118 L52,-118 Q76,-210 70,-290 Q0,-312 -70,-290 Z" fill="#090a0e"/>
    <circle cx="74" cy="-170" r="70" fill="url(#spill)"/>
    <g id="head">
      <path d="M-46,-300 Q-50,-372 0,-382 Q50,-372 46,-300 Q0,-288 -46,-300 Z" fill="#090a0e"/>
      <path d="M-44,-338 Q0,-404 44,-338" fill="none" stroke="#00E5FF" stroke-width="7" stroke-linecap="round" filter="url(#glow)"/>
      <rect x="-56" y="-346" width="16" height="34" rx="7" fill="#00E5FF" filter="url(#glow)"/>
      <rect x="40" y="-346" width="16" height="34" rx="7" fill="#00E5FF" filter="url(#glow)"/>
    </g>
  </g>
</g>'''

special = '''
<g id="book" transform="translate(1250,560) scale(1.05)" opacity="0">
  <g filter="url(#glow)"><rect x="-70" y="-90" width="140" height="180" rx="16" fill="none" stroke="#00E5FF" stroke-width="6"/>
  <path d="M0,-60 L0,60 M-45,-50 Q-22,-62 0,-50 Q22,-62 45,-50 L45,52 Q22,40 0,52 Q-22,40 -45,52 Z" fill="none" stroke="#00E5FF" stroke-width="5" stroke-linejoin="round"/></g>
</g>
<g id="pix">''' + "".join(
    f'<rect class="px" id="px{i}" x="{1250 + (i%5-2)*28 - 9}" y="{560 + (i//5-2)*32 - 9}" width="18" height="18" fill="#7FEFFF" opacity="0"/>' for i in range(25)) + '</g>'

fog = '<rect id="fog1" x="-200" y="860" width="2400" height="240" fill="url(#fog)" filter="url(#soft)" opacity="0.6"/>'
svg = (f'<svg id="stage" class="clip" data-start="0" data-duration="{D}" viewBox="0 0 1920 1080" width="1920" height="1080" '
       f'style="position:absolute;inset:0">{walls}<g id="world">' + 
       "".join(f'<g id="L_{lid}">{c}</g>' for lid, span, c in layers[:2]) + fog + figure + special +
       f'<g id="L_{layers[2][0]}">{layers[2][2]}</g></g></svg>')

# ---------------- timeline
T = []
T.append(f'tl.fromTo("#world",{{scale:1}},{{scale:1.06,duration:{D},ease:"none",svgOrigin:"960 540"}},0);')
for lid, span, _ in layers:
    T.append(f'tl.fromTo("#L_{lid}",{{y:0}},{{y:{span:.0f},duration:{D},ease:"none"}},0);')
T.append('tl.fromTo("#fog1",{x:-80},{x:80,duration:10,ease:"sine.inOut"},0);')
# walk cycle 0.2 - 6.0 s (period 0.9 s)
t = 0.2; k = 0
while t < 5.8:
    a, b = ("#legL", "#legR") if k % 2 == 0 else ("#legR", "#legL")
    T.append(f'tl.to("{a}",{{scaleY:0.86,y:-6,duration:0.225,ease:"sine.inOut",transformOrigin:"50% 0%"}},{t:.3f});')
    T.append(f'tl.to("{a}",{{scaleY:1,y:0,duration:0.225,ease:"sine.inOut",transformOrigin:"50% 0%"}},{t+0.225:.3f});')
    T.append(f'tl.to("#armL",{{rotation:{8 if k%2==0 else -8},duration:0.45,ease:"sine.inOut",transformOrigin:"50% 6%"}},{t:.3f});')
    T.append(f'tl.to("#armR",{{rotation:{-6 if k%2==0 else 6},duration:0.45,ease:"sine.inOut",transformOrigin:"50% 6%"}},{t:.3f});')
    T.append(f'tl.to("#body",{{y:-5,duration:0.225,ease:"sine.out"}},{t:.3f});')
    T.append(f'tl.to("#body",{{y:0,duration:0.225,ease:"sine.in"}},{t+0.225:.3f});')
    t += 0.45; k += 1
T.append('tl.fromTo("#fig",{scale:0.56},{scale:0.52,duration:6,ease:"none",svgOrigin:"960 1012"},0);')
T.append('tl.to(["#armL","#armR"],{rotation:0,duration:0.4,ease:"sine.out",transformOrigin:"50% 6%"},5.85);')
# stop and look up at the cards
T.append('tl.to("#head",{y:-6,rotation:-5,duration:0.8,ease:"power2.out",transformOrigin:"50% 100%"},6.1);')
# a sketchbook card drifts in
T.append('tl.fromTo("#book",{opacity:0,scale:0.4,x:1250,y:330},{opacity:1,scale:1.05,x:1250,y:560,duration:1.4,ease:"power2.out"},6.4);')
# swipe: right arm sweeps up and across
T.append('tl.to("#armR",{rotation:-150,duration:0.22,ease:"power3.out",transformOrigin:"50% 6%"},7.85);')
T.append('tl.to("#armR",{rotation:0,duration:0.5,ease:"power2.inOut",transformOrigin:"50% 6%"},8.15);')
T.append('tl.to("#book",{opacity:0,duration:0.08},8.05);')
for i in range(25):
    dx = ((i % 5) - 2) * 60 + (rnd(i + 500) - 0.5) * 120 + 140
    dy = ((i // 5) - 2) * 50 + (rnd(i + 600) - 0.5) * 140 - 60
    T.append(f'tl.fromTo("#px{i}",{{opacity:1,x:0,y:0}},{{opacity:0,x:{dx:.0f},y:{dy:.0f},duration:{0.7 + rnd(i+700)*0.5:.2f},ease:"power2.out",immediateRender:false}},8.05);')
T.append('tl.to("#head",{y:0,rotation:0,duration:0.6,ease:"sine.inOut",transformOrigin:"50% 100%"},8.6);')
# text
words = [("Welcome", ""), ("to", ""), ("the", ""), ("feed.", " cy")]
T += [f'tl.fromTo("#t1w{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.35,ease:"power2.out"}},{1.2 + i*0.12:.2f});' for i in range(4)]
T.append('tl.to("#t1",{opacity:0,duration:0.4,ease:"power1.in"},5.3);')
T.append('tl.fromTo("#t2w0",{opacity:0,y:14},{opacity:1,y:0,duration:0.35,ease:"power2.out"},8.2);')
T.append('tl.to("#t2",{opacity:0,duration:0.4,ease:"power1.in"},9.4);')
T.append('tl.fromTo("#fadeout",{opacity:0},{opacity:1,duration:0.45,ease:"power1.in"},9.5);')
T.append(f'tl.set({{}},{{}},{D});')

t1 = " ".join(f'<span class="w{c}" id="t1w{i}">{w}</span>' for i, (w, c) in enumerate(words))
html = f'''<!doctype html>
<html lang="en" data-resolution="landscape">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
 *{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;overflow:hidden;background:#0D0F14}}
 #vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(5,6,9,0.6) 100%);pointer-events:none}}
 .card{{position:absolute;left:10%;right:10%;top:7%;height:14%;display:flex;align-items:center;justify-content:center}}
 .line{{font-family:"Inter",sans-serif;font-weight:700;font-size:70px;color:#FFF;text-shadow:0 2px 12px rgba(0,0,0,.65)}}
 .w{{display:inline-block;opacity:0}} .cy{{color:#00E5FF;text-shadow:0 0 14px rgba(0,229,255,.55),0 0 32px rgba(0,229,255,.25),0 2px 12px rgba(0,0,0,.6)}}
 #fadeout{{position:absolute;inset:0;background:#0D0F14;opacity:0}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">
 {svg}
 <div id="vig"></div>
 <div class="card clip" id="t1" data-start="0" data-duration="{D}"><div class="line">{t1}</div></div>
 <div class="card clip" id="t2" data-start="0" data-duration="{D}"><div class="line"><span class="w cy" id="t2w0">Later.</span></div></div>
 <div id="fadeout"></div>
 <audio id="amb" class="clip" src="assets/audio/clock.mp3" data-start="0" data-duration="7.7" data-media-start="0" data-volume="0.35" data-fade-in="1.0" data-fade-out="1.0" data-track-index="10"></audio>
 <audio id="sw" class="clip" src="assets/audio/swipe.mp3" data-start="7.9" data-duration="0.5" data-media-start="0.2" data-volume="0.8" data-fade-in="0" data-fade-out="0.1" data-track-index="11"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 {chr(10).join(" "+x for x in T)}
 window.__timelines["main"] = tl;
</script>
</body></html>'''
open("index.html", "w").write(html)
print("ok", len(T), "tweens")
