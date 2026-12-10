"""Brinson Designs campaign renderer. Slides are dicts; see batch files."""
import asyncio, os, re, json, sys
from playwright.async_api import async_playwright
from PIL import Image

TEAL, ORANGE, NIGHT, CREAM = "#00aaaf", "#fc6a2a", "#1f1c1d", "#f6f4ef"
GREEN, YELLOW, RED = "#2f9e63", "#e9b949", "#d9503f"
F = "file:///home/claude/bdi-samples/node_modules/@fontsource"
L = "file:///home/claude/bdi-samples/logos"
CSS = f"""
@font-face{{font-family:P8;src:url({F}/poppins/files/poppins-latin-800-normal.woff2)}}
@font-face{{font-family:CP;src:url({F}/courier-prime/files/courier-prime-latin-400-normal.woff2)}}
@font-face{{font-family:CPB;src:url({F}/courier-prime/files/courier-prime-latin-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Poppins,sans-serif;-webkit-font-smoothing:antialiased}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden}}
.dark{{background:{NIGHT};color:{CREAM}}} .light{{background:{CREAM};color:{NIGHT}}}
.deep{{background:linear-gradient(160deg,#0f5357 0%,#0a3d40 55%,#082f32 100%);color:{CREAM}}}
.grain{{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:overlay;opacity:.22;pointer-events:none;z-index:50}}
.mast{{position:absolute;left:80px;right:80px;top:56px;display:flex;justify-content:center;padding-bottom:22px;border-bottom:2px solid currentColor}}
.mast img{{height:50px}}
.foot{{position:absolute;left:80px;right:80px;bottom:62px;display:flex;justify-content:space-between;align-items:center;padding-top:18px;border-top:2px solid rgba(128,128,128,.45);font-size:21px;letter-spacing:.17em;font-weight:500;text-transform:uppercase}}
.sw{{display:flex;gap:14px;align-items:center}}
.body{{position:absolute;left:80px;right:80px;top:168px;bottom:148px;display:flex;flex-direction:column;justify-content:center}}
.k{{font-size:23px;letter-spacing:.17em;font-weight:500;text-transform:uppercase;margin-bottom:24px}}
.dark .k{{color:{TEAL}}}
h1{{font-family:P8;letter-spacing:-.03em;line-height:1.06}}
.dark h1 em,.deep h1 em{{font-style:normal;color:{TEAL}}} .deep h1 em{{color:{CREAM};border-bottom:8px solid {ORANGE}}}
.light h1 em{{font-style:normal;border-bottom:8px solid {ORANGE}}}
.lead{{font-size:35px;line-height:1.4;margin-top:30px}}
.doc{{background:#fbfaf6;color:{NIGHT};border-radius:10px;padding:32px 40px;box-shadow:0 24px 50px rgba(0,0,0,.35);margin-top:46px}}
.light .doc{{background:#fff;box-shadow:0 14px 34px rgba(31,28,29,.12);border:1.5px solid rgba(31,28,29,.14)}}
.dh{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2.5px solid {NIGHT};padding-bottom:12px;margin-bottom:6px}}
.dh .t{{font-family:CPB;font-size:33px;letter-spacing:.07em}} .dh .m{{font-family:CP;font-size:23px}}
.tr{{display:flex;justify-content:space-between;align-items:center;gap:24px;padding:18px 0;border-bottom:2px dotted rgba(31,28,29,.35);font-family:CP;font-size:29px;line-height:1.25}}
.tr:last-child{{border-bottom:0}}
.tr span:last-child{{font-family:CPB;text-align:right}}
.tr.hi{{background:{TEAL};border-radius:6px;margin:0 -16px;padding:18px 16px;border-bottom:0;font-family:CPB}}
.call{{display:flex;gap:16px;align-items:center;font-size:24px;font-weight:500;line-height:1.3;margin:14px 0 6px}}
.call i{{flex:0 0 14px;height:14px;background:{ORANGE};border-radius:3px}}
.tot{{display:flex;justify-content:space-between;font-family:CPB;font-size:34px;border-top:2.5px solid {NIGHT};margin-top:10px;padding-top:16px}}
.box{{flex:0 0 36px;height:36px;border:3px solid {NIGHT};border-radius:6px;background:#fff}}
.ln{{display:flex;gap:28px;align-items:center;padding:26px 0;border-top:2px solid rgba(128,128,128,.45);font-size:34px;line-height:1.32}}
.ln:last-child{{border-bottom:2px solid rgba(128,128,128,.45)}}
.ln b{{font-family:CPB;font-size:32px;flex:0 0 58px}}
.lines{{margin-top:40px}}
.sc{{display:flex;gap:26px;align-items:center;padding:22px 0;font-size:32px;line-height:1.3;border-top:2px solid rgba(128,128,128,.45)}}
.sc:last-child{{border-bottom:2px solid rgba(128,128,128,.45)}}
.sc i{{flex:0 0 46px;height:46px;border-radius:8px}}
.stats{{display:grid;grid-template-columns:1fr 1fr;gap:34px 30px;margin-top:44px}}
.stats div{{border-top:2px solid rgba(246,244,239,.5);padding-top:18px}}
.stats b{{display:block;font-family:P8;font-size:84px;letter-spacing:-.03em;line-height:1}}
.stats span{{font-family:CP;font-size:26px}}
.bar{{display:flex;align-items:center;gap:22px;margin-top:20px}}
.bar .l{{flex:0 0 170px;font-size:21px;letter-spacing:.12em;font-weight:500;text-transform:uppercase;line-height:1.35}}
.bar .b{{height:88px;border-radius:8px;display:flex;align-items:center;padding:0 22px;font-family:CPB;font-size:38px;white-space:nowrap;color:{NIGHT}}}
.bar .n{{font-family:CP;font-size:27px;white-space:nowrap}}
.res{{display:flex;justify-content:space-between;align-items:flex-end;border-top:2.5px solid {NIGHT};margin-top:30px;padding-top:22px}}
.res span{{font-size:22px;letter-spacing:.13em;font-weight:500;text-transform:uppercase;line-height:1.5}}
.res b{{font-family:P8;font-size:128px;line-height:.9;letter-spacing:-.04em}}
.url{{background:{ORANGE};color:{NIGHT};border-radius:10px;padding:24px 32px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:27px;white-space:nowrap;margin-top:38px}}
.url span{{font-family:CP;font-size:23px;font-weight:400}}
.q{{font-family:P8;font-size:150px;line-height:.6;color:{TEAL};margin-bottom:10px}}
.sub{{font-family:CP;font-size:34px;line-height:1.4;margin-top:34px}}
"""
GRAIN = '<svg class="grain"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
ARROW = '<svg width="56" height="22" viewBox="0 0 56 22" fill="none"><path d="M0 11h52M43 2l10 9-10 9" stroke="currentColor" stroke-width="3"/></svg>'
CHECKS = ["Who owns the account", "Does tracking work", "Where the money went", "What a lead costs", "Where the ad sends people"]
COL = {"g": GREEN, "y": YELLOW, "r": RED, "t": TEAL, "o": ORANGE, "n": NIGHT, "c": CREAM}

def em(t): return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
def hsize(t):
    n = len(t.replace("*", ""))
    return 96 if n < 30 else 86 if n < 48 else 76 if n < 70 else 66
def doc(d):
    o = f'<div class="doc"><div class="dh"><span class="t">{d["title"]}</span><span class="m">{d.get("meta","")}</span></div>'
    for r in d.get("rows", []):
        cls = "tr hi" if len(r) > 2 and r[2] == "hi" else "tr"
        right = r[1]
        if right == "[]": right = '<div class="box"></div>'
        elif right in ("[g]", "[y]", "[r]"): right = f'<div class="box" style="background:{COL[right[1]]}"></div>'
        else: right = f"<span>{right}</span>"
        o += f'<div class="{cls}"><span>{r[0]}</span>{right}</div>'
    if d.get("bars"):
        for l, v, n, w, c in d["bars"]:
            fg = CREAM if c == "n" else NIGHT
            o += f'<div class="bar"><div class="l">{l}</div><div class="b" style="width:{w}px;background:{COL[c]};color:{fg}">{v}</div><div class="n">{n}</div></div>'
    if d.get("call"): o += f'<div class="call"><i></i>{d["call"]}</div>'
    if d.get("total"): o += f'<div class="tot"><span>{d["total"][0]}</span><span>{d["total"][1]}</span></div>'
    if d.get("res"): o += f'<div class="res"><span>{d["res"][0]}</span><b>{d["res"][1]}</b></div>'
    return o + "</div>"
def scorecard(hi=0, st=None, meta="One page"):
    rows = []
    for i, c in enumerate(CHECKS):
        r = [f"{i+1} &nbsp;{c}", f"[{st[i]}]" if st else "[]"]
        if hi == i + 1: r.append("hi")
        rows.append(r)
    return {"title": "AD ACCOUNT SCORECARD", "meta": meta, "rows": rows}
def slide(s, swipe):
    bg = s.get("bg", "dark")
    logo = "black" if bg == "light" else "white"
    b = ""
    if s.get("quote"): b += '<div class="q">&ldquo;</div>'
    if s.get("k"): b += f'<div class="k">{s["k"]}</div>'
    if s.get("h"): b += f'<h1 style="font-size:{s.get("hs", hsize(s["h"]))}px">{em(s["h"])}</h1>'
    if s.get("p"): b += f'<p class="lead">{s["p"]}</p>'
    if s.get("sub"): b += f'<p class="sub">{s["sub"]}</p>'
    if s.get("list"):
        b += '<div class="lines">' + "".join(
            f'<div class="ln">{"<div class=box></div>" if s.get("boxes") else f"<b>0{i+1}</b>"}<span>{t}</span></div>' for i, t in enumerate(s["list"])) + "</div>"
    if s.get("scale"):
        b += '<div class="lines">' + "".join(f'<div class="sc"><i style="background:{COL[c]}"></i><span>{t}</span></div>' for c, t in zip("gyr", s["scale"])) + "</div>"
    if s.get("stats"):
        b += '<div class="stats">' + "".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in s["stats"]) + "</div>"
    if s.get("doc"): b += doc(s["doc"])
    if s.get("doc2"): b += doc(s["doc2"]).replace('class="doc"', 'class="doc" style="margin-top:26px"')
    if s.get("card"): b += doc(scorecard(**s["card"]))
    if s.get("after"): b += f'<p class="lead" style="font-size:30px">{s["after"]}</p>'
    if s.get("url"): b += '<div class="url">Request your Ad Account Review<span>brinsondesigns.com/contact</span></div>'
    right = f'<span class="sw">Swipe {ARROW}</span>' if swipe else "<span>brinsondesigns.com</span>"
    return (f'<html><head><style>{CSS}</style></head><body><div class="s {bg}"><div class="mast"><img src="{L}/{logo}.png"></div>'
            f'<div class="body">{b}</div><div class="foot"><span>{s.get("foot","For home service owners")}</span>{right}</div>{GRAIN}</div></body></html>')

async def render(posts, outdir):
    """posts: {id: [slides]} ; writes outdir/id-NN.png (or id.png for single)"""
    os.makedirs(outdir, exist_ok=True)
    files, warn = [], []
    async with async_playwright() as p:
        br = await p.chromium.launch(channel="chrome")
        pg = await br.new_page(viewport={"width": 1080, "height": 1350})
        for pid, slides in posts.items():
            for i, s in enumerate(slides):
                name = f"{pid}-{i+1:02d}" if len(slides) > 1 else pid
                hp = os.path.abspath(f"{outdir}/{name}.html")
                open(hp, "w").write(slide(s, swipe=len(slides) > 1 and i < len(slides) - 1))
                await pg.goto("file://" + hp); await pg.wait_for_timeout(250)
                over = await pg.evaluate("(()=>{const b=document.querySelector('.body');let h=0;for(const c of b.children){h+=c.getBoundingClientRect().height+parseFloat(getComputedStyle(c).marginTop)};return [Math.round(h),b.clientHeight,b.scrollWidth>b.clientWidth]})()")
                if over[0] > over[1] or over[2]: warn.append((name, over))
                await pg.screenshot(path=f"{outdir}/{name}.png"); os.remove(hp)
                files.append(name)
        await br.close()
    return files, warn

def sheet(outdir, files, path, cols=8, tw=405, th=506):
    gap = 16; rows = (len(files) + cols - 1) // cols
    im = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * th + (rows + 1) * gap), "#8a8a8a")
    for i, f in enumerate(files):
        im.paste(Image.open(f"{outdir}/{f}.png").convert("RGB").resize((tw, th), Image.LANCZOS), (gap + (i % cols) * (tw + gap), gap + (i // cols) * (th + gap)))
    im.save(path, quality=88)
