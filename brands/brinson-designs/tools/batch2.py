import asyncio, json, os, sys
from PIL import Image
import engine as E

URL = "https://brinsondesigns.com/contact/?need=paid"
STD = "Spending $1,500 or more a month on ads? We score all five green, yellow or red, then walk you through your top three fixes in 15 minutes."
def cta(h, hi): return {"bg": "dark", "h": h, "hs": 62, "after": None, "p": STD, "card": {"hi": hi}, "url": True}
EV = "Proof &nbsp;/&nbsp; an event campaign"

DAYS = [
 {"n": 2, "date": "2026-12-11", "li": True,
  "carousel": [
   {"bg": "dark", "k": "Plain-English ad terms", "h": "The pixel, explained with a *yard sign.*",
    "doc": {"title": "AD TERM", "meta": "Plain English", "rows": [["Term", "Pixel"], ["Lives on", "Your website"], ["Job", "Remembers who visited"]]}},
   {"bg": "light", "h": "You put a sign in the yard after every job.", "p": "Neighbors see it for weeks. Some of them call months later because they remembered your name."},
   {"bg": "light", "k": "What a pixel is", "h": "The same idea, on your website.", "list": ["It is a small piece of code from Meta or Google.", "It notes that someone visited, and which page.", "It lets your ads reach those same people again."]},
   {"bg": "deep", "h": "Without it, every ad starts with strangers.", "p": "You pay to introduce yourself again and again. The people who already looked at your roofing page never hear from you twice."},
   {"bg": "dark", "k": "Check yours", "h": "Three things to ask.", "doc": {"title": "PIXEL CHECK", "meta": "Yes or no", "rows": [["Installed on every page", "[]"], ["Counts form fills and call clicks", "[]"], ["Sits in your account, in your name", "[]"]]}},
   cta("Tracking is check two of five.", 2)],
  "cap_c": f"A yard sign works because the neighbors remember who did the roof next door. A pixel does that job online. It keeps track of who stopped by so your ads can follow up.\n\nAsk whoever runs your ads this week: is the pixel on every page, and does it sit in our account?\n\nSpending $1,500 or more a month on ads? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": "Red flag", "h": "One invoice line that reads *ads and management.*", "hs": 70,
    "doc": {"title": "AS BILLED", "meta": "Example", "rows": [["Ads &amp; management", "$4,000.00", "hi"]], "call": "How much reached Google and Meta?"},
    "doc2": {"title": "AS IT SHOULD READ", "meta": "Example", "rows": [["Ad spend (paid to Google and Meta)", "$3,200.00"], ["Management fee", "$800.00"]]}},
  "cap_g": "One number for ads and management together tells you nothing about what reached Google or Meta. Ask for the two amounts separately.\n\nHere is how we handle it: Google and Meta bill your card directly, in your account, and our fee sits on its own line.",
  "text": {"bg": "deep", "k": "One question", "h": "What is one booked job worth to you?", "hs": 80, "sub": "And what did it cost you to get it?"},
  "cap_t": "What is one booked job worth to you? You probably know that number cold.\n\nWhat did it cost to get that job? That one is harder, and it tells you whether your ads are earning their keep.\n\nDo you know yours?"},

 {"n": 3, "date": "2026-12-12", "li": False,
  "carousel": [
   {"bg": "dark", "k": "The math &nbsp;/&nbsp; example", "h": "What can you afford to pay for a *lead?*", "p": "Work it backward from one roof."},
   {"bg": "light", "k": "Step 1", "h": "Start with what one job leaves you.", "doc": {"title": "EXAMPLE JOB", "meta": "Roof replacement", "rows": [["Job price", "$12,000"], ["Gross profit at 35%", "$4,200"]]}},
   {"bg": "light", "k": "Step 2", "h": "Decide what you will spend to win it.", "doc": {"title": "EXAMPLE BUDGET", "meta": "Per booked job", "rows": [["Gross profit", "$4,200"], ["Share for marketing", "20%"], ["Budget per booked job", "$840", "hi"]]}},
   {"bg": "deep", "k": "Step 3", "h": "Count how many leads it takes to book one.", "p": "If one in four leads books, each lead can cost up to $210.", "sub": "$840 &divide; 4 leads = $210 per lead"},
   {"bg": "dark", "h": "That is your ceiling.", "doc": {"title": "LEAD MATH", "meta": "Example", "rows": [["Job price", "$12,000"], ["Gross profit", "$4,200"], ["Budget per booked job", "$840"], ["Close rate", "1 in 4"], ["Most you can pay per lead", "$210", "hi"]]}},
   cta("What a lead costs is check four of five.", 4)],
  "cap_c": f"Every number in this one is an example. Swap in your own job price, your own margin and your own close rate.\n\nOnce you know your ceiling, you can look at a $90 lead or a $300 lead and know right away whether it works for you.\n\nWant help finding your real cost per lead? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "dark", "k": "Plain-English ad terms", "h": "Retargeting: the follow-up call your ads make for you.", "hs": 68,
    "list": ["A homeowner looks at your gutter page and leaves.", "Your pixel remembers the visit.", "Your ad shows up for them again that week.", "They call when they are ready."]},
  "cap_g": "You already follow up on estimates that go quiet. Retargeting does the same for people who visited your website and left without calling.\n\nIt only works if the pixel is installed and the audience is set up. Worth asking about.",
  "text": {"bg": "dark", "quote": True, "h": "If your agency left tomorrow, would your ad account *leave with them?*", "hs": 78},
  "cap_t": "If your agency left tomorrow, would your ad account leave with them?\n\nIt is a yes or no question. If you are not sure, find out this week."},

 {"n": 4, "date": "2026-12-13", "li": False,
  "carousel": [
   {"bg": "dark", "k": EV, "h": "*671 clicks* for $117. Here is where we pointed the budget.", "hs": 76, "p": "An Atlanta event in 2026. It was not a home service business, and the approach still carries over."},
   {"bg": "light", "h": "She had $1,000 for ads and an event to fill.", "p": "The Master Connector's In The Room event. Her earlier cold ad had cost about $100 per ticket."},
   {"bg": "light", "k": "What we changed", "h": "Start with people who already know you.", "hs": 72, "list": ["Aimed the ads at warm audiences.", "Used the pixel to retarget people who had visited.", "Kept the budget at $1,000."]},
   {"bg": "deep", "k": "The first ad", "h": "The numbers.", "stats": [["671", "clicks"], ["$117", "spent"], ["17&cent;", "about, per click"], ["6.8%", "click-through rate"]]},
   {"bg": "dark", "k": "Aug 14 to Oct 7", "h": "Ticket sales grew.", "doc": {"title": "TICKET SALES", "meta": "In The Room, 2026", "rows": [["Aug 14", "21 tickets"], ["Oct 7", "82 tickets"], ["New ticket sales", "About $11,500<br>to $14,700"]], "call": "Credit goes to the ads and her own outreach together."}},
   {"bg": "light", "k": "For a contractor", "h": "Your warm audience already exists.", "hs": 72, "list": ["Past customers.", "Estimates that never closed.", "People who visited your website."]},
   cta("Where the money went is check three of five.", 3)],
  "cap_c": f"This was an event, so the numbers will not match a roofing or HVAC company one for one. The approach carries over: the first dollars went to people who already knew her, and her own outreach ran alongside the ads the whole time.\n\nPast customers, open estimates and website visitors are your warm audience.\n\nWant to see where your budget is pointed? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": "The Ad Account Review", "h": "Five checks. Green, yellow or red.", "hs": 78, "card": {"hi": 0}, "after": "One page. Your top three fixes. A 15-minute call."},
  "cap_g": f"This is the whole review. Five checks, each scored green, yellow or red, on one page. Then a 15-minute call on your top three fixes.\n\nIt is for home service companies spending $1,500 or more a month on ads. Request yours: {URL}",
  "text": {"bg": "deep", "k": "Plain-English ad terms", "h": "Return on ad spend: the dollars that came back for every dollar you put in.", "hs": 64, "sub": "Example: $4,000 in ads, $20,000 in booked jobs. That is 5 to 1."},
  "cap_t": "Return on ad spend in one sentence: the dollars that came back for every dollar you put in.\n\nExample: $4,000 in ads and $20,000 in booked jobs is 5 to 1. It counts revenue, so read it next to your margins.\n\nHas anyone shown you this number for your business?"},

 {"n": 5, "date": "2026-12-14", "li": True,
  "carousel": [
   {"bg": "dark", "k": "The Ad Account Review", "h": "*Five checks,* one page, 15 minutes.", "p": "For home service companies spending $1,500 or more a month on ads."},
   {"bg": "light", "k": "Check 1", "h": "Who owns the account?", "scale": ["In your name, and you are an admin.", "In your name, but only the agency can get in.", "The agency owns it."]},
   {"bg": "light", "k": "Check 2", "h": "Does tracking work?", "scale": ["Calls, forms and messages are all counted.", "Some of them are counted.", "Nothing is counted, or nobody knows."]},
   {"bg": "deep", "k": "Check 3", "h": "Where did the money go?", "scale": ["Spend by campaign, with the fee on its own line.", "Monthly totals only.", "One number for everything."]},
   {"bg": "light", "k": "Check 4", "h": "What does a lead cost?", "scale": ["You know cost per lead and per booked job.", "You know cost per lead only.", "You see clicks and impressions only."]},
   {"bg": "light", "k": "Check 5", "h": "Where does the ad send people?", "scale": ["A page built for that ad and that call.", "A general service page.", "Your home page."]},
   {"bg": "dark", "k": "What you get", "h": "A one-page scorecard.", "card": {"hi": 0, "st": "grryy", "meta": "Example"}, "after": "Plus your top three fixes, walked through on a 15-minute call."},
   {"bg": "dark", "h": "Request yours.", "p": "We look, we score, and we show you what we found. What you do next is your call.", "url": True}],
  "cap_c": f"Here is exactly what we look at and how each check gets scored. Nothing hidden.\n\nIt takes a 15-minute call to walk through, and you leave knowing your top three fixes.\n\nFor home service companies spending $1,500 or more a month on ads. Request yours: {URL}",
  "graphic": {"bg": "light", "k": "The math &nbsp;/&nbsp; example", "h": "$85 a lead one month. $235 the next. Same budget.", "hs": 70,
    "doc": {"title": "COST PER LEAD", "meta": "Example numbers", "rows": [["Ad spend, both months", "$4,000"]], "bars": [["Month one", "$85", "47 leads", 210, "t"], ["Month two", "$235", "17 leads", 520, "o"]]}, "after": "Would your report have told you why?"},
  "cap_g": "Same budget, very different month. Swings like this happen when the season, the offer or the landing page changes.\n\nThe question for your report: did anyone tell you it happened, and why? These are example numbers. Yours are in your ad account.",
  "text": {"bg": "dark", "quote": True, "h": "\"Leads are up\" is *half a report.*", "hs": 92, "sub": "How many called? How many booked?"},
  "cap_t": "\"Leads are up\" is half a report.\n\nHow many of them called? How many booked? Ask for all three numbers next month and see what comes back."},

 {"n": 6, "date": "2026-12-15", "li": True,
  "carousel": [
   {"bg": "dark", "k": "Red flags", "h": "Four questions to ask your ad agency *this week.*", "p": "Fair questions. A good partner will be glad you asked."},
   {"bg": "light", "k": "Question 1", "h": "Whose name is the ad account in?", "p": "What you want to hear: yours, with you listed as an admin."},
   {"bg": "light", "k": "Question 2", "h": "What did Google and Meta charge us last month?", "p": "What you want to hear: the exact amount, apart from the management fee."},
   {"bg": "deep", "k": "Question 3", "h": "How many calls and forms came from ads?", "p": "What you want to hear: a count of real inquiries, with call tracking behind it."},
   {"bg": "light", "k": "Question 4", "h": "Where do people land when they click?", "p": "What you want to hear: a page built for that ad. Ask for the link and open it on your phone."},
   {"bg": "dark", "h": "Keep score.", "doc": {"title": "FOUR QUESTIONS", "meta": "Clear answer?", "rows": [["Whose name is on the account", "[]"], ["What the platforms charged", "[]"], ["Calls and forms from ads", "[]"], ["Where the click lands", "[]"]]}},
   cta("Want a second set of eyes?", 0)],
  "cap_c": f"These are fair questions, and a good partner will be glad you asked them.\n\nAll you want is four clear answers. How quickly they arrive tells you a lot.\n\nIf the answers come back fuzzy and you spend $1,500 or more a month on ads, request an Ad Account Review: {URL}",
  "graphic": {"bg": "dark", "k": EV, "h": "21 tickets to 82.", "doc": {"title": "TICKETS SOLD", "meta": "In The Room, Atlanta, 2026", "bars": [["Aug 14", "21", "", 150, "c"], ["Oct 7", "82", "", 560, "t"]], "call": "The ads and her own outreach did this together."}, "after": "$1,000 Meta budget, aimed at warm audiences first."},
  "cap_g": "An Atlanta event, not a home service company, so take the approach and leave the numbers. A $1,000 Meta budget went to warm audiences first. Ticket sales grew from 21 to 82 between Aug 14 and Oct 7.\n\nThe ads and her own outreach did that together.",
  "text": {"bg": "deep", "k": "The math &nbsp;/&nbsp; example", "h": "A $12,000 roof. A $180 lead.", "sub": "If one in four leads books, that job cost $720 in ads to win."},
  "cap_t": "Example: a $12,000 roof and a $180 lead. If one in four of those leads books, that job cost $720 in ads to win.\n\nWhether that is a good deal depends on your margin. Do you know the number for your last job?"},

 {"n": 7, "date": "2026-12-16", "li": True,
  "carousel": [
   {"bg": "dark", "k": "Plain-English ad terms", "h": "Five terms on your ad report, *translated.*", "p": "For contractors who would rather be on a job site."},
   {"bg": "light", "k": "Impressions", "h": "How many times your ad was shown.", "p": "Good for knowing your reach. Nobody has called yet."},
   {"bg": "light", "k": "Clicks", "h": "How many times someone tapped the ad.", "p": "That is a visit to your page. Still no phone call."},
   {"bg": "deep", "k": "Cost per click", "h": "What each visit cost you.", "sub": "Example: $600 spent, 200 clicks, $3 a click."},
   {"bg": "light", "k": "Conversions", "h": "The actions the platform was told to count.", "p": "They should be calls, forms and messages. Ask what yours are set to."},
   {"bg": "light", "k": "Cost per lead", "h": "What each real inquiry cost you.", "sub": "Example: $600 spent, 8 inquiries, $75 a lead."},
   {"bg": "dark", "h": "Read them in this order.", "doc": {"title": "YOUR REPORT", "meta": "Top to bottom", "rows": [["Cost per lead", "First", "hi"], ["Conversions", "Second"], ["Cost per click", "Third"], ["Clicks", "Fourth"], ["Impressions", "Last"]]}},
   cta("What a lead costs is check four of five.", 4)],
  "cap_c": f"Ad reports are written in a language most owners never asked to learn. These five terms cover most of it.\n\nStart your next report with cost per lead and work down to impressions.\n\nWant someone to read yours with you? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "deep", "k": "The Ad Account Review", "h": "Is this your company?", "doc": {"title": "WHO IT IS FOR", "meta": "", "rows": [["Business", "Home services"], ["Monthly ad spend", "$1,500 or more"], ["Platforms", "Google, Meta or both"], ["Time needed", "15 minutes"]]}, "url": True},
  "cap_g": f"If this sounds like your company, the review is built for you. One page, five checks, 15 minutes.\n\nRequest yours: {URL}",
  "text": {"bg": "dark", "quote": True, "h": "You would never pay a sub without a *line-item.* Your ad invoice deserves the same.", "hs": 72},
  "cap_t": "You would never pay a sub without a line-item. Your ad invoice deserves the same.\n\nWhen did you last see yours broken out?"},
]

REPO = "/home/claude/tbs-social-graphics/brands/brinson-designs/2026-12"
RAW = "https://raw.githubusercontent.com/rodbrinson/tbs-social-graphics/bdi-home-service-ads/brands/brinson-designs/2026-12"

def build(days, tag, REPO=REPO, RAW=RAW):
    posts = {}
    for d in days:
        p = f"d{d['n']:02d}"
        if d.get("carousel"): posts[f"{p}-carousel"] = d["carousel"]
        if d.get("graphic"): posts[f"{p}-graphic"] = [d["graphic"]]
        if d.get("text"): posts[f"{p}-text"] = [d["text"]]
    out = f"/home/claude/bdi-samples/out-{tag}"
    files, warn = asyncio.run(E.render(posts, out))
    for f in files: Image.open(f"{out}/{f}.png").convert("RGB").save(f"{REPO}/{f}.jpg", quality=88)
    half = len(files) // 2 + 1
    E.sheet(out, files[:half], f"/home/claude/bdi-samples/sheet-{tag}-a.jpg"); E.sheet(out, files[half:], f"/home/claude/bdi-samples/sheet-{tag}-b.jpg")
    pay = []
    def P(d, t, nets, text, media):
        info = {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": "", "hasNotReadNotes": False, "shortener": False, "text": text,
                "media": [f"{RAW}/{m}.jpg" for m in media], "mediaAltText": [], "providers": [{"network": n} for n in nets],
                "publicationDate": {"dateTime": f"{d['date']}T{t}:00", "timezone": "America/New_York"}}
        if "instagram" in nets: info["instagramData"] = {"type": "POST", "isAiGenerated": False}
        if "facebook" in nets: info["facebookData"] = {"type": "POST"}
        if "threads" in nets: info["threadsData"] = {"allowedCountryCodes": []}
        if "linkedin" in nets: info["linkedinData"] = {"type": "post", "previewIncluded": True, "publishImagesAsPDF": False}
        if "threads" in nets: assert len(text) <= 500, (d["n"], t, len(text))
        pay.append({"date": f"{d['date']}T{t}:00-05:00", "info": json.dumps(info, ensure_ascii=False)})
    for d in days:
        p = f"d{d['n']:02d}"; car = [f"{p}-carousel-{i+1:02d}" for i in range(len(d.get("carousel", [])))]
        if d.get("text"): P(d, "10:05", ["instagram", "facebook", "threads"], d["cap_t"], [f"{p}-text"])
        if d.get("li") and car: P(d, "11:05", ["linkedin"], d["cap_c"], car)
        if car: P(d, "12:05", ["instagram", "facebook", "threads"], d["cap_c"], car)
        if d.get("graphic"): P(d, d.get("g_time", "19:05"), ["instagram", "facebook", "threads"], d["cap_g"], [f"{p}-graphic"])
    json.dump(pay, open(f"/home/claude/bdi-samples/payloads-{tag}.json", "w"), ensure_ascii=False, indent=0)
    alltext = json.dumps(days, ensure_ascii=False)
    assert "—" not in alltext and "–" not in alltext
    print(len(files), "images;", len(pay), "payloads; warnings:", warn)

if __name__ == "__main__":
    build(DAYS, "b2")
