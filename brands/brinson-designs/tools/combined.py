import asyncio, os
from playwright.async_api import async_playwright
from PIL import Image

TEAL, ORANGE, NIGHT, CREAM = "#00aaaf", "#fc6a2a", "#1f1c1d", "#f6f4ef"
F = "file:///home/claude/bdi-samples/node_modules/@fontsource"
BASE = f"""
@font-face{{font-family:P8;src:url({F}/poppins/files/poppins-latin-800-normal.woff2)}}
@font-face{{font-family:CP;src:url({F}/courier-prime/files/courier-prime-latin-400-normal.woff2)}}
@font-face{{font-family:CPB;src:url({F}/courier-prime/files/courier-prime-latin-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Poppins,sans-serif;-webkit-font-smoothing:antialiased}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden}}
.dark{{background:{NIGHT};color:{CREAM}}} .light{{background:{CREAM};color:{NIGHT}}}
.grain{{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:overlay;opacity:.22;pointer-events:none;z-index:50}}
.mast{{position:absolute;left:80px;right:80px;top:66px;display:flex;justify-content:space-between;padding-bottom:18px;border-bottom:2px solid currentColor;font-size:21px;letter-spacing:.17em;font-weight:500;text-transform:uppercase}}
.mast b{{font-weight:700}}
.foot{{position:absolute;left:80px;right:80px;bottom:62px;display:flex;justify-content:space-between;align-items:center;padding-top:18px;border-top:2px solid rgba(128,128,128,.45);font-size:21px;letter-spacing:.17em;font-weight:500;text-transform:uppercase}}
.sw{{display:flex;gap:14px;align-items:center}}
h1{{font-family:P8;letter-spacing:-.03em;line-height:1.04}}
.doc{{position:absolute;left:80px;right:80px;background:#fbfaf6;color:{NIGHT};border-radius:10px;padding:40px 44px;box-shadow:0 24px 50px rgba(0,0,0,.35)}}
.light .doc{{background:#fff;box-shadow:0 14px 34px rgba(31,28,29,.12);border:1.5px solid rgba(31,28,29,.14)}}
.dh{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2.5px solid {NIGHT};padding-bottom:14px}}
.dh .t{{font-family:CPB;font-size:44px;letter-spacing:.08em}}
.dh .m{{font-family:CP;font-size:24px}}
.r{{display:flex;align-items:baseline;font-family:CP;font-size:34px;padding:19px 16px;margin:0 -16px}}
.r i{{flex:1;border-bottom:2.5px dotted rgba(31,28,29,.4);margin:0 14px;transform:translateY(-7px)}}
.r.hi{{background:{TEAL};border-radius:6px;font-family:CPB}}
.r.hi i{{border-color:rgba(31,28,29,.55)}}
.call{{display:flex;gap:16px;align-items:center;font-size:25px;font-weight:500;line-height:1.3;margin:12px 0 4px}}
.call span{{flex:0 0 14px;height:14px;background:{ORANGE};border-radius:3px}}
.tot{{display:flex;justify-content:space-between;font-family:CPB;font-size:38px;border-top:2.5px solid {NIGHT};margin-top:18px;padding-top:18px}}
"""
GRAIN = '<svg class="grain"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
ARROW = '<svg width="56" height="22" viewBox="0 0 56 22" fill="none"><path d="M0 11h52M43 2l10 9-10 9" stroke="currentColor" stroke-width="3"/></svg>'
MAST = '<div class="mast"><span><b>Brinson</b> Designs</span><span>{}</span></div>'

cover = f"""<div class="s dark">
 {MAST.format('Ad Account Review &nbsp;/&nbsp; Check 1 of 5')}
 <h1 style="position:absolute;left:80px;right:80px;top:164px;font-size:92px">You pay for the ads. Do you <span style="color:{TEAL}">own</span> the ad account?</h1>
 <div class="doc" style="top:590px">
  <div class="dh"><span class="t">INVOICE</span><span class="m">Example &nbsp;|&nbsp; No. 0417</span></div>
  <div class="r" style="margin-top:10px"><span>Website hosting</span><i></i><span>$45.00</span></div>
  <div class="r"><span>Monthly report</span><i></i><span>$150.00</span></div>
  <div class="r hi"><span>Ads &amp; management</span><i></i><span>$4,000.00</span></div>
  <div class="call"><span></span>One line. How much went to ads, and how much was the fee?</div>
  <div class="tot"><span>TOTAL DUE</span><span>$4,195.00</span></div>
 </div>
 <div class="foot"><span>For home service owners</span><span class="sw">Swipe {ARROW}</span></div>
 {GRAIN}</div>"""

def bar(label, val, note, w, bg, fg):
    return (f'<div style="display:flex;align-items:center;gap:26px;margin-top:26px"><div style="flex:0 0 190px;font-size:23px;letter-spacing:.14em;font-weight:500;text-transform:uppercase">{label}</div>'
            f'<div style="flex:0 0 {w}px;height:96px;background:{bg};color:{fg};border-radius:8px;display:flex;align-items:center;padding:0 24px;font-family:CPB;font-size:40px;white-space:nowrap">{val}</div>'
            f'<div style="font-family:CP;font-size:30px;white-space:nowrap">{note}</div></div>')

math = f"""<div class="s light">
 {MAST.format('The math &nbsp;/&nbsp; Example')}
 <h1 style="position:absolute;left:80px;right:80px;top:164px;font-size:88px">$4,000 in ads. What did each job cost?</h1>
 <div class="doc" style="top:480px;padding:34px 44px 44px">
  <div class="dh"><span class="t" style="font-size:36px">JOB COST WORKSHEET</span><span class="m">Example numbers</span></div>
  {bar('Ad spend','$4,000','',640,NIGHT,CREAM)}
  {bar('Leads','40','$100 per lead',330,TEAL,NIGHT)}
  {bar('Booked jobs','6','',150,ORANGE,NIGHT)}
  <div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:2.5px solid {NIGHT};margin-top:38px;padding-top:26px">
   <div style="font-size:23px;letter-spacing:.14em;font-weight:500;text-transform:uppercase;line-height:1.5">Cost per<br>booked job</div>
   <div style="font-family:P8;font-size:150px;line-height:.9;letter-spacing:-.04em">$667</div></div>
 </div>
 <div class="foot"><span>Your real numbers are in your ad account</span><span></span></div>
 {GRAIN}</div>"""

sh = "".join(f'<line x1="0" y1="{420+i*40}" x2="640" y2="{170+i*40}" stroke="#2b2627" stroke-width="3"/><line x1="640" y1="{170+i*40}" x2="920" y2="{290+i*40}" stroke="#242021" stroke-width="3"/>' for i in range(1,10))
quote = f"""<div class="s dark">
 {MAST.format('Field notes')}
 <div style="position:absolute;left:80px;right:80px;top:150px;height:520px;border-radius:10px;overflow:hidden">
  <svg width="920" height="520" viewBox="0 0 920 520"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#123e41"/><stop offset=".55" stop-color="#0b5c5f"/><stop offset="1" stop-color="#d9652f"/></linearGradient></defs>
   <rect width="920" height="520" fill="url(#sky)"/><rect x="730" y="150" width="70" height="130" fill="#141112"/><rect x="720" y="140" width="90" height="20" fill="#141112"/>
   <polygon points="0,420 640,170 920,290 920,520 0,520" fill="#191617"/>{sh}
   <text x="24" y="500" font-family="Poppins" font-size="17" letter-spacing="2" fill="#f6f4ef" opacity=".75">STAND-IN ART. A REAL JOB SITE PHOTO GOES HERE.</text></svg></div>
 <h1 style="position:absolute;left:80px;right:80px;top:740px;font-size:74px;line-height:1.1">You would never pay a sub without a <span style="color:{TEAL};white-space:nowrap">line-item.</span> Your ad invoice deserves the same.</h1>
 <div class="foot"><span>For home service owners</span><span>brinsondesigns.com</span></div>
 {GRAIN}</div>"""

async def main():
    os.makedirs("comb", exist_ok=True)
    names = [("1-cover", cover), ("2-math-graphic", math), ("3-quote-card", quote)]
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for n, body in names:
            path = os.path.abspath(f"comb/{n}.html")
            open(path, "w").write(f"<html><head><style>{BASE}</style></head><body>{body}</body></html>")
            await pg.goto("file://" + path); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"comb/{n}.png")
        await b.close()
    tw, th, gap = 720, 900, 30
    sheet = Image.new("RGB", (3*tw+4*gap, th+2*gap), "#8a8a8a")
    for i,(n,_) in enumerate(names):
        sheet.paste(Image.open(f"comb/{n}.png").convert("RGB").resize((tw,th), Image.LANCZOS), (gap+i*(tw+gap), gap))
    sheet.save("comb/sheet.jpg", quality=90)
if __name__=="__main__":
    asyncio.run(main())
