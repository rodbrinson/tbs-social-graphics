from batch2 import build, cta, URL, EV, STD
M = "The math &nbsp;/&nbsp; example"; T = "Plain-English ad terms"
STATS = [["671", "clicks"], ["$117", "spent"], ["17&cent;", "about, per click"], ["6.8%", "click-through rate"]]

DAYS = [
 {"n": 8, "date": "2026-12-17", "li": True,
  "carousel": [
   {"bg": "dark", "k": "Red flags", "h": "No call tracking means *guessing* which ad made the phone ring.", "hs": 72},
   {"bg": "light", "h": "A lot of your best leads pick up the phone.", "p": "If the call is never tied back to an ad, the report never sees it."},
   {"bg": "light", "k": "What call tracking is", "h": "A phone number that reports back.", "list": ["Your ad shows a tracking phone number.", "The call forwards to your regular line.", "The report shows which ad produced the call."]},
   {"bg": "deep", "h": "Without it, good ads can look bad.", "p": "The campaign that fills your schedule can show zero leads on paper, and get turned off."},
   {"bg": "dark", "k": "Check yours", "h": "Three things to ask.", "doc": {"title": "CALL TRACKING CHECK", "meta": "Yes or no", "rows": [["Calls from ads are counted", "[]"], ["You can see which campaign produced each call", "[]"], ["The tracking number sits in your account", "[]"]]}},
   cta("Tracking is check two of five.", 2)],
  "cap_c": f"If your phone is how jobs get booked, your ad report has to count calls. Otherwise the numbers you are shown leave out the part that pays.\n\nAsk this week: are calls from ads counted, and can we see which campaign produced them?\n\nSpending $1,500 or more a month on ads? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": T, "h": "Cost per lead, in one line.", "doc": {"title": "THE FORMULA", "meta": "Example", "rows": [["Ad spend", "$3,000"], ["Real inquiries", "24"], ["Cost per lead", "$125", "hi"]]}, "after": "Real inquiries are calls, forms and messages from people who want work done."},
  "cap_g": "Cost per lead is ad spend divided by real inquiries. The word that matters is real. Wrong numbers, job seekers and sales calls do not count.\n\nIf your report shows a cost per lead, ask what was counted as a lead.",
  "text": {"bg": "dark", "k": "Check 1 of 5", "h": "Whose name is on the ad account?", "sub": "Yours, your agency's, or you are not sure."},
  "cap_t": "Check 1 of 5 in our Ad Account Review: whose name is on the ad account?\n\nYours, your agency's, or you are not sure. Which one is it for you?"},

 {"n": 9, "date": "2026-12-18", "li": True,
  "carousel": [
   {"bg": "dark", "k": M, "h": "How many leads does it take to book *one install?*", "p": "An HVAC example you can redo with your own numbers."},
   {"bg": "light", "k": "Start here", "h": "Follow last month's leads all the way through.", "hs": 68, "doc": {"title": "EXAMPLE MONTH", "meta": "HVAC", "rows": [["Leads from ads", "40"], ["Reached by phone", "30"], ["Estimates given", "18"], ["Installs booked", "6"]]}},
   {"bg": "light", "h": "Every step loses a few.", "p": "That is normal. What helps is knowing where yours drop off."},
   {"bg": "deep", "k": "The answer", "h": "About seven leads per install.", "sub": "40 leads &divide; 6 installs = 6.7"},
   {"bg": "dark", "h": "Now price the install.", "doc": {"title": "EXAMPLE COST", "meta": "Same month", "rows": [["Ad spend", "$4,800"], ["Leads", "40"], ["Cost per lead", "$120"], ["Cost per booked install", "$800", "hi"]]}},
   cta("What a lead costs is check four of five.", 4)],
  "cap_c": f"These are example numbers. The steps are what to copy: leads, reached, estimates, booked.\n\nMost reports stop at the first step. The other three live in your office, and they decide what a lead is worth to you.\n\nWant help lining the two up? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "dark", "k": "Red flag", "h": "Your ad sends people to your home page. Then what?", "hs": 70, "list": ["They searched for water heater repair.", "They landed on a page about everything you do.", "They had to hunt for the phone number.", "They went back and tapped the next company."]},
  "cap_g": "Someone who taps an ad for water heater repair wants to see water heater repair and a phone number. A home page makes them work for it.\n\nTap your own ad on your phone today and see where it takes you.",
  "text": {"bg": "deep", "k": T, "h": "Click-through rate: out of everyone who saw your ad, how many tapped it.", "hs": 62, "sub": "Example: 1,000 people saw it, 30 tapped. That is 3%."},
  "cap_t": "Click-through rate in plain English: out of everyone who saw your ad, how many tapped it.\n\nExample: 1,000 people saw it and 30 tapped. That is 3%. It tells you the ad got attention. Calls are a separate number.\n\nDo you know yours?"},

 {"n": 10, "date": "2026-12-19", "li": False,
  "carousel": [
   {"bg": "dark", "k": EV, "h": "She had $1,000 for ads. We aimed it at people who *already knew her.*", "hs": 70},
   {"bg": "light", "k": "Before", "h": "Her cold ad cost about $100 per ticket.", "p": "Cold means shown to strangers. The Master Connector's In The Room event, Atlanta, 2026."},
   {"bg": "light", "k": "The change", "h": "Warm audiences first.", "list": ["Aimed the $1,000 at warm audiences.", "Used pixel retargeting.", "Her own outreach ran alongside the ads."]},
   {"bg": "deep", "k": "The first ad", "h": "The numbers.", "stats": STATS},
   {"bg": "dark", "k": "Aug 14 to Oct 7", "h": "21 tickets to 82.", "doc": {"title": "TICKET SALES", "meta": "In The Room, 2026", "rows": [["New ticket sales", "About $11,500<br>to $14,700"]], "call": "Credit goes to the ads and her own outreach together."}},
   {"bg": "light", "k": "For a contractor", "h": "The same order applies to you.", "list": ["Past customers and open estimates first.", "Website visitors second.", "Strangers after that."]},
   cta("Where the money went is check three of five.", 3)],
  "cap_c": f"This is an event result, so use it for the approach and leave the numbers.\n\nA small budget went to people who already knew her before anyone else, and her own outreach ran the whole time.\n\nWant to see who your ads reach first? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": M, "h": "A $250 service call and a $9,000 replacement need two lead budgets.", "hs": 62, "doc": {"title": "EXAMPLE", "meta": "At 10% of the job price", "rows": [["Service call, $250", "Up to $25<br>to win the job"], ["Replacement, $9,000", "Up to $900<br>to win the job"]]}, "after": "One cost-per-lead target for both will be wrong for one of them."},
  "cap_g": "A lead for a $250 service call and a lead for a $9,000 replacement are worth very different amounts. If your ads have one target for both, one of them is priced wrong.\n\nAsk whether your campaigns are split by job type. These are example numbers.",
  "text": {"bg": "dark", "quote": True, "h": "Impressions on top and no cost per lead anywhere. That report is *telling you something.*", "hs": 66},
  "cap_t": "Impressions on top and no cost per lead anywhere. That report is telling you something.\n\nWhat is the first number on yours?"},

 {"n": 11, "date": "2026-12-20", "li": False,
  "carousel": [
   {"bg": "dark", "k": T, "h": "Retargeting for contractors: the estimate that *did not close.*", "hs": 72},
   {"bg": "light", "h": "You gave the estimate. Then it went quiet.", "p": "They are still deciding, and two other companies gave estimates too."},
   {"bg": "light", "k": "What retargeting does", "h": "Keeps your name in front of them.", "list": ["They visited your site, so the pixel knows them.", "Your ad shows up while they are deciding.", "It can show reviews, financing or your warranty."]},
   {"bg": "deep", "h": "A follow-up that runs even when nobody remembers to call.", "hs": 68},
   {"bg": "dark", "k": "Ask about yours", "h": "Three things need to be in place.", "hs": 70, "doc": {"title": "RETARGETING CHECK", "meta": "Yes or no", "rows": [["Pixel installed on every page", "[]"], ["An audience of recent visitors exists", "[]"], ["An ad is running to that audience", "[]"]]}},
   cta("Tracking is check two of five.", 2)],
  "cap_c": f"You already know the estimate that goes quiet. Retargeting keeps your company in front of that homeowner while they decide, without adding to anyone's call list.\n\nIt needs three things in place, and they are on the fifth slide.\n\nWant to know if yours are set up? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": "Check 2 of 5", "h": "Does tracking work?", "scale": ["Calls, forms and messages are all counted.", "Some of them are counted.", "Nothing is counted, or nobody knows."], "url": True},
  "cap_g": f"Check 2 of 5 in the Ad Account Review. If your ads cannot count calls, forms and messages, nobody can tell you what a lead costs.\n\nWhich color would yours be? If you spend $1,500 or more a month on ads, we will check it: {URL}",
  "text": {"bg": "deep", "k": "One question", "h": "If you paused your ads for 30 days, how would you know what you lost?", "hs": 70},
  "cap_t": "If you paused your ads for 30 days, how would you know what you lost?\n\nIf your answer is \"I would not,\" tracking is the first thing to fix."},

 {"n": 12, "date": "2026-12-21", "li": True,
  "carousel": [
   {"bg": "dark", "k": "The Ad Account Review &nbsp;/&nbsp; example", "h": "What a red scorecard looks like, and the *three fixes* that follow.", "hs": 68},
   {"bg": "dark", "k": "Example scorecard", "h": "Two red, two yellow, one green.", "hs": 70, "card": {"hi": 0, "st": "gryyr", "meta": "Example"}},
   {"bg": "light", "k": "Fix 1", "h": "Turn on call and form tracking.", "p": "Until leads are counted, every other number is a guess."},
   {"bg": "light", "k": "Fix 2", "h": "Send each ad to a page built for it.", "p": "Roof repair ads go to a roof repair page with the phone number at the top."},
   {"bg": "deep", "k": "Fix 3", "h": "Split spend and fee on the invoice.", "p": "Then cost per lead can be worked out from what the ads really cost."},
   {"bg": "dark", "h": "That is the whole call.", "p": "Fifteen minutes. One page. Three fixes, in the order we would do them. The scorecard shown here is an example."},
   {"bg": "dark", "h": "Want yours scored?", "p": STD, "url": True}],
  "cap_c": f"This scorecard is an example, built to show what the call covers. Yours will have its own colors and its own three fixes.\n\nYou leave knowing what to fix first, which is usually the hard part.\n\nFor home service companies spending $1,500 or more a month on ads: {URL}",
  "graphic": {"bg": "deep", "k": EV, "h": "The first ad, by the numbers.", "stats": STATS, "after": "Atlanta event, 2026. The ad went to people who already knew her."},
  "cap_g": "From an Atlanta event campaign, not a home service company. The first ad went to warm audiences: 671 clicks for $117, about 17 cents each, a 6.8% click-through rate.\n\nThe ads and her own outreach worked together on the ticket sales that followed.",
  "text": {"bg": "dark", "k": T, "h": "For a plumber, a conversion should be a call, a form or a message.", "hs": 68, "sub": "Ask what yours are set to count."},
  "cap_t": "\"Conversions\" on an ad report are whatever the platform was told to count. For a plumber that should be a call, a form or a message from someone who needs work done.\n\nAsk what yours are set to count."},

 {"n": 13, "date": "2026-12-22", "li": True,
  "carousel": [
   {"bg": "dark", "k": "Red flags", "h": "Home page, service page, or a page *built for the call.*", "hs": 74, "p": "Where does your ad send people?"},
   {"bg": "light", "k": "Option 1", "h": "Your home page.", "p": "Everything you do, for everyone. The visitor has to find their own way."},
   {"bg": "light", "k": "Option 2", "h": "A service page.", "p": "Better. It matches what they searched for, though it often reads like a brochure."},
   {"bg": "deep", "k": "Option 3", "h": "A page built for that ad.", "list": ["The same words as the ad.", "Phone number and form at the top.", "Reviews and service area in view."]},
   {"bg": "dark", "k": "Check yours", "h": "Open it on your phone.", "doc": {"title": "LANDING PAGE CHECK", "meta": "Yes or no", "rows": [["Matches the ad", "[]"], ["Phone number visible without scrolling", "[]"], ["Loads fast on a phone", "[]"], ["Calls and forms are tracked", "[]"]]}},
   cta("Where the ad sends people is check five of five.", 5)],
  "cap_c": f"You pay for the click either way. What the visitor sees next decides whether that click turns into a call.\n\nTap one of your own ads on your phone tonight. Count how many seconds it takes to find the number.\n\nWant the page checked? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": T, "h": "The path from ad to job.", "doc": {"title": "EXAMPLE MONTH", "meta": "Example numbers", "bars": [["Impressions", "20,000", "times shown", 420, "n"], ["Clicks", "600", "visits", 300, "c"], ["Leads", "24", "real inquiries", 190, "t"], ["Jobs", "6", "booked", 110, "o"]]}},
  "cap_g": "Four numbers, in the order they happen: shown, clicked, called, booked. Each one is smaller than the last.\n\nA report that stops at the second line leaves out the two that matter most to you. These are example numbers.",
  "text": {"bg": "deep", "k": "The Ad Account Review", "h": "15 minutes. One page. Three fixes.", "sub": "For home service companies spending $1,500 or more a month on ads."},
  "cap_t": f"The Ad Account Review is 15 minutes, one page and three fixes.\n\nIt is for home service companies spending $1,500 or more a month on ads. Request yours: {URL}"},

 {"n": 14, "date": "2026-12-23", "li": True,
  "carousel": [
   {"bg": "dark", "k": M, "h": "Your real cost per booked job, in *four lines.*"},
   {"bg": "light", "k": "Line 1", "h": "What Google and Meta charged you.", "sub": "Example: $3,600"},
   {"bg": "light", "k": "Line 2", "h": "What you paid for management.", "sub": "Example: $900"},
   {"bg": "deep", "k": "Line 3", "h": "Jobs booked from ads.", "sub": "Example: 9"},
   {"bg": "dark", "k": "Line 4", "h": "Add the first two. Divide by the third.", "hs": 66, "doc": {"title": "EXAMPLE", "meta": "One month", "rows": [["Ad spend", "$3,600"], ["Management fee", "$900"], ["Total", "$4,500"], ["Jobs booked from ads", "9"], ["Cost per booked job", "$500", "hi"]]}},
   cta("What a lead costs is check four of five.", 4)],
  "cap_c": f"Four lines. Two come from your invoices and one comes from your office. The fourth is division.\n\nIf line 3 is hard to fill in, that is the first thing to sort out. These are example numbers.\n\nWant help finding yours? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "dark", "k": "How we bill", "h": "Ad spend and management fee belong on separate lines.", "hs": 68, "doc": {"title": "HOW WE BILL", "meta": "", "rows": [["Ad spend", "Billed by Google and<br>Meta to your card"], ["Ad account", "In your name"], ["Our management fee", "Its own line"]]}},
  "cap_g": "With us, Google and Meta bill your card directly for the ads, in an account that stays in your name. Our management fee is separate and shows on its own line.\n\nThat way you always know what the ads cost and what we cost.",
  "text": {"bg": "dark", "quote": True, "h": "Good work travels by word of mouth. Ads should help it *travel,* and you should be able to see it.", "hs": 66},
  "cap_t": "Good work travels by word of mouth. Ads should help it travel, and you should be able to see it.\n\nWhat brought in your last three jobs?"},
]
if __name__ == "__main__":
    build(DAYS, "b3")
