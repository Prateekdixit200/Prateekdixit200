#!/usr/bin/env python3
"""Generate the profile README and light/dark SVGs using only Python stdlib."""
from pathlib import Path
from html import escape
import json
import sys
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"assets"
DATA=json.loads((ROOT/"profile.json").read_text(encoding="utf-8"))
STATS=json.loads((ROOT/"profile_stats.json").read_text(encoding="utf-8"))
SOCIALS=[
    ("portfolio", "Portfolio", DATA["portfolio"], "window", "mint"),
    ("linkedin", "LinkedIn", DATA["linkedin"], "network", "blue"),
    ("leetcode", "LeetCode", DATA["leetcode"], "code", "amber"),
    ("repositories", "Repositories", f'https://github.com/{DATA["username"]}?tab=repositories', "branch", "mint")
]
THEMES={
 "dark":dict(bg="#0B141B",panel="#111F28",line="#2A414B",ink="#EFF8F4",muted="#A9BFC2",faint="#799297",mint="#84E0BC",blue="#8FC7FF",amber="#F1C67A",chip="#182C33"),
 "light":dict(bg="#F5FAF8",panel="#FFFFFF",line="#C4D9D4",ink="#122B30",muted="#405C61",faint="#4E6B70",mint="#087A59",blue="#205FA2",amber="#9A5908",chip="#E7F2EF")
}
SANS="system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif"
MONO="ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"

def t(x,y,s,c,size=16,weight=400,mono=False,anchor="start",spacing=None):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"'+(f' letter-spacing="{spacing}"' if spacing else '')+f'>{escape(str(s))}</text>'

def rect(x,y,w,h,fill,stroke="none",r=12,sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def line(x1,y1,x2,y2,stroke,sw=1,dash=None):
    return f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'

def circ(x,y,r,fill,stroke="none"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}"/>'

def svg(w,h,body,desc,animated=False):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(desc,quote=True)}">
<title>{escape(desc)}</title>
<style>
@keyframes dash {{to {{stroke-dashoffset:-36}}}}
@keyframes breathe {{0%,100%{{opacity:.5}}50%{{opacity:1}}}}
@keyframes ring {{0%{{transform:scale(.75);opacity:.65}}85%,100%{{transform:scale(2.1);opacity:0}}}}
@keyframes packet {{0%{{transform:translateY(0);opacity:0}}12%{{opacity:1}}86%{{opacity:1}}100%{{transform:translateY(76px);opacity:0}}}}
@keyframes stage {{0%,23%,100%{{stroke-opacity:0}}9%,15%{{stroke-opacity:.8}}}}
@keyframes sweep {{0%{{transform:translateX(0);opacity:0}}10%{{opacity:.85}}85%{{opacity:.85}}100%{{transform:translateX(690px);opacity:0}}}}
@keyframes float {{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-2px)}}}}
@keyframes arrow {{0%,72%,100%{{transform:translate(0,0)}}84%{{transform:translate(2px,-2px)}}}}
@keyframes bars {{0%,100%{{opacity:.25;transform:scaleY(.55)}}50%{{opacity:.95;transform:scaleY(1)}}}}
@keyframes blink {{0%,45%,100%{{opacity:.85}}55%,90%{{opacity:.15}}}}
.flow{{animation:dash 3s linear infinite}}
.pulse{{animation:breathe 3s ease-in-out infinite}}
.status-ring{{transform-box:fill-box;transform-origin:center;animation:ring 2.8s ease-out infinite}}
.packet{{animation:packet 4.8s linear infinite}}
.stage{{animation:stage 4.8s ease-in-out infinite}}
.sweep{{animation:sweep 6s linear infinite}}
.icon-motion{{animation:float 3.4s ease-in-out infinite}}
.arrow-motion{{animation:arrow 4.6s ease-in-out infinite}}
.bar-motion{{transform-box:fill-box;transform-origin:center bottom;animation:bars 2.3s ease-in-out infinite}}
.cursor{{animation:blink 1.8s steps(2,end) infinite}}
@media(prefers-reduced-motion:reduce){{.flow,.pulse,.status-ring,.packet,.stage,.sweep,.icon-motion,.arrow-motion,.bar-motion,.cursor{{animation:none!important}} .status-ring,.packet,.sweep{{opacity:0!important}}}}
</style>
{body}
</svg>'''

def icon(kind,x,y,c):
    # All icons are original line drawings, embedded directly (no external resources).
    p={
      "chart":'<path d="M5 28V6M5 28h27M10 23l7-9 7 4 9-12"/><circle cx="17" cy="14" r="2"/><circle cx="24" cy="18" r="2"/><circle cx="33" cy="6" r="2"/>',
      "api":'<path d="M13 8L4 18l9 10M25 8l9 10-9 10M22 5L16 31"/>',
      "feed":'<path d="M6 8h24M6 18h24M6 28h24"/><circle cx="9" cy="8" r="3" fill="currentColor"/><circle cx="18" cy="18" r="3" fill="currentColor"/><circle cx="27" cy="28" r="3" fill="currentColor"/>',
      "agent":'<circle cx="18" cy="18" r="7"/><path d="M18 11V4M18 32v-7M11 18H4M32 18h-7"/><circle cx="18" cy="4" r="2"/><circle cx="18" cy="32" r="2"/><circle cx="4" cy="18" r="2"/><circle cx="32" cy="18" r="2"/>',
      "flow":'<rect x="3" y="4" width="12" height="11" rx="2"/><rect x="22" y="21" width="12" height="11" rx="2"/><path d="M9 15v12h13M18 23l4 4-4 4"/>',
      "ticket":'<path d="M4 9h28v7a3 3 0 000 6v7H4v-7a3 3 0 000-6zM13 10v18" stroke-dasharray="0"/><path d="M22 14v10M17 19h10"/>'
    }[kind]
    return f'<g transform="translate({x} {y})" color="{c}" stroke="{c}" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><g class="icon-motion">{p}</g></g>'

def hero(p):
    w,h=860,306
    b=rect(1,1,858,304,p["bg"],p["line"],19,1.5)
    # Deliberately off-center console layout: large identity plus data lineage panel.
    b+=rect(20,20,820,42,p["panel"],p["line"],8)
    b+=f'<circle class="status-ring" cx="40" cy="41" r="5" fill="none" stroke="{p["mint"]}" stroke-width="1.4" opacity=".25"/>'
    b+=circ(40,41,4,p["mint"])+t(54,45,"PRATEEK.OS",p["ink"],13,700,True,spacing="1.3")
    b+=t(818,45,"PORTFOLIO / PROFILE",p["muted"],12,500,True,"end")
    b+=t(30,99,DATA["location"].upper(),p["mint"],13,600,True,spacing="1.4")
    b+=t(28,158,DATA["name"],p["ink"],55,760)
    b+=t(30,193,DATA["headline"],p["blue"],19,600)
    for i,s in enumerate(DATA["summary"]): b+=t(30,224+i*23,s,p["muted"],17)
    b+=line(30,268,830,268,p["line"])
    b+=f'<path class="sweep" d="M30 268h110" fill="none" stroke="{p["mint"]}" stroke-width="1.8" stroke-linecap="round" opacity="0"/>' 
    b+=t(30,291,"DATA IN  /  INSIGHT OUT",p["mint"],11,700,True,spacing=".8")
    b+=t(830,291,"PYTHON + SQL + SYSTEMS",p["muted"],11,600,True,"end")
    # A conceptual diagram, not a claim of live telemetry.
    b+=rect(540,80,290,172,p["panel"],p["line"],12)
    b+=t(558,102,"WORKFLOW",p["faint"],10,600,True,spacing="1.5")
    stages=[(117,"INGEST","01"),(155,"PROCESS","02"),(193,"SERVE","03")]
    b+='<path class="flow" d="M573 126V220" stroke="'+p["mint"]+'" stroke-width="2" stroke-dasharray="3 6" fill="none"/>'
    for i,(y,lab,num) in enumerate(stages):
        b+=rect(589,y,223,30,p["chip"],p["line"],6)
        b+=f'<rect class="stage" style="animation-delay:{i*1.55}s" x="589" y="{y}" width="223" height="30" rx="6" fill="none" stroke="{p["mint"]}" stroke-width="1.5" stroke-opacity="0"/>'
        b+=f'<circle class="pulse" style="animation-delay:{i*.45}s" cx="573" cy="{y+15}" r="5" fill="{p["mint"]}"/>' 
        b+=t(600,y+20,lab,p["ink"],12,600,True)
        b+=t(800,y+20,num,p["faint"],11,500,True,"end")
    b+=f'<circle class="packet" cx="573" cy="132" r="3.5" fill="{p["ink"]}" stroke="{p["mint"]}" stroke-width="1.2" opacity="0"/>'
    return svg(w,h,b,DATA["name"]+" | "+DATA["headline"]+" | "+" ".join(DATA["summary"]),True)

def project_card(proj,p):
    w,h=420,180
    a=p[proj["accent"]]
    b=rect(1,1,w-2,h-2,p["panel"],p["line"],13,1.3)
    b+=rect(14,13,5,35,a,r=2)
    b+=f'<rect class="pulse" x="14" y="13" width="5" height="35" rx="2" fill="{p["ink"]}" opacity=".5"/>' 
    b+=t(30,26,proj["category"],a,10,700,True,spacing="1")
    b+=t(30,53,proj["title"],p["ink"],21,700)
    b+=icon(proj["icon"],365,13,a)
    for i,s in enumerate(proj["lines"]):b+=t(19,83+i*20,s,p["muted"],14)
    b+=line(18,130,402,130,p["line"])
    b+=t(19,153,proj["stack"],p["muted"],10.3,600,True)
    b+=f'<path class="arrow-motion" d="M389 156l12 -12M389 144h12v12" fill="none" stroke="{a}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(w,h,b,proj["title"]+". "+" ".join(proj["lines"])+" Tools: "+proj["stack"])

def stack(p):
    w,h=860,277
    b=rect(1,1,w-2,h-2,p["bg"],p["line"],15,1.3)
    # Labeled bands instead of copying the reference's badge grid.
    for i,g in enumerate(DATA["skills"]):
        y=15+i*50
        a=p[["mint","blue","amber","mint","blue"][i]]
        b+=rect(16,y,828,46,p["panel"],p["line"],7)
        b+=rect(26,y+10,4,26,a,r=2)
        b+=t(42,y+28,g["title"],a,11.5,700,True,spacing=".6")
        x=230
        for s in g["items"]:
            cw=19+max(len(s)*7.15,30)
            b+=rect(x,y+10,cw,26,p["chip"],r=5)
            b+=t(x+cw/2,y+27,s,p["ink"],12,550,anchor="middle")
            x+=cw+7
        for j,bh in enumerate((7,14,21,14,7)):
            b+=f'<rect class="bar-motion" style="animation-delay:{(i*.27+j*.13):.2f}s" x="{797+j*7}" y="{y+33-bh}" width="3" height="{bh}" rx="1.5" fill="{a}" opacity=".65"/>'
    return svg(w,h,b,"Skills: "+"; ".join(g["title"]+": "+", ".join(g["items"]) for g in DATA["skills"]))


def social_button(label,kind,accent,p):
    w,h=207,48
    a=p[accent]
    b=rect(1,1,w-2,h-2,p["panel"],p["line"],9,1.3)
    b+=rect(10,10,29,28,p["chip"],r=6)
    glyphs={
        "window": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01M7 13l3 2-3 2M13 17h4"/>',
        "network": '<circle cx="12" cy="5" r="2.4"/><circle cx="5" cy="18" r="2.4"/><circle cx="19" cy="18" r="2.4"/><path d="M10.5 7l-4 8.5m7-8.5l4 8.5M7.5 18h9"/>',
        "code": '<path d="M9 5l-6 7 6 7m6-14l6 7-6 7m-2-16l-2 18"/>',
        "branch": '<circle cx="6" cy="5" r="2.2"/><circle cx="6" cy="19" r="2.2"/><circle cx="18" cy="5" r="2.2"/><path d="M6 7v10M18 7v2c0 5-12 1-12 6"/>',
    }
    b+=f'<g transform="translate(12.5 12)" stroke="{a}" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{glyphs[kind]}</g>'
    b+=t(49,30,label,p["ink"],15,650)
    b+=f'<path class="arrow-motion" d="M183 29l10 -10m-10 0h10v10" fill="none" stroke="{a}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(w,h,b,label)


def fmt(v):
    return "—" if v is None else f"{v:,}"


def stats_card(p):
    w,h=860,279
    b=rect(1,1,w-2,h-2,p["bg"],p["line"],14,1.3)
    b+=circ(25,21,3.5,p["mint"])+t(37,25,"PUBLIC GITHUB METRICS",p["mint"],11,700,True,spacing=".7")
    stamp="AWAITING FIRST SYNC" if STATS.get("status","").startswith("Awaiting") else f'AS OF {STATS["updated"]} UTC'
    b+=t(839,25,stamp,p["faint"],10.5,500,True,"end")
    metrics=[("PUBLIC REPOSITORIES","public_repos","mint"),("STARS RECEIVED","stars","amber"),("FOLLOWERS","followers","blue"),("CONTRIBUTIONS · 12 MO","contributions","mint")]
    for i,(label,key,accent) in enumerate(metrics):
        x=16+i*208
        a=p[accent]
        b+=rect(x,40,202,80,p["panel"],p["line"],8)
        b+=rect(x+10,50,3,59,a,r=1.5)
        b+=t(x+21,63,label,a,10.5,700,True)
        b+=t(x+21,102,fmt(STATS.get(key)),p["ink"],30,750)
    b+=rect(16,132,402,130,p["panel"],p["line"],8)
    b+=t(30,154,"CONTRIBUTION BREAKDOWN · 12 MO",p["mint"],10.5,700,True,spacing=".3")
    for i,(label,key) in enumerate([("Commit contributions","commits"),("Pull requests","pull_requests"),("Issues","issues")]):
        y=180+i*26
        b+=t(30,y,label,p["muted"],13,500)
        b+=t(400,y,fmt(STATS.get(key)),p["ink"],15,700,anchor="end")
        if i<2: b+=line(30,y+8,400,y+8,p["line"])
    b+=rect(430,132,414,130,p["panel"],p["line"],8)
    b+=t(444,154,"PRIMARY LANGUAGES · PUBLIC SOURCE REPOS",p["blue"],10,700,True)
    langs=STATS.get("languages") or []
    if not langs:
        b+=t(444,189,"Awaiting language data",p["muted"],13,500)
    else:
        shown=langs[:3]
        if len(langs)>3:
            shown=shown+[{"name":"Other","count":sum(l["count"] for l in langs[3:])}]
        total=sum(l["count"] for l in langs)
        for i,entry in enumerate(shown):
            y=174+i*23
            a=p[["mint","blue","amber","faint"][i]]
            name=entry["name"] if len(entry["name"])<19 else entry["name"][:17]+"…"
            b+=t(444,y+9,name,p["ink"],12,550)
            b+=rect(596,y,181,10,p["chip"],r=3)
            b+=rect(596,y,max(2,181*entry["count"]/total),10,a,r=3)
            b+=t(829,y+9,str(entry["count"]),p["muted"],11.5,600,True,"end")
    desc="Public GitHub metrics: "+", ".join(label+": "+fmt(STATS.get(key)) for label,key,_ in metrics)
    return svg(w,h,b,desc)


def footer(p):
    w,h=860,120
    b=rect(1,1,w-2,h-2,p["panel"],p["line"],14,1.3)
    b+=t(28,36,"Let’s connect.",p["ink"],25,700)
    b+=t(28,63,"Explore my work, case studies and ways to get in touch.",p["muted"],15)
    b+=t(28,91,"PRATEEK.OS",p["mint"],12,700,True,spacing="1.2")
    b+=f'<rect class="cursor" x="121" y="81" width="6" height="11" rx="1" fill="{p["mint"]}"/>' 
    b+=rect(690,29,143,61,p["chip"],p["line"],9)
    b+=t(705,55,"VISIT",p["mint"],11,700,True)
    b+=t(705,74,"PORTFOLIO",p["ink"],12,600,True)
    b+=f'<path class="arrow-motion" d="M799 70l17 -17M800 53h16v16" fill="none" stroke="{p["mint"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(w,h,b,"Let's connect. Visit Prateek OS portfolio.")

def picture(slug,alt,width="100%"):
    return f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{slug}-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="assets/{slug}-light.svg" /><img alt="{escape(alt,quote=True)}" src="assets/{slug}-light.svg" width="{width}" /></picture>'

def readme():
    base=f'https://github.com/{DATA["username"]}'
    parts=[f'<div align="center">\n{picture("hero",DATA["name"]+" — "+DATA["headline"])}\n</div>\n\n<div align="center">\n']
    for slug,label,url,kind,accent in SOCIALS:
        parts.append(f'<a href="{url}">{picture("link-"+slug,label,"24%")}</a>\n')
    parts.append('</div>\n\n<div align="center">\n')
    parts.append(f'<img src="https://komarev.com/ghpvc/?username={DATA["username"]}&amp;label=PROFILE+VIEWS&amp;color=087a59&amp;style=flat-square" alt="Profile views (approximate view counter)" height="26" />\n')
    parts.append('</div>\n\n')
    parts.append('## Selected projects\n\nA few practical builds across data analytics, applications and AI workflows.\n\n')
    for i in range(0,len(DATA["projects"]),2):
        parts.append('<div align="center">\n')
        for pr in DATA["projects"][i:i+2]:
            alt=pr["title"]+". "+" ".join(pr["lines"])
            parts.append(f'<a href="{base}/{pr["repo"]}">{picture(pr["slug"],alt,"49%")}</a>\n')
        parts.append('</div>\n\n')
    parts.append('## Technical toolkit\n\n'+picture("stack","; ".join(g["title"]+": "+", ".join(g["items"]) for g in DATA["skills"]))+'\n\n')
    parts.append('## GitHub stats\n\n'+picture("stats","GitHub public repository, star, follower, contribution and language statistics")+'\n\n')
    parts.append('<sub>Public GitHub metrics refresh daily. The language breakdown counts primary languages by non-fork public repository; a dash means data is unavailable.</sub>\n\n')
    parts.append('## Professional background\n\n')
    for org,desc in DATA["experience"]:parts.append(f'- **{org}** — {desc}.\n')
    parts.append('\n<a href="'+DATA["portfolio"]+'">'+picture("footer","Explore my portfolio and get in touch.")+'</a>\n\n')
    return ''.join(parts)

def main():
    OUT.mkdir(exist_ok=True)
    for name,p in THEMES.items():
        if "--stats-only" in sys.argv:
            assets={"stats":stats_card(p)}
        else:
            assets={"hero":hero(p),"stack":stack(p),"footer":footer(p),"stats":stats_card(p)}
            assets.update({pr["slug"]:project_card(pr,p) for pr in DATA["projects"]})
            assets.update({"link-"+slug:social_button(label,kind,accent,p)
                           for slug,label,url,kind,accent in SOCIALS})
        for stem,content in assets.items():
            ET.fromstring(content)
            (OUT/f"{stem}-{name}.svg").write_text(content+"\n",encoding="utf-8")
    if "--stats-only" not in sys.argv:
        (ROOT/"README.md").write_text(readme(),encoding="utf-8")
    print(f"Generated {len(list(OUT.glob('*.svg')))} SVGs and README.md")

if __name__=="__main__":main()
