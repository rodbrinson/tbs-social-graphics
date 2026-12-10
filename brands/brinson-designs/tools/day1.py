import asyncio, os
from playwright.async_api import async_playwright
from PIL import Image
from combined import BASE, GRAIN, ARROW, TEAL, ORANGE, NIGHT, CREAM, cover, math

DEEP = "linear-gradient(160deg,#0f5357 0%,#0a3d40 55%,#082f32 100%)"
X = BASE + f"""
.mast{{justify-content:center;position:absolute}}
.mast .tag{{position:absolute;right:0}}
.deep{{background:{DEEP};color:{CREAM}}}
.k{{font-size:22px;letter-spacing:.17em;font-weight:500;text-transform:uppercase;margin-bottom:26px}}
.body{{position:absolute;left:80px;right:80px}}
.lead{{font-size:36px;line-height:1.4;margin-top:34px}}
.ln{{display:flex;gap:30px;align-items:baseline;padding:30px 0;border-top:2px solid rgba(31,28,29,.25);font-size:36px;line-height:1.35}}
.ln b{{font-family:CPB;font-size:34px;flex:0 0 64px}}
.tr{{display:flex;justify-content:space-between;align-items:center;gap:24px;padding:22px 0;border-bottom:2px dotted rgba(31,28,29,.35);font-family:CP;font-size:30px}}
.tr span:last-child{{font-family:CPB;text-align:right}}
.box{{flex:0 0 40px;height:40px;border:3px solid {NIGHT};border-radius:6px}}
.url{{position:absolute;left:80px;right:80px;background:{ORANGE};color:{NIGHT};border-radius:10px;padding:26px 34px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:32px}}
.url span{{font-family:CP;font-size:26px;font-weight:400}}
"""
def mast(tag="", light=False):
    f_ = "black" if light else "white"
    return f'<div class="mast" style="padding-bottom:22px;top:56px"><img src="file:///home/claude/bdi-samples/logos/{f_}.png" style="height:50px"></div>'
def foot(l="For home service owners", swipe=True):
    r = f'<span class="sw">Swipe {ARROW}</span>' if swipe else '<span>brinsondesigns.com</span>'
    return f'<div class="foot"><span>{l}</span>{r}</div>'
def S(cls, inner, tag="", swipe=True):
    return f'<div class="s {cls}">{mast(tag, cls=="light")}{inner}{foot(swipe=swipe)}{GRAIN}</div>'

c1 = cover.replace('<div class="mast"><span><b>Brinson</b> Designs</span><span>Ad Account Review &nbsp;/&nbsp; Check 1 of 5</span></div>', mast())
c2 = S("light", f"""<div class="body" style="top:190px"><h1 style="font-size:84px">The invoice shows up every month. The login never did.</h1>
 <p class="lead">You get a report and a total. You have never seen the account itself.</p></div>
 <div class="doc" style="top:800px;padding:34px 44px"><div class="dh"><span class="t" style="font-size:34px">AD ACCOUNT SIGN-IN</span><span class="m">Example</span></div>
 <div class="tr"><span>Email</span><span>you@yourcompany.com</span></div>
 <div class="tr" style="border:0"><span>Result</span><span>No access to this account</span></div></div>""")
c3 = S("light", f"""<div class="body" style="top:200px"><div class="k">How it often gets set up</div><h1 style="font-size:76px;margin-bottom:50px">Three steps nobody explained.</h1>
 <div class="ln"><b>01</b><span>The agency opens the ad account under its own name.</span></div>
 <div class="ln"><b>02</b><span>Your budget runs through it for months or years.</span></div>
 <div class="ln" style="border-bottom:2px solid rgba(31,28,29,.25)"><b>03</b><span>You see a PDF. They hold the keys.</span></div></div>""")
c4 = S("deep", f"""<div class="body" style="top:300px"><h1 style="font-size:92px">If the account is in their name, the history stays with them.</h1>
 <p class="lead" style="margin-top:50px">Every campaign, every lead record, everything your budget taught the platform. Part ways and you start over.</p></div>""")
c5 = S("dark", f"""<div class="body" style="top:180px"><div class="k" style="color:{TEAL}">What ownership looks like</div><h1 style="font-size:76px">Four things that should be true.</h1></div>
 <div class="doc" style="top:520px"><div class="dh"><span class="t" style="font-size:36px">ACCOUNT ACCESS</span><span class="m">What to look for</span></div>
 <div class="tr"><span>Account name</span><span>Your business</span></div>
 <div class="tr"><span>Admin</span><span>You</span></div>
 <div class="tr"><span>Agency access</span><span>You can remove it</span></div>
 <div class="tr" style="border:0"><span>Billing</span><span>Your card, billed by<br>Google and Meta</span></div></div>""")
c6 = S("light", f"""<div class="body" style="top:200px"><div class="k">Check it in two minutes</div><h1 style="font-size:76px;margin-bottom:46px">Do this before your next invoice.</h1>
 <div class="ln" style="align-items:center"><div class="box"></div><span>Go to ads.google.com and business.facebook.com.</span></div>
 <div class="ln" style="align-items:center"><div class="box"></div><span>Sign in with your own email. Does your account open?</span></div>
 <div class="ln" style="align-items:center"><div class="box"></div><span>Find the list of people with access. Are you an admin?</span></div>
 <div class="ln" style="align-items:center;border-bottom:2px solid rgba(31,28,29,.25)"><div class="box"></div><span>Open billing. Whose card is on file?</span></div></div>""")
def chk(n, t, hi=False):
    st = f'background:{TEAL};border-radius:6px;font-family:CPB;margin:0 -16px;padding:16px' if hi else 'padding:16px 0'
    return f'<div class="tr" style="{st};border:0"><span>{n} &nbsp;{t}</span><div class="box" style="height:34px;flex-basis:34px;background:#fff"></div></div>'
c7 = S("dark", f"""<div class="body" style="top:170px"><h1 style="font-size:76px">Ownership is check one of five.</h1>
 <p class="lead" style="font-size:31px;margin-top:22px">Spending $1,500 or more a month on ads? We score all five green, yellow or red, then walk you through your top three fixes in 15 minutes.</p></div>
 <div class="doc" style="top:560px;padding:30px 44px 26px"><div class="dh"><span class="t" style="font-size:34px">AD ACCOUNT SCORECARD</span><span class="m">One page</span></div>
 {chk(1,'Who owns the account',True)}{chk(2,'Does tracking work')}{chk(3,'Where the money went')}{chk(4,'What a lead costs')}{chk(5,'Where the ad sends people')}</div>
 <div class="url" style="top:1100px">Request your Ad Account Review<span>brinsondesigns.com/contact</span></div>""", swipe=False)
g = math.replace('<div class="mast"><span><b>Brinson</b> Designs</span><span>The math &nbsp;/&nbsp; Example</span></div>', mast(light=True))
t = S("deep", f"""<div class="body" style="top:230px"><div class="k">Two numbers on your ad report</div>
 <div style="border-top:2px solid rgba(246,244,239,.5);padding:44px 0"><div style="font-family:CPB;font-size:34px;letter-spacing:.06em">COST PER CLICK</div><h1 style="font-size:66px;margin-top:14px">What a visit cost you.</h1></div>
 <div style="border-top:2px solid rgba(246,244,239,.5);border-bottom:2px solid rgba(246,244,239,.5);padding:44px 0"><div style="font-family:CPB;font-size:34px;letter-spacing:.06em">COST PER LEAD</div><h1 style="font-size:66px;margin-top:14px">What a phone call cost you.</h1></div>
 <h1 style="font-size:66px;margin-top:60px">Ask for the <span style="border-bottom:8px solid {ORANGE}">second one.</span></h1></div>""", swipe=False)

async def main():
    os.makedirs("day1", exist_ok=True)
    names = [(f"carousel-0{i+1}", h) for i,h in enumerate([c1,c2,c3,c4,c5,c6,c7])] + [("graphic", g), ("text-card", t)]
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for n, body in names:
            path = os.path.abspath(f"day1/{n}.html")
            open(path, "w").write(f"<html><head><style>{X}</style></head><body>{body}</body></html>")
            await pg.goto("file://" + path); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"day1/{n}.png")
        await b.close()
    tw, th, gap = 540, 675, 24
    cols=5; rows=2
    sheet = Image.new("RGB", (cols*tw+(cols+1)*gap, rows*th+(rows+1)*gap), "#8a8a8a")
    for i,(n,_) in enumerate(names):
        sheet.paste(Image.open(f"day1/{n}.png").convert("RGB").resize((tw,th), Image.LANCZOS), (gap+(i%cols)*(tw+gap), gap+(i//cols)*(th+gap)))
    sheet.save("day1/sheet.jpg", quality=90)
asyncio.run(main())
