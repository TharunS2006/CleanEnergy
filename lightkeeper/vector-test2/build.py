"""Lightkeeper 2D vector test: 15 s, 1080x1920. Every shape is SVG, animated with GSAP."""
import math
W, H, D = 1080, 1920, 15.0
OUT = "#D9954A"      # thin warm outline (locked character style)
INK = "#07090d"      # silhouette fill
def rnd(i): return (math.sin(i * 12.9898 + 78.233) * 43758.5453) % 1

def limb(id_, x1, y1, x2, y2, w=34):
    # amber outline = wider amber stroke under a dark stroke
    d = f"M{x1},{y1} L{x2},{y2}"
    return (f'<g id="{id_}"><path d="{d}" stroke="{OUT}" stroke-width="{w+6}" stroke-linecap="round" opacity=".85"/>'
            f'<path d="{d}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/></g>')

defs = f'''<defs>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1420"/><stop offset="1" stop-color="#1a2232"/></linearGradient>
 <linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16233a"/><stop offset="1" stop-color="#22324d"/></linearGradient>
 <radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFB547" stop-opacity=".55"/><stop offset=".45" stop-color="#E8903A" stop-opacity=".18"/><stop offset="1" stop-color="#E8903A" stop-opacity="0"/></radialGradient>
 <radialGradient id="cold" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#9CCBFF" stop-opacity=".6"/><stop offset="1" stop-color="#6FA8FF" stop-opacity="0"/></radialGradient>
 <radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#03050a" stop-opacity=".85"/></radialGradient>
 <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0"/></filter>
 <clipPath id="win"><rect x="130" y="380" width="330" height="430" rx="6"/></clipPath>
 <clipPath id="scr"><rect x="-15" y="-29" width="30" height="58" rx="5"/></clipPath>
</defs>'''

room = '''
<rect width="1080" height="1920" fill="url(#wall)"/>
<rect y="1400" width="1080" height="520" fill="#0b0f16"/>
<rect y="1398" width="1080" height="4" fill="#1d2535"/>
<!-- window with moon and rain -->
<rect x="120" y="370" width="350" height="450" rx="10" fill="#0a0e15"/>
<g clip-path="url(#win)">
 <rect x="130" y="380" width="330" height="430" fill="url(#night)"/>
 <circle cx="370" cy="470" r="38" fill="#c9d3e6" opacity=".55"/>
 <path d="M130,700 L200,650 L250,680 L320,620 L380,660 L460,610 L460,810 L130,810Z" fill="#111a29"/>
 <g id="rain">''' + "".join(
    f'<line x1="{140+rnd(i)*320:.0f}" y1="{(rnd(i+50)*860)-430:.0f}" x2="{136+rnd(i)*320:.0f}" y2="{(rnd(i+50)*860)-400:.0f}" stroke="#8fa6c9" stroke-width="2" opacity=".35"/>'
    for i in range(46)) + '''</g>
</g>
<rect x="290" y="370" width="10" height="450" fill="#0a0e15"/><rect x="120" y="590" width="350" height="10" fill="#0a0e15"/>
<!-- poster on wall: abandoned sketch (hint for later) -->
<rect x="620" y="560" width="150" height="190" rx="4" fill="#141b28" stroke="#222c3d" stroke-width="3" transform="rotate(4 695 655)"/>
<path d="M650,700 Q690,610 740,690" stroke="#2a3549" stroke-width="5" fill="none" transform="rotate(4 695 655)"/>
'''

lantern_glow = '<circle id="glowBig" cx="860" cy="1125" r="520" fill="url(#warm)"/>'
cold_glow = '<circle id="coldGlow" cx="470" cy="1020" r="230" fill="url(#cold)" opacity=".7"/>'

bed = '''
<rect x="110" y="930" width="44" height="480" rx="10" fill="#0c1018"/>
<rect x="130" y="1250" width="720" height="90" rx="22" fill="#141b29"/>
<rect x="150" y="1330" width="30" height="70" fill="#0c1018"/><rect x="800" y="1330" width="30" height="70" fill="#0c1018"/>
<ellipse cx="235" cy="1205" rx="88" ry="46" fill="#1b2436"/>
'''

# character sitting up in bed, facing right toward the phone
figure = f'''
<g id="fig">
 <g id="torso">
  <path d="M292,1272 Q280,1150 316,1062 Q362,1038 412,1056 Q446,1140 436,1272 Z" fill="{INK}" stroke="{OUT}" stroke-width="3" stroke-opacity=".85"/>
 </g>
 <g id="head">
  <path d="M312,1018 Q296,930 362,912 Q434,910 446,984 Q452,1034 420,1056 L336,1058 Q316,1046 312,1018 Z" fill="{INK}" stroke="{OUT}" stroke-width="3" stroke-opacity=".85"/>
  <path d="M318,1030 Q300,1070 330,1080 L420,1072 Q440,1060 430,1040" fill="{INK}" stroke="{OUT}" stroke-width="3" stroke-opacity=".85"/>
  <path d="M410,960 Q440,975 436,1010 Q432,1040 412,1046 Q398,1010 410,960 Z" fill="#020306"/>
  <path id="faceLight" d="M432,972 Q446,1000 436,1034" stroke="#9CCBFF" stroke-width="4" fill="none" opacity=".55" filter="url(#glow)"/>
 </g>
 <g id="arm">
  {limb("upper", 400, 1082, 470, 1176)}
  <g id="fore">
   {limb("lower", 470, 1176, 546, 1080, 30)}
   <g id="phone" transform="translate(562,1052) rotate(-28)">
    <rect x="-18" y="-33" width="36" height="66" rx="7" fill="#05070a" stroke="{OUT}" stroke-width="2" stroke-opacity=".7"/>
    <g clip-path="url(#scr)"><rect x="-15" y="-29" width="30" height="58" fill="#7fb6ff"/>
     <g id="feed">''' + "".join(
        f'<rect x="-12" y="{-26+j*14}" width="24" height="10" rx="2" fill="{["#cfe4ff","#a5ccff","#e8f1ff"][j%3]}"/>' for j in range(12)) + f'''</g></g>
    <rect id="flash" x="-15" y="-29" width="30" height="58" rx="5" fill="#fff" opacity="0"/>
   </g>
   <circle cx="548" cy="1072" r="17" fill="{INK}" stroke="{OUT}" stroke-width="3" stroke-opacity=".85"/>
  </g>
 </g>
</g>'''

blanket = '''
<path d="M300,1290 L340,1210 Q470,1150 560,1090 Q610,1070 640,1150 Q680,1215 860,1232 L862,1300 Q560,1318 300,1306Z" fill="#202a3e"/>
<path d="M590,1120 Q610,1190 700,1222 M470,1180 Q520,1220 600,1240" stroke="#151d2c" stroke-width="5" fill="none"/>
'''

stand = f'''
<rect x="750" y="1182" width="230" height="218" rx="6" fill="#0d121b"/>
<rect x="750" y="1176" width="230" height="14" rx="4" fill="#161d2a"/>
<rect x="770" y="1250" width="190" height="6" fill="#090c12"/>
<g id="clock"><text id="ck1" x="790" y="1235" fill="#6f86a8" font-family="monospace" font-size="26">1:12</text>
<text id="ck2" x="790" y="1235" fill="#6f86a8" font-family="monospace" font-size="26" opacity="0">2:38</text>
<text id="ck3" x="790" y="1235" fill="#8fa6c9" font-family="monospace" font-size="26" opacity="0">3:51</text></g>
<g id="lantern">
 <rect x="822" y="1160" width="76" height="18" rx="4" fill="#120d08" stroke="{OUT}" stroke-width="2"/>
 <rect x="832" y="1078" width="56" height="84" rx="8" fill="#3a2812" opacity=".55" stroke="#6b4a25" stroke-width="3"/>
 <path d="M820,1080 L860,1052 L900,1080 Z" fill="#120d08" stroke="{OUT}" stroke-width="2"/>
 <path d="M842,1054 Q860,1010 878,1054" stroke="#6b4a25" stroke-width="5" fill="none"/>
 <g id="flame"><path d="M860,1094 Q882,1124 872,1146 Q860,1160 848,1146 Q838,1124 860,1094 Z" fill="#FFB547" filter="url(#glow)"/>
 <path d="M860,1116 Q870,1132 866,1144 Q860,1150 854,1144 Q850,1132 860,1116 Z" fill="#FFE7B0"/></g>
</g>'''

# the Feed: cold blue string from phone to lantern
P0, P1, P2 = (570, 1040), (720, 880), (858, 1100)
string = (f'<path id="string" d="M{P0[0]},{P0[1]} Q{P1[0]},{P1[1]} {P2[0]},{P2[1]}" stroke="#7fb6ff" stroke-width="3" fill="none" '
          f'filter="url(#glow)" stroke-dasharray="460" stroke-dashoffset="460" opacity=".9"/>')
sparks = "".join(f'<circle id="sp{i}" cx="0" cy="0" r="{4+rnd(i+90)*3:.1f}" fill="#FFC56A" filter="url(#glow)" opacity="0"/>' for i in range(9))

NC = 14
cards = "".join(
    f'<g id="cd{i}" opacity="0" transform="translate(560,1040)"><rect x="-34" y="-44" width="68" height="88" rx="9" fill="#a9cfff" opacity=".85" filter="url(#glow)"/>'
    f'<rect x="-26" y="-36" width="52" height="38" rx="5" fill="#e6f1ff"/><rect x="-26" y="10" width="40" height="6" rx="3" fill="#5f8fd0"/>'
    f'<rect x="-26" y="22" width="28" height="6" rx="3" fill="#5f8fd0"/></g>' for i in range(NC))

svg = (f'<svg id="stage" class="clip" data-start="0" data-duration="{D}" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;inset:0">'
       f'{defs}<g id="cam"><g transform="translate(-110,0)">{room}{lantern_glow}{bed}{cold_glow}{figure}{blanket}{stand}<g id="cards">{cards}</g>{string}{sparks}</g></g>'
       f'<rect width="1080" height="1920" fill="url(#vig)"/>'
       f'<rect id="grain" x="-60" y="-60" width="1200" height="2040" filter="url(#grain)" opacity=".07"/></svg>')

T = []
A = T.append
A('tl.fromTo("#cam",{scale:1.18},{scale:1.32,duration:15,ease:"sine.inOut",svgOrigin:"700 1080"},0);')
A('tl.fromTo("#rain",{y:-430},{y:0,duration:1.2,ease:"none",repeat:12},0);')
# breathing + slow head sink into the phone
A('tl.to("#torso",{scaleY:1.018,duration:1.6,ease:"sine.inOut",repeat:9,yoyo:true,svgOrigin:"364 1272"},0);')
A('tl.to("#head",{rotation:7,x:6,y:8,duration:12,ease:"sine.inOut",svgOrigin:"380 1056"},1);')
# lantern flicker (deterministic) + slow dimming
t = 0; k = 0
while t < D:
    d = 0.12 + rnd(k) * 0.18
    f = 1 - 0.45 * min(1, max(0, (t - 3) / 11))
    A(f'tl.to("#flame",{{scaleY:{(0.9+rnd(k+7)*0.2)*f:.3f},scaleX:{(0.94+rnd(k+3)*0.1)*(0.5+f/2):.3f},duration:{d:.3f},ease:"sine.inOut",svgOrigin:"860 1150"}},{t:.3f});')
    t += d; k += 1
A('tl.to("#lantern",{opacity:.6,duration:11,ease:"sine.in"},3);')
A('tl.to("#glowBig",{opacity:.12,scale:.55,duration:11,ease:"sine.in",svgOrigin:"860 1125"},3);')
# scrolling: thumb flick, feed moves, flash, card flies out, swipe sound
swipes = [1.0 + i * 1.05 - (0.12 * i if i > 6 else 0) for i in range(11)]
audio = []
for i, s in enumerate(swipes):
    A(f'tl.to("#fore",{{rotation:-5,duration:.12,ease:"power2.out",svgOrigin:"470 1176"}},{s:.2f});')
    A(f'tl.to("#fore",{{rotation:0,duration:.3,ease:"sine.inOut",svgOrigin:"470 1176"}},{s+.12:.2f});')
    A(f'tl.to("#feed",{{y:{-(i+1)*14 % 84 - 14},duration:.25,ease:"power2.out"}},{s:.2f});')
    A(f'tl.to("#flash",{{opacity:.55,duration:.06}},{s+.05:.2f});tl.to("#flash",{{opacity:0,duration:.3}},{s+.11:.2f});')
    A(f'tl.to("#coldGlow",{{opacity:1,duration:.08}},{s+.05:.2f});tl.to("#coldGlow",{{opacity:.7,duration:.5}},{s+.13:.2f});')
    if i < NC:
        dx = -80 + rnd(i + 30) * 380; dy = -260 - rnd(i + 40) * 420; r = (rnd(i + 60) - .5) * 40
        A(f'tl.to("#cd{i}",{{keyframes:[{{opacity:.95,scale:1,duration:.35,ease:"power2.out"}},'
          f'{{x:"+={dx:.0f}",y:"+={dy:.0f}",rotation:{r:.0f},opacity:0,duration:2.6,ease:"sine.out"}}]}},{s+.05:.2f});')
    audio.append(f'<audio id="sw{i}" class="clip" src="assets/audio/swipe.mp3" data-start="{s:.2f}" data-duration="0.45" '
                 f'data-media-start="{[0.2,1.7,3.8,5.9,8.0][i%5]}" data-volume="0.5" data-fade-in="0" data-fade-out="0.1" data-track-index="{20+i}"></audio>')
A('gsap.set("#cards g",{scale:.3});')
# the Feed string appears at 4 s, sparks of the lantern flow to the phone
A('tl.to("#string",{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"},4);')
A(f'''const B=(t)=>[(1-t)*(1-t)*{P2[0]}+2*(1-t)*t*{P1[0]}+t*t*{P0[0]},(1-t)*(1-t)*{P2[1]}+2*(1-t)*t*{P1[1]}+t*t*{P0[1]}];''')
for i in range(9):
    for rep in range(3):
        st = 5.4 + i * 0.42 + rep * 3.2
        if st > 14.2: continue
        A(f'(()=>{{const o={{p:0}},el=document.getElementById("sp{i}");tl.to(o,{{p:1,duration:1.5,ease:"sine.in",'
          f'onUpdate:()=>{{const [x,y]=B(o.p);el.setAttribute("cx",x);el.setAttribute("cy",y);el.setAttribute("opacity",o.p<.05||o.p>.97?0:.95-o.p*.5);}}}},{st:.2f});}})();')
# clock jumps: time is disappearing
A('tl.set("#ck1",{opacity:0},5.5);tl.set("#ck2",{opacity:1},5.5);tl.set("#ck2",{opacity:0},10);tl.set("#ck3",{opacity:1},10);')
# grain shimmer
for j in range(int(D / .083)):
    A(f'tl.set("#grain",{{x:{(rnd(j+300)-.5)*60:.0f},y:{(rnd(j+400)-.5)*60:.0f}}},{j*.083:.3f});')
# text + end fade
A('tl.fromTo("#txt",{opacity:0,y:18},{opacity:1,y:0,duration:.7,ease:"power2.out"},11.6);')
A('tl.to("#txt",{opacity:0,duration:.5,ease:"power1.in"},14.2);')
A('tl.to("#fade",{opacity:1,duration:.5,ease:"power1.in"},14.45);')
A(f'tl.set({{}},{{}},{D});')

html = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
 *{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#0f1420}}
 #txt{{position:absolute;left:8%;right:8%;top:20%;text-align:center;font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:78px;color:#f3ead9;
   text-shadow:0 2px 14px rgba(0,0,0,.8);opacity:0}}
 #fade{{position:absolute;inset:0;background:#05070b;opacity:0}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
 {svg}
 <div id="txt" class="clip" data-start="0" data-duration="{D}">Just one more.</div>
 <div id="fade" class="clip" data-start="0" data-duration="{D}"></div>
 <audio id="rainA" class="clip" src="assets/audio/rain.mp3" data-start="0" data-duration="{D}" data-media-start="20" data-volume="0.45" data-fade-in="1.2" data-fade-out="0.8" data-track-index="10"></audio>
 <audio id="clk" class="clip" src="assets/audio/clock.mp3" data-start="0.5" data-duration="7.2" data-media-start="0" data-volume="0.3" data-fade-in="0.6" data-fade-out="0.6" data-track-index="11"></audio>
 <audio id="clk2" class="clip" src="assets/audio/clock.mp3" data-start="7.7" data-duration="6.8" data-media-start="0.3" data-volume="0.3" data-fade-in="0.2" data-fade-out="0.8" data-track-index="12"></audio>
 <audio id="hb" class="clip" src="assets/audio/heartbeat.mp3" data-start="9.5" data-duration="5.3" data-media-start="0" data-volume="0.55" data-fade-in="1.5" data-fade-out="0.8" data-track-index="13"></audio>
 {chr(10).join(" "+a for a in audio)}
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
{chr(10).join(" "+x for x in T)}
 window.__timelines["main"] = tl;
</script>
</body></html>'''
open("index.html", "w").write(html)
print("ok", len(T))
