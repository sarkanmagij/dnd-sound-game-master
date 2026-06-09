#!/usr/bin/env python3
"""Generate fantasy scene SVG images for the D&D Soundboard.
Each image is 400x400 (square, to match the aspect-square card layout).
"""
import os

OUT = "public/images/scenes"
os.makedirs(OUT, exist_ok=True)

def write(name, svg):
    path = f"{OUT}/{name}.svg"
    with open(path, "w") as f:
        f.write(svg)
    print(f"  ✓ {path}")

def defs_open():  return "<defs>"
def defs_close(): return "</defs>"

def lin_grad(gid, angle_y, *stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    x2 = "0" if angle_y else "1"
    y2 = "1" if angle_y else "0"
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'

def rad_grad(gid, cx, cy, r, *stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">{s}</radialGradient>'

def stars_svg(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" opacity="{op}"/>' for x,y,r,op in pts)

COMMON_STARS = [(40,30,1.5,0.8),(90,18,1,0.6),(150,45,1.5,0.7),(200,25,1,0.9),
                (260,38,1.5,0.6),(320,15,1,0.8),(370,42,1.5,0.7),(50,70,1,0.5),
                (130,80,1.5,0.6),(250,60,1,0.7),(340,75,1,0.5),(390,28,1.5,0.8)]

def moon_svg(cx, cy, r, col="#f5e8b0", hide_col=None, hx=None, hy=None):
    hr = int(r * 0.82)
    hx = hx if hx is not None else cx + int(r * 0.4)
    hy = hy if hy is not None else cy - int(r * 0.2)
    hc = hide_col or "#1a2240"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="0.92"/>'
            f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{hc}" opacity="0.88"/>')

def label(text, col="white", op=0.55):
    return (f'<text x="200" y="385" font-family="Georgia,serif" font-size="22" '
            f'fill="{col}" opacity="{op}" text-anchor="middle" '
            f'letter-spacing="5" font-weight="bold">{text.upper()}</text>')

def wrap(content, w=400, h=400):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">{content}</svg>')

# ──────────────────────────────────────────────────────────────────────────────
# 1. TOWN — cobblestone night, warm windows, steeple
# ──────────────────────────────────────────────────────────────────────────────
def town():
    d = (
        lin_grad("sk","1", ("0%","#0d1830"), ("100%","#2a3a60")) +
        lin_grad("gd","1", ("0%","#2a3040"), ("100%","#1a2030"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    stars = stars_svg(COMMON_STARS)
    mo = moon_svg(340, 55, 28, hide_col="#1a2a50", hx=354, hy=46)
    # Buildings
    blds = (
        '<rect x="0" y="200" width="55" height="200" fill="#0a1020"/>'
        '<rect x="20" y="175" width="15" height="25" fill="#0a1020"/>'
        '<rect x="50" y="215" width="70" height="200" fill="#0d1525"/>'
        '<rect x="60" y="185" width="50" height="30" fill="#0d1525"/>'
        # church steeple
        '<rect x="125" y="140" width="45" height="260" fill="#0a1020"/>'
        '<polygon points="147,85 125,140 170,140" fill="#0a1020"/>'
        # mid buildings
        '<rect x="175" y="205" width="65" height="200" fill="#0d1528"/>'
        '<rect x="185" y="180" width="45" height="25" fill="#0d1528"/>'
        '<rect x="248" y="195" width="80" height="205" fill="#0a1020"/>'
        '<rect x="258" y="165" width="60" height="30" fill="#0a1020"/>'
        # right cluster
        '<rect x="330" y="215" width="70" height="185" fill="#0d1525"/>'
        '<rect x="340" y="190" width="50" height="25" fill="#0d1525"/>'
    )
    # warm windows
    wins = (
        '<rect x="56" y="225" width="9" height="11" fill="#f6a030" opacity="0.9"/>'
        '<rect x="72" y="225" width="9" height="11" fill="#f6a030" opacity="0.8"/>'
        '<rect x="56" y="255" width="9" height="11" fill="#f6a030" opacity="0.7"/>'
        '<rect x="132" y="155" width="10" height="12" fill="#f6c060" opacity="0.9"/>'
        '<rect x="148" y="155" width="10" height="12" fill="#f6c060" opacity="0.8"/>'
        '<rect x="180" y="210" width="9" height="11" fill="#f6a030" opacity="0.85"/>'
        '<rect x="196" y="210" width="9" height="11" fill="#f6a030" opacity="0.7"/>'
        '<rect x="180" y="238" width="9" height="11" fill="#f6a030" opacity="0.9"/>'
        '<rect x="255" y="205" width="9" height="11" fill="#f6a030" opacity="0.8"/>'
        '<rect x="272" y="205" width="9" height="11" fill="#f6a030" opacity="0.75"/>'
        '<rect x="337" y="228" width="9" height="11" fill="#f6a030" opacity="0.85"/>'
        '<rect x="354" y="228" width="9" height="11" fill="#f6a030" opacity="0.7"/>'
    )
    ground = '<rect x="0" y="345" width="400" height="55" fill="url(#gd)"/>'
    return wrap(f"<defs>{d}</defs>{sky}{stars}{mo}{blds}{wins}{ground}{label('Town')}")

# ──────────────────────────────────────────────────────────────────────────────
# 2. CITY — deep night, dense tall skyline, cathedral
# ──────────────────────────────────────────────────────────────────────────────
def city():
    d = (
        lin_grad("sk","1", ("0%","#050c18"), ("100%","#0f1f38")) +
        lin_grad("gd","1", ("0%","#151f30"), ("100%","#0a1020"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    stars = stars_svg(COMMON_STARS + [(180,50,1,0.7),(300,35,1.5,0.6)])
    mo = moon_svg(60, 60, 22, hide_col="#050c18", hx=72, hy=52)
    blds = (
        # far background (lighter = more distant)
        '<rect x="0" y="220" width="30" height="180" fill="#0a1530" opacity="0.7"/>'
        '<rect x="25" y="200" width="25" height="200" fill="#0a1530" opacity="0.7"/>'
        '<rect x="45" y="230" width="20" height="170" fill="#0a1530" opacity="0.7"/>'
        # main skyline
        '<rect x="0" y="240" width="40" height="160" fill="#06101e"/>'
        '<rect x="35" y="190" width="50" height="210" fill="#06101e"/>'
        '<rect x="30" y="160" width="15" height="30" fill="#06101e"/>'  # antenna
        '<rect x="80" y="220" width="35" height="180" fill="#06101e"/>'
        # cathedral center
        '<rect x="120" y="130" width="60" height="270" fill="#060e1c"/>'
        '<polygon points="150,70 120,130 180,130" fill="#060e1c"/>'
        '<rect x="146" y="55" width="8" height="16" fill="#060e1c"/>'
        '<rect x="133" y="140" width="20" height="40" fill="#f5c060" opacity="0.18"/>'  # stained glass glow
        '<rect x="157" y="140" width="20" height="40" fill="#f5c060" opacity="0.18"/>'
        # right side
        '<rect x="190" y="180" width="55" height="220" fill="#06101e"/>'
        '<rect x="200" y="155" width="35" height="25" fill="#06101e"/>'
        '<rect x="250" y="200" width="45" height="200" fill="#06101e"/>'
        '<rect x="300" y="170" width="60" height="230" fill="#060e1c"/>'
        '<rect x="310" y="140" width="40" height="30" fill="#060e1c"/>'
        '<rect x="365" y="215" width="35" height="185" fill="#06101e"/>'
    )
    wins = (
        '<rect x="37" y="200" width="7" height="9" fill="#f6a040" opacity="0.8"/>'
        '<rect x="50" y="200" width="7" height="9" fill="#f6a040" opacity="0.7"/>'
        '<rect x="37" y="222" width="7" height="9" fill="#f6a040" opacity="0.85"/>'
        '<rect x="82" y="230" width="7" height="9" fill="#f6a040" opacity="0.7"/>'
        '<rect x="96" y="230" width="7" height="9" fill="#f6a040" opacity="0.8"/>'
        '<rect x="193" y="190" width="7" height="9" fill="#f6a040" opacity="0.9"/>'
        '<rect x="207" y="190" width="7" height="9" fill="#f6a040" opacity="0.7"/>'
        '<rect x="193" y="215" width="7" height="9" fill="#f6a040" opacity="0.75"/>'
        '<rect x="253" y="210" width="7" height="9" fill="#f6a040" opacity="0.85"/>'
        '<rect x="267" y="210" width="7" height="9" fill="#f6a040" opacity="0.7"/>'
        '<rect x="305" y="180" width="7" height="9" fill="#f6a040" opacity="0.9"/>'
        '<rect x="320" y="180" width="7" height="9" fill="#f6a040" opacity="0.8"/>'
        '<rect x="305" y="205" width="7" height="9" fill="#f6a040" opacity="0.7"/>'
        '<rect x="369" y="225" width="7" height="9" fill="#f6a040" opacity="0.85"/>'
    )
    ground = '<rect x="0" y="355" width="400" height="45" fill="url(#gd)"/>'
    return wrap(f"<defs>{d}</defs>{sky}{stars}{mo}{blds}{wins}{ground}{label('City')}")

# ──────────────────────────────────────────────────────────────────────────────
# 3. VILLAGE — twilight green, cottages, windmill
# ──────────────────────────────────────────────────────────────────────────────
def village():
    d = (
        lin_grad("sk","1", ("0%","#1a3a2e"), ("60%","#1a2e20"), ("100%","#0d1a12")) +
        lin_grad("gr","1", ("0%","#1a3a1a"), ("100%","#0d2010"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    stars = stars_svg([(30,25,1.5,0.7),(100,15,1,0.8),(200,30,1.5,0.6),(310,20,1,0.7),(380,35,1.5,0.5)])
    mo = moon_svg(350, 45, 25, col="#e8f5d0", hide_col="#1a3a2e", hx=362, hy=37)
    # hills
    hills = (
        '<ellipse cx="100" cy="320" rx="160" ry="80" fill="#0f2a12"/>'
        '<ellipse cx="320" cy="330" rx="140" ry="70" fill="#0d2810"/>'
        '<ellipse cx="200" cy="290" rx="200" ry="70" fill="#1a3a18"/>'
    )
    # cottages
    blds = (
        # left cottage
        '<rect x="30" y="270" width="70" height="80" fill="#1c2e1a"/>'
        '<polygon points="65,230 30,270 100,270" fill="#152012"/>'
        # middle cottage (taller)
        '<rect x="150" y="240" width="80" height="110" fill="#1a2c18"/>'
        '<polygon points="190,195 150,240 230,240" fill="#122012"/>'
        # right cottage
        '<rect x="290" y="265" width="65" height="85" fill="#1c2e1a"/>'
        '<polygon points="322,228 290,265 355,265" fill="#152012"/>'
        # windmill
        '<rect x="178" y="150" width="24" height="90" fill="#1c2a1a"/>'
        '<circle cx="190" cy="150" r="8" fill="#1a2818"/>'
        # windmill sails
        '<line x1="190" y1="150" x2="190" y2="115" stroke="#162016" stroke-width="5"/>'
        '<line x1="190" y1="150" x2="220" y2="155" stroke="#162016" stroke-width="5"/>'
        '<line x1="190" y1="150" x2="190" y2="185" stroke="#162016" stroke-width="5"/>'
        '<line x1="190" y1="150" x2="160" y2="155" stroke="#162016" stroke-width="5"/>'
    )
    wins = (
        '<rect x="48" y="278" width="12" height="14" fill="#f6c060" opacity="0.7"/>'
        '<rect x="68" y="278" width="12" height="14" fill="#f6a030" opacity="0.8"/>'
        '<rect x="166" y="255" width="14" height="16" fill="#f6c060" opacity="0.75"/>'
        '<rect x="190" y="255" width="14" height="16" fill="#f6a030" opacity="0.85"/>'
        '<rect x="304" y="272" width="12" height="14" fill="#f6c060" opacity="0.7"/>'
        '<rect x="322" y="272" width="12" height="14" fill="#f6a030" opacity="0.75"/>'
    )
    ground = '<rect x="0" y="340" width="400" height="60" fill="url(#gr)"/>'
    return wrap(f"<defs>{d}</defs>{sky}{stars}{mo}{hills}{blds}{wins}{ground}{label('Village')}")

# ──────────────────────────────────────────────────────────────────────────────
# 4. TAVERN — warm amber night, glowing tavern exterior
# ──────────────────────────────────────────────────────────────────────────────
def tavern():
    d = (
        lin_grad("sk","1", ("0%","#120500"), ("100%","#2a1000")) +
        rad_grad("gl", 200, 260, 120, ("0%","#f0800060"), ("100%","#00000000")) +
        lin_grad("gr","1", ("0%","#1a0a00"), ("100%","#0a0500"))
    )
    sky  = '<rect width="400" height="400" fill="url(#sk)"/>'
    glow = '<rect width="400" height="400" fill="url(#gl)"/>'
    stars = stars_svg([(40,30,1.5,0.6),(120,18,1,0.7),(280,25,1.5,0.5),(360,38,1,0.6)])
    # tavern building
    blds = (
        '<rect x="70" y="180" width="260" height="190" fill="#1a0e00"/>'
        '<rect x="50" y="165" width="300" height="20" fill="#150c00"/>'
        # roof with overhang
        '<polygon points="55,165 200,100 345,165" fill="#120a00"/>'
        # chimney with smoke glow
        '<rect x="150" y="80" width="22" height="60" fill="#100800"/>'
        '<rect x="240" y="90" width="18" height="50" fill="#100800"/>'
        # door
        '<rect x="170" y="295" width="60" height="75" fill="#c06020" opacity="0.3"/>'
        '<rect x="175" y="300" width="50" height="65" rx="25" fill="#f08030" opacity="0.2"/>'
    )
    # windows with warm glow
    wins = (
        # big side windows
        '<rect x="85" y="200" width="50" height="60" fill="#f08020" opacity="0.5"/>'
        '<rect x="265" y="200" width="50" height="60" fill="#f08020" opacity="0.5"/>'
        # smaller upper windows
        '<rect x="95" y="190" width="40" height="5" fill="#f0a040" opacity="0.7"/>'
        '<rect x="270" y="190" width="40" height="5" fill="#f0a040" opacity="0.7"/>'
        # window panes
        '<line x1="110" y1="200" x2="110" y2="260" stroke="#c07020" stroke-width="2" opacity="0.6"/>'
        '<line x1="85" y1="230" x2="135" y2="230" stroke="#c07020" stroke-width="2" opacity="0.6"/>'
        '<line x1="290" y1="200" x2="290" y2="260" stroke="#c07020" stroke-width="2" opacity="0.6"/>'
        '<line x1="265" y1="230" x2="315" y2="230" stroke="#c07020" stroke-width="2" opacity="0.6"/>'
    )
    # hanging sign
    sign = (
        '<line x1="175" y1="155" x2="175" y2="175" stroke="#3a1e00" stroke-width="3"/>'
        '<line x1="225" y1="155" x2="225" y2="175" stroke="#3a1e00" stroke-width="3"/>'
        '<rect x="170" y="172" width="60" height="22" rx="4" fill="#3a1e00"/>'
        '<text x="200" y="188" font-family="serif" font-size="11" fill="#f0a040" text-anchor="middle" opacity="0.9">INN</text>'
    )
    # barrels
    barrels = (
        '<ellipse cx="100" cy="355" rx="18" ry="12" fill="#2a1200"/>'
        '<rect x="82" y="320" width="36" height="35" fill="#2a1200"/>'
        '<ellipse cx="100" cy="320" rx="18" ry="8" fill="#331600"/>'
        '<ellipse cx="310" cy="355" rx="18" ry="12" fill="#2a1200"/>'
        '<rect x="292" y="320" width="36" height="35" fill="#2a1200"/>'
        '<ellipse cx="310" cy="320" rx="18" ry="8" fill="#331600"/>'
    )
    # torches
    torches = (
        '<rect x="64" y="265" width="6" height="25" fill="#2a1000"/>'
        '<ellipse cx="67" cy="262" rx="6" ry="10" fill="#f08020" opacity="0.8"/>'
        '<ellipse cx="67" cy="258" rx="4" ry="7" fill="#f8d060" opacity="0.9"/>'
        '<rect x="330" y="265" width="6" height="25" fill="#2a1000"/>'
        '<ellipse cx="333" cy="262" rx="6" ry="10" fill="#f08020" opacity="0.8"/>'
        '<ellipse cx="333" cy="258" rx="4" ry="7" fill="#f8d060" opacity="0.9"/>'
    )
    ground = '<rect x="0" y="355" width="400" height="45" fill="url(#gr)"/>'
    return wrap(f"<defs>{d}</defs>{sky}{glow}{stars}{blds}{wins}{sign}{barrels}{torches}{ground}{label('Tavern')}")

# ──────────────────────────────────────────────────────────────────────────────
# 5. DARK STREETS — near black, narrow alley, one torch
# ──────────────────────────────────────────────────────────────────────────────
def dark_streets():
    d = (
        lin_grad("sk","1", ("0%","#050508"), ("100%","#0d0d18")) +
        rad_grad("tl", 200, 240, 80, ("0%","#c0700040"), ("100%","#00000000")) +
        lin_grad("co","0", ("0%","#080810"), ("40%","#050510"), ("60%","#050510"), ("100%","#080810"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    # alley walls converging to vanishing point
    walls = (
        '<polygon points="0,0 130,180 130,400 0,400" fill="url(#co)"/>'
        '<polygon points="400,0 270,180 270,400 400,400" fill="url(#co)"/>'
        # brick texture hints
        '<line x1="0" y1="80" x2="130" y2="200" stroke="#0d0d20" stroke-width="1" opacity="0.4"/>'
        '<line x1="0" y1="160" x2="130" y2="220" stroke="#0d0d20" stroke-width="1" opacity="0.4"/>'
        '<line x1="400" y1="80" x2="270" y2="200" stroke="#0d0d20" stroke-width="1" opacity="0.4"/>'
        '<line x1="400" y1="160" x2="270" y2="220" stroke="#0d0d20" stroke-width="1" opacity="0.4"/>'
    )
    # torch on left wall
    torch_glow = '<rect width="400" height="400" fill="url(#tl)"/>'
    torch = (
        '<rect x="118" y="215" width="8" height="30" fill="#1a0a00"/>'
        '<ellipse cx="122" cy="212" rx="9" ry="14" fill="#f07020" opacity="0.85"/>'
        '<ellipse cx="122" cy="207" rx="6" ry="10" fill="#f8d060" opacity="0.95"/>'
    )
    # cobblestone dots
    cobble = "".join(
        f'<circle cx="{int(140+i*15+j*4)}" cy="{int(360+j*10)}" r="3" fill="#0a0a18" opacity="0.5"/>'
        for j in range(3) for i in range(9)
    )
    # distant light at end of alley
    distant = '<ellipse cx="200" cy="180" rx="15" ry="20" fill="#c08030" opacity="0.08"/>'
    ground = '<rect x="130" y="350" width="140" height="50" fill="#080815"/>'
    return wrap(f"<defs>{d}</defs>{sky}{walls}{cobble}{ground}{torch_glow}{torch}{distant}{label('Dark Streets')}")

# ──────────────────────────────────────────────────────────────────────────────
# 6. SPRINGVALE — bright day, rolling hills, church, river
# ──────────────────────────────────────────────────────────────────────────────
def springvale():
    d = (
        lin_grad("sk","1", ("0%","#5bb8d4"), ("50%","#8fd4e8"), ("100%","#c0e8f0")) +
        lin_grad("gr","1", ("0%","#2d8040"), ("100%","#1a5c28")) +
        lin_grad("hl","1", ("0%","#3a9a50"), ("100%","#2a7040"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    # clouds
    clouds = (
        '<ellipse cx="80" cy="60" rx="55" ry="25" fill="white" opacity="0.85"/>'
        '<ellipse cx="110" cy="55" rx="45" ry="22" fill="white" opacity="0.9"/>'
        '<ellipse cx="55" cy="65" rx="35" ry="18" fill="white" opacity="0.8"/>'
        '<ellipse cx="310" cy="80" rx="60" ry="22" fill="white" opacity="0.8"/>'
        '<ellipse cx="340" cy="75" rx="45" ry="20" fill="white" opacity="0.85"/>'
        '<ellipse cx="280" cy="85" rx="40" ry="18" fill="white" opacity="0.75"/>'
    )
    # sun
    sun = '<circle cx="320" cy="55" r="35" fill="#f5d060" opacity="0.9"/>'
    # hills
    hills = (
        '<ellipse cx="0" cy="330" rx="200" ry="100" fill="url(#hl)"/>'
        '<ellipse cx="400" cy="320" rx="200" ry="90" fill="url(#hl)"/>'
        '<ellipse cx="200" cy="350" rx="250" ry="80" fill="url(#gr)"/>'
    )
    # church steeple
    church = (
        '<rect x="160" y="240" width="80" height="120" fill="#e8d8b8"/>'
        '<rect x="170" y="220" width="60" height="20" fill="#d0c0a0"/>'
        '<polygon points="200,180 170,220 230,220" fill="#c0a880"/>'
        '<rect x="196" y="163" width="8" height="20" fill="#b09870"/>'
        '<rect x="183" y="255" width="34" height="45" fill="#a09080"/>'
        '<rect x="192" y="262" width="16" height="8" fill="#8a7868"/>'
    )
    # river
    river = (
        '<path d="M0,350 Q100,335 200,345 Q300,355 400,340" stroke="#6ab0d0" stroke-width="8" fill="none" opacity="0.7"/>'
        '<path d="M0,358 Q100,343 200,353 Q300,363 400,348" stroke="#8ac8e0" stroke-width="5" fill="none" opacity="0.5"/>'
    )
    ground = '<rect x="0" y="360" width="400" height="40" fill="url(#gr)"/>'
    # wildflowers
    flowers = "".join(
        f'<circle cx="{15+i*25}" cy="{370+((i*7)%20)}" r="3" fill="{"#f060a0" if i%3==0 else "#f5d040" if i%3==1 else "#80d080"}" opacity="0.7"/>'
        for i in range(16)
    )
    return wrap(f"<defs>{d}</defs>{sky}{sun}{clouds}{hills}{church}{river}{ground}{flowers}{label('Springvale','#1a3a20',0.6)}")

# ──────────────────────────────────────────────────────────────────────────────
# 7. MOUNTAINS — dawn sky, snow peaks, pine forest
# ──────────────────────────────────────────────────────────────────────────────
def mountains():
    d = (
        lin_grad("sk","1", ("0%","#e8c060"), ("35%","#c07030"), ("70%","#6090b0"), ("100%","#304060")) +
        lin_grad("sn","1", ("0%","#f0f0f8"), ("100%","#c0c8d8")) +
        lin_grad("gr","1", ("0%","#304060"), ("100%","#1a2535"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    # distant mountains (lighter)
    mtns_far = (
        '<polygon points="-20,320 80,140 200,310" fill="#4a6080" opacity="0.6"/>'
        '<polygon points="150,310 260,130 380,300" fill="#4a6080" opacity="0.6"/>'
        '<polygon points="250,320 340,150 450,320" fill="#4a6080" opacity="0.6"/>'
    )
    # main mountains
    mtns = (
        '<polygon points="-20,400 100,160 230,380" fill="#283850"/>'
        '<polygon points="100,400 200,100 310,380" fill="#1e2e45"/>'
        '<polygon points="170,400 290,120 420,400" fill="#243345"/>'
        '<polygon points="280,400 360,175 450,400" fill="#1e2e45"/>'
    )
    # snow caps
    snow = (
        '<polygon points="100,175 80,210 120,210" fill="url(#sn)" opacity="0.9"/>'
        '<polygon points="200,115 175,165 225,165" fill="url(#sn)" opacity="0.9"/>'
        '<polygon points="290,135 265,182 315,182" fill="url(#sn)" opacity="0.9"/>'
        '<polygon points="360,190 342,220 378,220" fill="url(#sn)" opacity="0.85"/>'
    )
    # pine tree silhouettes at base
    pines = "".join(
        f'<polygon points="{x},{h+50} {x-12},{h+50} {x},{h+20}" fill="#0d1820"/>'
        f'<polygon points="{x},{h+35} {x-14},{h+50} {x},{h+8}" fill="#0d1820"/>'
        f'<rect x="{x-3}" y="{h+50}" width="6" height="15" fill="#0d1820"/>'
        for x, h in [(30,260),(55,270),(75,255),(290,265),(315,255),(340,268),(365,260),(385,270)]
    )
    ground = '<rect x="0" y="360" width="400" height="40" fill="url(#gr)"/>'
    return wrap(f"<defs>{d}</defs>{sky}{mtns_far}{mtns}{snow}{pines}{ground}{label('Mountains','#f0e8d0',0.65)}")

# ──────────────────────────────────────────────────────────────────────────────
# 8. PLAINS — golden sunset, flat horizon, grass, clouds
# ──────────────────────────────────────────────────────────────────────────────
def plains():
    d = (
        lin_grad("sk","1", ("0%","#e86010"), ("30%","#f0a020"), ("65%","#e8c840"), ("100%","#c8a820")) +
        lin_grad("gr","1", ("0%","#3a6010"), ("100%","#1a3a08")) +
        rad_grad("su", 200, 200, 200, ("0%","#f8f04080"), ("100%","#00000000"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    sun_glow = '<rect width="400" height="400" fill="url(#su)"/>'
    # setting sun
    sun = '<circle cx="200" cy="250" r="55" fill="#f8d040" opacity="0.95"/>'
    # dramatic clouds
    clouds = (
        '<ellipse cx="60" cy="100" rx="80" ry="30" fill="#f0c040" opacity="0.6"/>'
        '<ellipse cx="100" cy="90" rx="60" ry="25" fill="#f0b030" opacity="0.7"/>'
        '<ellipse cx="330" cy="120" rx="90" ry="28" fill="#f0c040" opacity="0.6"/>'
        '<ellipse cx="360" cy="108" rx="65" ry="22" fill="#f0b030" opacity="0.7"/>'
        '<ellipse cx="200" cy="80" rx="100" ry="22" fill="#e8a820" opacity="0.5"/>'
    )
    # flat ground
    ground = '<rect x="0" y="255" width="400" height="145" fill="url(#gr)"/>'
    # horizon glow
    horiz = '<rect x="0" y="250" width="400" height="10" fill="#f8c030" opacity="0.4"/>'
    # tall grass silhouettes
    grass = "".join(
        f'<line x1="{x}" y1="270" x2="{x+int((x%7)-3)}" y2="{270-h}" stroke="#1a4008" stroke-width="{w}" opacity="0.8"/>'
        for x, h, w in [
            (10,35,2),(20,28,1.5),(35,40,2),(50,25,1),(65,38,2),(80,30,1.5),
            (100,33,2),(280,35,2),(300,28,1.5),(320,42,2),(340,25,1),(360,38,2),(380,30,1.5),
        ]
    )
    # distant trees on horizon
    tree_line = '<rect x="0" y="250" width="400" height="8" fill="#0d2a05" opacity="0.5"/>'
    return wrap(f"<defs>{d}</defs>{sky}{sun_glow}{sun}{clouds}{ground}{tree_line}{horiz}{grass}{label('Plains','#f5e8b0',0.65)}")

# ──────────────────────────────────────────────────────────────────────────────
# 9. FOREST — dark canopy, moonlit path, tall trees
# ──────────────────────────────────────────────────────────────────────────────
def forest():
    d = (
        lin_grad("sk","1", ("0%","#040e06"), ("100%","#0d2010")) +
        lin_grad("pa","1", ("0%","#1a3018"), ("100%","#0a1a0a")) +
        rad_grad("mo", 200, 0, 150, ("0%","#d0f0c040"), ("100%","#00000000"))
    )
    sky = '<rect width="400" height="400" fill="url(#sk)"/>'
    moon_glow = '<rect width="400" height="400" fill="url(#mo)"/>'
    mo = moon_svg(200, 40, 30, col="#d0f0c0", hide_col="#040e06", hx=218, hy=30)
    stars = stars_svg([(30,20,1,0.6),(80,35,1.5,0.5),(310,25,1,0.7),(370,15,1.5,0.6),(60,50,1,0.5)])
    # moonlit path (lighter strip down center)
    path = '<polygon points="130,400 160,220 240,220 270,400" fill="#0d2010" opacity="0.6"/>'
    path_light = '<polygon points="150,400 170,240 230,240 250,400" fill="#1a3a18" opacity="0.4"/>'
    # tree trunks
    trunks = "".join(
        f'<rect x="{x-w//2}" y="{y}" width="{w}" height="{400-y}" fill="#060f06"/>'
        for x, y, w in [(15,100,20),(45,120,18),(75,90,22),(100,140,16),(310,100,20),(340,120,18),(360,90,22),(385,140,16)]
    )
    # canopy left
    canopy_l = (
        '<polygon points="0,0 0,200 140,200 100,80 60,160 20,80" fill="#040e06"/>'
        '<polygon points="0,0 80,0 100,120 40,160 0,100" fill="#040c06"/>'
    )
    # canopy right
    canopy_r = (
        '<polygon points="400,0 400,200 260,200 300,80 340,160 380,80" fill="#040e06"/>'
        '<polygon points="400,0 320,0 300,120 360,160 400,100" fill="#040c06"/>'
    )
    # foreground roots/undergrowth
    fg = (
        '<ellipse cx="50" cy="395" rx="60" ry="20" fill="#020a04"/>'
        '<ellipse cx="350" cy="395" rx="60" ry="20" fill="#020a04"/>'
        '<ellipse cx="200" cy="400" rx="80" ry="15" fill="#0a1e08" opacity="0.6"/>'
    )
    # fireflies
    flies = "".join(
        f'<circle cx="{x}" cy="{y}" r="2" fill="#c0ff60" opacity="{op}"/>'
        for x,y,op in [(120,200,0.7),(180,180,0.6),(220,195,0.8),(280,205,0.65),(160,230,0.5),(240,235,0.6)]
    )
    return wrap(f"<defs>{d}</defs>{sky}{moon_glow}{mo}{stars}{path}{path_light}{trunks}{canopy_l}{canopy_r}{fg}{flies}{label('Forest','#c0f0a0',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 10. CAVE — dark blue, rocky entrance, glowing pool
# ──────────────────────────────────────────────────────────────────────────────
def cave():
    d = (
        lin_grad("sk","1", ("0%","#010408"), ("100%","#04101e")) +
        rad_grad("gl", 200, 380, 180, ("0%","#0040a040"), ("100%","#00000000")) +
        rad_grad("en", 200, 200, 100, ("0%","#1a3a6020"), ("100%","#00000000"))
    )
    bg = '<rect width="400" height="400" fill="url(#sk)"/>'
    pool_glow = '<rect width="400" height="400" fill="url(#gl)"/>'
    # cave opening (irregular polygon)
    opening_glow = '<rect width="400" height="400" fill="url(#en)"/>'
    # rocky walls
    left_wall = '<polygon points="0,0 0,400 80,400 60,300 90,240 50,160 110,100 80,50 120,0" fill="#020810"/>'
    right_wall = '<polygon points="400,0 400,400 320,400 340,300 310,240 350,160 290,100 320,50 280,0" fill="#020810"/>'
    # cave ceiling stalactites
    stalactites = (
        '<polygon points="100,0 90,60 110,0" fill="#020810"/>'
        '<polygon points="140,0 125,80 155,0" fill="#020810"/>'
        '<polygon points="175,0 165,50 185,0" fill="#020810"/>'
        '<polygon points="210,0 200,70 220,0" fill="#020810"/>'
        '<polygon points="245,0 230,55 260,0" fill="#020810"/>'
        '<polygon points="278,0 268,65 288,0" fill="#020810"/>'
        '<polygon points="310,0 300,45 320,0" fill="#020810"/>'
    )
    # glowing underground pool
    pool = (
        '<ellipse cx="200" cy="370" rx="110" ry="35" fill="#003870" opacity="0.7"/>'
        '<ellipse cx="200" cy="368" rx="90" ry="28" fill="#0050a0" opacity="0.5"/>'
        '<ellipse cx="200" cy="366" rx="70" ry="22" fill="#0070d0" opacity="0.3"/>'
    )
    # rocks
    rocks = (
        '<ellipse cx="100" cy="360" rx="30" ry="15" fill="#040c18"/>'
        '<ellipse cx="310" cy="355" rx="35" ry="18" fill="#040c18"/>'
        '<ellipse cx="200" cy="345" rx="20" ry="10" fill="#040c18" opacity="0.5"/>'
    )
    # small crystals
    crystals = (
        '<polygon points="280,300 275,330 285,330" fill="#4080c0" opacity="0.5"/>'
        '<polygon points="120,310 114,345 126,345" fill="#4080c0" opacity="0.4"/>'
        '<polygon points="170,320 164,350 176,350" fill="#6090d0" opacity="0.45"/>'
    )
    return wrap(f"<defs>{d}</defs>{bg}{pool_glow}{opening_glow}{left_wall}{right_wall}{stalactites}{pool}{rocks}{crystals}{label('Cave','#80d0ff',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 11. ANCIENT GROVE — mystical ancient trees, magical particles
# ──────────────────────────────────────────────────────────────────────────────
def ancient_grove():
    d = (
        lin_grad("sk","1", ("0%","#040f08"), ("100%","#0a1e0d")) +
        rad_grad("gl", 200, 250, 150, ("0%","#40c06030"), ("100%","#00000000"))
    )
    bg = '<rect width="400" height="400" fill="url(#sk)"/>'
    magic_glow = '<rect width="400" height="400" fill="url(#gl)"/>'
    # ancient massive tree trunks
    trunks = (
        # left giant
        '<path d="M-10,400 Q10,300 20,200 Q0,150 30,100 Q50,80 40,400" fill="#04100a"/>'
        # right giant
        '<path d="M410,400 Q390,300 380,200 Q400,150 370,100 Q350,80 360,400" fill="#04100a"/>'
        # center trunk
        '<path d="M170,400 Q175,320 185,240 Q180,200 195,400" fill="#061408"/>'
        '<path d="M230,400 Q225,320 215,240 Q220,200 205,400" fill="#061408"/>'
    )
    # gnarled roots
    roots = (
        '<path d="M40,400 Q60,360 20,340 Q40,310 60,340" stroke="#04100a" stroke-width="8" fill="none"/>'
        '<path d="M360,400 Q340,360 380,340 Q360,310 340,340" stroke="#04100a" stroke-width="8" fill="none"/>'
    )
    # canopy
    canopy = (
        '<ellipse cx="30" cy="120" rx="80" ry="60" fill="#030e07"/>'
        '<ellipse cx="0" cy="80" rx="60" ry="50" fill="#040f08"/>'
        '<ellipse cx="80" cy="90" rx="70" ry="55" fill="#030e07"/>'
        '<ellipse cx="370" cy="120" rx="80" ry="60" fill="#030e07"/>'
        '<ellipse cx="400" cy="80" rx="60" ry="50" fill="#040f08"/>'
        '<ellipse cx="320" cy="90" rx="70" ry="55" fill="#030e07"/>'
        '<ellipse cx="200" cy="80" rx="100" ry="50" fill="#030e07"/>'
        '<ellipse cx="160" cy="100" rx="70" ry="45" fill="#040f08"/>'
        '<ellipse cx="240" cy="100" rx="70" ry="45" fill="#040f08"/>'
    )
    # magical runes/circle
    runes = (
        '<circle cx="200" cy="280" r="60" stroke="#40c060" stroke-width="1.5" fill="none" opacity="0.4"/>'
        '<circle cx="200" cy="280" r="45" stroke="#60d080" stroke-width="1" fill="none" opacity="0.3"/>'
        '<ellipse cx="200" cy="320" rx="55" ry="15" fill="#20a04020" opacity="0.5"/>'
    )
    # magical particles/fireflies
    particles = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#80ff80" opacity="{op}"/>'
        for x,y,r,op in [
            (130,220,2,0.8),(160,190,1.5,0.7),(180,250,2,0.9),(220,210,1.5,0.75),
            (250,235,2,0.8),(275,200,1.5,0.7),(300,240,2,0.65),(150,300,1.5,0.6),
            (250,295,2,0.7),(200,180,1.5,0.8),(95,260,2,0.6),(310,265,1.5,0.7),
        ]
    )
    # mossy ground
    ground = (
        '<rect x="0" y="365" width="400" height="35" fill="#08180a"/>'
        '<ellipse cx="200" cy="370" rx="200" ry="20" fill="#0a1e0c" opacity="0.8"/>'
    )
    return wrap(f"<defs>{d}</defs>{bg}{magic_glow}{trunks}{roots}{canopy}{runes}{particles}{ground}{label('Ancient Grove','#80f0a0',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 12. SWAMP — murky greens, dead trees, fog, dark water
# ──────────────────────────────────────────────────────────────────────────────
def swamp():
    d = (
        lin_grad("sk","1", ("0%","#060d06"), ("100%","#101a0a")) +
        lin_grad("wt","1", ("0%","#0d1a08"), ("100%","#060d04")) +
        lin_grad("fg","1", ("0%","#10200d50"), ("100%","#10200d00"))
    )
    bg = '<rect width="400" height="400" fill="url(#sk)"/>'
    # fog layers
    fog = (
        '<rect x="0" y="240" width="400" height="60" fill="url(#fg)" opacity="0.7"/>'
        '<ellipse cx="100" cy="270" rx="150" ry="30" fill="#10200d" opacity="0.12"/>'
        '<ellipse cx="300" cy="260" rx="140" ry="28" fill="#10200d" opacity="0.10"/>'
    )
    # murky water
    water = (
        '<rect x="0" y="300" width="400" height="100" fill="url(#wt)"/>'
        '<ellipse cx="150" cy="305" rx="80" ry="12" fill="#0a1405" opacity="0.6"/>'
        '<ellipse cx="300" cy="310" rx="70" ry="10" fill="#0a1405" opacity="0.5"/>'
        # water reflections
        '<path d="M50,320 Q100,315 150,320 Q200,325 250,320 Q300,315 350,320" stroke="#182e10" stroke-width="2" fill="none" opacity="0.4"/>'
    )
    # twisted dead trees
    def dead_tree(x, h, lx, rx):
        return (
            f'<rect x="{x-5}" y="{h}" width="10" height="{320-h}" fill="#080d06"/>'
            f'<line x1="{x}" y1="{h+40}" x2="{x-lx}" y2="{h+10}" stroke="#080d06" stroke-width="6"/>'
            f'<line x1="{x}" y1="{h+70}" x2="{x+rx}" y2="{h+40}" stroke="#080d06" stroke-width="5"/>'
            f'<line x1="{x-lx}" y1="{h+10}" x2="{x-lx-20}" y2="{h-10}" stroke="#080d06" stroke-width="4"/>'
        )
    trees = (
        dead_tree(60, 100, 40, 30) +
        dead_tree(140, 130, 35, 45) +
        dead_tree(280, 110, 45, 35) +
        dead_tree(350, 125, 30, 40)
    )
    # glowing will-o-wisps
    wisps = (
        '<circle cx="100" cy="220" r="6" fill="#80e040" opacity="0.4"/>'
        '<circle cx="100" cy="220" r="3" fill="#c0ff60" opacity="0.7"/>'
        '<circle cx="290" cy="200" r="5" fill="#80e040" opacity="0.35"/>'
        '<circle cx="290" cy="200" r="2.5" fill="#c0ff60" opacity="0.65"/>'
        '<circle cx="200" cy="240" r="4" fill="#60e060" opacity="0.3"/>'
        '<circle cx="200" cy="240" r="2" fill="#a0ff80" opacity="0.6"/>'
    )
    # reeds at water's edge
    reeds = "".join(
        f'<line x1="{x}" y1="310" x2="{x+2}" y2="{310-h}" stroke="#1a2e10" stroke-width="2"/>'
        f'<ellipse cx="{x+1}" cy="{310-h}" rx="3" ry="8" fill="#1a2e10"/>'
        for x,h in [(30,50),(50,65),(70,45),(310,60),(330,50),(360,55),(380,42)]
    )
    return wrap(f"<defs>{d}</defs>{bg}{water}{fog}{trees}{reeds}{wisps}{label('Swamp','#a0d060',0.5)}")

# ──────────────────────────────────────────────────────────────────────────────
# 13. GRAVEYARD — purple-gray night, tombstones, bare trees, full moon
# ──────────────────────────────────────────────────────────────────────────────
def graveyard():
    d = (
        lin_grad("sk","1", ("0%","#080318"), ("100%","#1a1030")) +
        lin_grad("gr","1", ("0%","#1a1530"), ("100%","#0d0a20"))
    )
    bg = '<rect width="400" height="400" fill="url(#sk)"/>'
    stars = stars_svg(COMMON_STARS + [(170,20,1,0.7),(220,40,1.5,0.5)])
    # large full moon with cloud shadow
    mo = moon_svg(70, 65, 40, col="#e8d8f0", hide_col="#0d0820", hx=88, hy=55)
    # bare trees
    def bare_tree(x, y, h):
        return (
            f'<rect x="{x-4}" y="{y}" width="8" height="{h}" fill="#0d0a1e"/>'
            f'<line x1="{x}" y1="{y+int(h*0.3)}" x2="{x-25}" y2="{y+int(h*0.1)}" stroke="#0d0a1e" stroke-width="4"/>'
            f'<line x1="{x}" y1="{y+int(h*0.5)}" x2="{x+20}" y2="{y+int(h*0.35)}" stroke="#0d0a1e" stroke-width="3"/>'
            f'<line x1="{x-25}" y1="{y+int(h*0.1)}" x2="{x-38}" y2="{y-15}" stroke="#0d0a1e" stroke-width="2.5"/>'
            f'<line x1="{x-25}" y1="{y+int(h*0.1)}" x2="{x-15}" y2="{y-12}" stroke="#0d0a1e" stroke-width="2"/>'
        )
    trees = bare_tree(30, 120, 200) + bare_tree(360, 130, 190)
    # tombstones
    def tombstone(x, y, w, h, arch=True):
        shape = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1a1530"/>'
                 + (f'<ellipse cx="{x+w//2}" cy="{y}" rx="{w//2}" ry="{w//3}" fill="#1a1530"/>' if arch else ''))
        return shape
    stones = (
        tombstone(60, 275, 35, 55) +
        tombstone(120, 265, 28, 48) +
        tombstone(165, 280, 22, 42, arch=False) +
        tombstone(210, 260, 40, 62) +
        tombstone(265, 272, 30, 50) +
        tombstone(310, 268, 25, 45) +
        tombstone(350, 280, 32, 52)
    )
    # cross
    cross = (
        '<rect x="196" y="210" width="8" height="50" fill="#0d0a1e"/>'
        '<rect x="183" y="225" width="34" height="8" fill="#0d0a1e"/>'
    )
    # iron fence
    fence = "".join(
        f'<rect x="{x}" y="330" width="4" height="30" fill="#12101e"/>'
        f'<polygon points="{x+2},{325} {x-2},{335} {x+6},{335}" fill="#12101e"/>'
        for x in range(10, 400, 20)
    )
    ground = '<rect x="0" y="355" width="400" height="45" fill="url(#gr)"/>'
    return wrap(f"<defs>{d}</defs>{bg}{stars}{mo}{trees}{cross}{stones}{fence}{ground}{label('Graveyard','#d0c0e8',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 14. DUNGEON ENTRANCE — stone arch, torches, darkness
# ──────────────────────────────────────────────────────────────────────────────
def dungeon_entrance():
    d = (
        lin_grad("sk","1", ("0%","#020208"), ("100%","#0a0a18")) +
        lin_grad("st","1", ("0%","#0e0e22"), ("100%","#08081a")) +
        rad_grad("t1", 110, 250, 70, ("0%","#c0600040"), ("100%","#00000000")) +
        rad_grad("t2", 290, 250, 70, ("0%","#c0600040"), ("100%","#00000000")) +
        rad_grad("in", 200, 250, 80, ("0%","#08080000"), ("50%","#00000000"), ("100%","#00000000"))
    )
    bg = '<rect width="400" height="400" fill="url(#sk)"/>'
    # stone walls
    walls = (
        '<rect x="0" y="0" width="120" height="400" fill="url(#st)"/>'
        '<rect x="280" y="0" width="120" height="400" fill="url(#st)"/>'
    )
    # stone bricks
    def bricks(x0, y0, x1):
        lines = []
        w = x1 - x0
        for row in range(20):
            y = y0 + row * 22
            offset = (row % 2) * 18
            lines.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#06061a" stroke-width="1" opacity="0.5"/>')
            for col in range(0, w + 40, 36):
                cx = x0 + (col + offset) % w
                lines.append(f'<line x1="{cx}" y1="{y}" x2="{cx}" y2="{min(y+22, 400)}" stroke="#06061a" stroke-width="1" opacity="0.4"/>')
        return "".join(lines)
    brick_l = bricks(0, 0, 120)
    brick_r = bricks(280, 0, 400)
    # the arch
    arch = (
        '<path d="M80,400 L80,200 Q80,80 200,80 Q320,80 320,200 L320,400" fill="#060615" stroke="#0a0a20" stroke-width="3"/>'
        '<path d="M100,400 L100,210 Q100,105 200,105 Q300,105 300,210 L300,400" fill="#030310"/>'
    )
    # keystone
    keystone = '<polygon points="200,78 180,100 220,100" fill="#0a0a20"/>'
    # darkness inside arch
    inner_dark = '<path d="M100,400 L100,210 Q100,105 200,105 Q300,105 300,210 L300,400" fill="#01010a"/>'
    # torch glows
    glow_l = '<rect width="400" height="400" fill="url(#t1)"/>'
    glow_r = '<rect width="400" height="400" fill="url(#t2)"/>'
    # torch holders
    torch_l = (
        '<rect x="106" y="240" width="7" height="28" fill="#150a00"/>'
        '<ellipse cx="109" cy="237" rx="8" ry="12" fill="#e06020" opacity="0.85"/>'
        '<ellipse cx="109" cy="232" rx="5" ry="8" fill="#f8d050" opacity="0.95"/>'
    )
    torch_r = (
        '<rect x="287" y="240" width="7" height="28" fill="#150a00"/>'
        '<ellipse cx="290" cy="237" rx="8" ry="12" fill="#e06020" opacity="0.85"/>'
        '<ellipse cx="290" cy="232" rx="5" ry="8" fill="#f8d050" opacity="0.95"/>'
    )
    # rubble
    rubble = (
        '<ellipse cx="150" cy="390" rx="20" ry="10" fill="#0a0a18"/>'
        '<ellipse cx="250" cy="388" rx="18" ry="9" fill="#0a0a18"/>'
    )
    ground = '<rect x="0" y="370" width="400" height="30" fill="#08081a"/>'
    return wrap(f"<defs>{d}</defs>{bg}{walls}{brick_l}{brick_r}{inner_dark}{arch}{keystone}{ground}{rubble}{glow_l}{glow_r}{torch_l}{torch_r}{label('Dungeon Entrance','#b0a8e0',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 15. DUNGEON CORRIDOR — receding perspective, wall torches
# ──────────────────────────────────────────────────────────────────────────────
def dungeon_corridor():
    d = (
        lin_grad("bg","1", ("0%","#020208"), ("100%","#06060e")) +
        rad_grad("vp", 200, 200, 200, ("0%","#20186000"), ("70%","#00000000"), ("100%","#00000000"))
    )
    bg = '<rect width="400" height="400" fill="url(#bg)"/>'
    # perspective corridor — walls converge to vanishing point at (200, 175)
    VPX, VPY = 200, 175
    # ceiling / floor / walls
    corridor = (
        f'<polygon points="0,0 400,0 {VPX},{VPY}" fill="#06060e"/>'           # ceiling
        f'<polygon points="0,400 400,400 {VPX},{VPY}" fill="#08081a"/>'        # floor
        f'<polygon points="0,0 0,400 {VPX},{VPY}" fill="#07071a"/>'            # left wall
        f'<polygon points="400,0 400,400 {VPX},{VPY}" fill="#07071a"/>'        # right wall
    )
    # stone line pattern on walls
    def wall_lines(side):
        segs = []
        for i in range(1, 8):
            t = i / 8
            if side == 'L':
                x1, y1 = 0, int(400 * t)
                x2, y2 = VPX, VPY
            else:
                x1, y1 = 400, int(400 * t)
                x2, y2 = VPX, VPY
            segs.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0a0a1e" stroke-width="1" opacity="0.5"/>')
        return "".join(segs)
    stone_lines = wall_lines('L') + wall_lines('R')
    # floor tiles
    floor_tiles = "".join(
        f'<polygon points="{int(VPX + (VPX-200)*i/6)},{int(VPY + (400-VPY)*i/6)} '
        f'{int(VPX + (VPX-200)*(i+1)/6)},{int(VPY + (400-VPY)*(i+1)/6)} '
        f'{400},{int(VPY + (400-VPY)*(i+1)/6)} {400},{int(VPY + (400-VPY)*i/6)}" '
        f'fill="#07071a" opacity="0.3"/>'
        for i in range(6)
    )
    # wall torches with perspective scaling
    torch_data = [(0.25, 'L'), (0.5, 'L'), (0.75, 'L'), (0.25, 'R'), (0.5, 'R'), (0.75, 'R')]
    torches = ""
    for t, side in torch_data:
        scale = 1 - t * 0.7
        wall_x = int(t * VPX) if side == 'L' else int(400 - t * (400 - VPX))
        wall_y = int(VPY + (400 - VPY) * t * 0.7)
        wx = wall_x + (18 if side == 'L' else -18)
        r_torch = max(2, int(7 * scale))
        torches += (
            f'<rect x="{wx-2}" y="{wall_y-int(18*scale)}" width="4" height="{int(18*scale)}" fill="#1a0800" opacity="0.9"/>'
            f'<ellipse cx="{wx}" cy="{wall_y-int(18*scale)}" rx="{r_torch}" ry="{int(r_torch*1.6)}" fill="#d05020" opacity="0.7"/>'
            f'<ellipse cx="{wx}" cy="{wall_y-int(22*scale)}" rx="{int(r_torch*0.6)}" ry="{int(r_torch*1.2)}" fill="#f0c040" opacity="0.8"/>'
        )
    # arch at vanishing point
    far_arch = (
        f'<ellipse cx="{VPX}" cy="{VPY-10}" rx="30" ry="35" fill="#04040c"/>'
        f'<rect x="{VPX-22}" y="{VPY-10}" width="44" height="50" fill="#04040c"/>'
    )
    return wrap(f"<defs>{d}</defs>{bg}{corridor}{stone_lines}{floor_tiles}{torches}{far_arch}{label('Dungeon Corridor','#a0a8d8',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 16. DUNGEON LAIR — circular chamber, purple glow, pillars
# ──────────────────────────────────────────────────────────────────────────────
def dungeon_lair():
    d = (
        lin_grad("bg","1", ("0%","#040010"), ("100%","#0d0020")) +
        rad_grad("gl", 200, 280, 160, ("0%","#8000e040"), ("50%","#40008020"), ("100%","#00000000")) +
        rad_grad("cr", 200, 295, 40, ("0%","#c040ff80"), ("100%","#00000000"))
    )
    bg = '<rect width="400" height="400" fill="url(#bg)"/>'
    main_glow = '<rect width="400" height="400" fill="url(#gl)"/>'
    crystal_glow = '<rect width="400" height="400" fill="url(#cr)"/>'
    # floor circle
    floor = (
        '<ellipse cx="200" cy="330" rx="180" ry="55" fill="#080015" opacity="0.8"/>'
        '<ellipse cx="200" cy="330" rx="130" ry="40" fill="#0a0018" opacity="0.5"/>'
    )
    # rune circle on floor
    rune_circle = (
        '<ellipse cx="200" cy="310" rx="80" ry="25" stroke="#8000e0" stroke-width="1.5" fill="none" opacity="0.5"/>'
        '<ellipse cx="200" cy="310" rx="60" ry="19" stroke="#a020ff" stroke-width="1" fill="none" opacity="0.4"/>'
        '<ellipse cx="200" cy="310" rx="40" ry="13" stroke="#c040ff" stroke-width="1" fill="none" opacity="0.35"/>'
    )
    # rune marks on circle
    runes_detail = "".join(
        f'<line x1="{int(200 + 80*0.9*__import__("math").cos(a))}" y1="{int(310 + 25*0.9*__import__("math").sin(a))}" '
        f'x2="{int(200 + 80*1.1*__import__("math").cos(a))}" y2="{int(310 + 25*1.1*__import__("math").sin(a))}" '
        f'stroke="#c040ff" stroke-width="2" opacity="0.5"/>'
        for a in [0, 0.628, 1.257, 1.885, 2.513, 3.142, 3.770, 4.398, 5.027, 5.655]
    )
    # pillars
    import math
    pillars = ""
    for i, angle in enumerate([0.5, 1.1, 2.0, 2.6, 3.6, 4.3, 5.2, 5.8]):
        px = int(200 + 130 * math.cos(angle))
        py = int(280 + 40 * math.sin(angle))
        ph = int(120 + 20 * math.sin(angle + 1))
        pw = 22
        pillars += (
            f'<rect x="{px-pw//2}" y="{py-ph}" width="{pw}" height="{ph}" fill="#09001a"/>'
            f'<rect x="{px-pw//2-3}" y="{py-ph-8}" width="{pw+6}" height="10" fill="#0c0020"/>'  # capital
            f'<rect x="{px-pw//2-3}" y="{py-8}" width="{pw+6}" height="10" fill="#0c0020"/>'     # base
        )
    # central crystal/altar
    crystal = (
        '<polygon points="200,230 185,290 215,290" fill="#9010e0" opacity="0.6"/>'
        '<polygon points="200,230 192,260 208,260" fill="#c040ff" opacity="0.8"/>'
        '<polygon points="200,295 185,290 215,290" fill="#7008c0" opacity="0.5"/>'
        '<ellipse cx="200" cy="293" rx="18" ry="7" fill="#a020e0" opacity="0.6"/>'
    )
    # chains hanging from ceiling
    chains = "".join(
        f'<line x1="{x}" y1="0" x2="{x+5}" y2="200" stroke="#1a1030" stroke-width="2" stroke-dasharray="6,4" opacity="0.4"/>'
        for x in [80, 140, 260, 320]
    )
    # dark ceiling
    ceiling = '<rect x="0" y="0" width="400" height="60" fill="#040010" opacity="0.7"/>'
    return wrap(f"<defs>{d}</defs>{bg}{main_glow}{floor}{rune_circle}{runes_detail}{pillars}{chains}{crystal}{crystal_glow}{ceiling}{label('Dungeon Lair','#d080ff',0.55)}")

# ──────────────────────────────────────────────────────────────────────────────
# 17. DWARVEN KINGDOM — underground forge, magma, carved stone
# ──────────────────────────────────────────────────────────────────────────────
def dwarven_kingdom():
    d = (
        lin_grad("bg","1", ("0%","#0a0500"), ("100%","#180c00")) +
        lin_grad("mg","0", ("0%","#e0400000"), ("30%","#ff600060"), ("50%","#ff8000a0"), ("70%","#ff600060"), ("100%","#e0400000")) +
        rad_grad("fg", 200, 350, 200, ("0%","#ff700040"), ("100%","#00000000"))
    )
    bg = '<rect width="400" height="400" fill="url(#bg)"/>'
    forge_glow = '<rect width="400" height="400" fill="url(#fg)"/>'
    # cavern ceiling (stalactites)
    ceiling = '<rect x="0" y="0" width="400" height="50" fill="#08040000" opacity="0.7"/>'
    stalactites = (
        '<polygon points="30,0 20,55 40,0" fill="#0a0500"/>'
        '<polygon points="70,0 58,70 82,0" fill="#0a0500"/>'
        '<polygon points="120,0 110,50 130,0" fill="#0a0500"/>'
        '<polygon points="180,0 168,65 192,0" fill="#0a0500"/>'
        '<polygon points="240,0 228,58 252,0" fill="#0a0500"/>'
        '<polygon points="300,0 288,62 312,0" fill="#0a0500"/>'
        '<polygon points="355,0 345,50 365,0" fill="#0a0500"/>'
    )
    # stone floor and walls
    walls = (
        '<rect x="0" y="0" width="60" height="400" fill="#0c0600"/>'
        '<rect x="340" y="0" width="60" height="400" fill="#0c0600"/>'
    )
    # carved stone archways (dwarven architecture)
    arches = (
        '<path d="M60,400 L60,250 Q60,200 110,200 Q160,200 160,250 L160,400" fill="#100700" stroke="#1a0c00" stroke-width="2"/>'
        '<path d="M240,400 L240,250 Q240,200 290,200 Q340,200 340,250 L340,400" fill="#100700" stroke="#1a0c00" stroke-width="2"/>'
    )
    # support pillars
    pillars = (
        '<rect x="70" y="100" width="35" height="300" fill="#0e0600"/>'
        '<rect x="67" y="95" width="41" height="12" fill="#140800"/>'
        '<rect x="295" y="100" width="35" height="300" fill="#0e0600"/>'
        '<rect x="292" y="95" width="41" height="12" fill="#140800"/>'
    )
    # rune carvings on pillars
    rune_marks = (
        '<rect x="80" y="150" width="15" height="3" fill="#301800" opacity="0.8"/>'
        '<rect x="80" y="160" width="10" height="3" fill="#301800" opacity="0.8"/>'
        '<rect x="80" y="170" width="15" height="3" fill="#301800" opacity="0.8"/>'
        '<rect x="308" y="150" width="15" height="3" fill="#301800" opacity="0.8"/>'
        '<rect x="308" y="160" width="10" height="3" fill="#301800" opacity="0.8"/>'
        '<rect x="308" y="170" width="15" height="3" fill="#301800" opacity="0.8"/>'
    )
    # magma channels
    magma = (
        '<rect x="0" y="320" width="400" height="80" fill="url(#mg)"/>'
        '<ellipse cx="200" cy="325" rx="200" ry="15" fill="#e06000" opacity="0.5"/>'
        '<ellipse cx="200" cy="322" rx="150" ry="12" fill="#ff9020" opacity="0.4"/>'
        '<ellipse cx="200" cy="320" rx="100" ry="8" fill="#ffb040" opacity="0.3"/>'
    )
    # magma glow on surroundings (subtle reflections on pillars)
    mglow = (
        '<rect x="67" y="280" width="41" height="120" fill="#e06000" opacity="0.08"/>'
        '<rect x="292" y="280" width="41" height="120" fill="#e06000" opacity="0.08"/>'
    )
    # forge in center background
    forge = (
        '<rect x="155" y="215" width="90" height="105" fill="#180a00"/>'
        '<polygon points="155,215 200,185 245,215" fill="#140800"/>'
        '<rect x="170" y="240" width="60" height="30" fill="#300e00"/>'  # forge opening
        '<ellipse cx="200" cy="255" rx="28" ry="14" fill="#ff8010" opacity="0.7"/>'
        '<ellipse cx="200" cy="252" rx="18" ry="9" fill="#ffb040" opacity="0.8"/>'
    )
    # sparks
    sparks = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.5" fill="#ffb040" opacity="{op}"/>'
        for x,y,op in [(185,235,0.8),(200,228,0.9),(215,232,0.7),(195,225,0.85),(205,220,0.75)]
    )
    return wrap(f"<defs>{d}</defs>{bg}{walls}{ceiling}{stalactites}{pillars}{rune_marks}{arches}{forge}{sparks}{forge_glow}{magma}{mglow}{label('Dwarven Kingdom','#f0b060',0.6)}")

# ──────────────────────────────────────────────────────────────────────────────

SCENES = [
    ("town",             town),
    ("city",             city),
    ("village",          village),
    ("tavern",           tavern),
    ("dark-streets",     dark_streets),
    ("springvale",       springvale),
    ("mountains",        mountains),
    ("plains",           plains),
    ("forest",           forest),
    ("cave",             cave),
    ("ancient-grove",    ancient_grove),
    ("swamp",            swamp),
    ("graveyard",        graveyard),
    ("dungeon-entrance", dungeon_entrance),
    ("dungeon-corridor", dungeon_corridor),
    ("dungeon-lair",     dungeon_lair),
    ("dwarven-kingdom",  dwarven_kingdom),
]

for name, fn in SCENES:
    write(name, fn())

print(f"\nGenerated {len(SCENES)} scene SVGs in {OUT}/")
