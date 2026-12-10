from batch2 import build, cta, URL, EV, STD
M = "The math &nbsp;/&nbsp; example"; T = "Plain-English ad terms"

DAYS = [
 {"n": 15, "date": "2026-12-24", "li": True,
  "carousel": [
   {"bg": "dark", "k": T, "h": "Google ads and Meta ads do *different jobs* for a contractor.", "hs": 72},
   {"bg": "light", "k": "Google Search", "h": "They are already looking.", "p": "Someone types \"AC repair near me.\" Your ad answers a question they just asked."},
   {"bg": "light", "k": "Meta: Facebook and Instagram", "h": "They were not looking yet.", "p": "Your ad shows up while they scroll. It works by introducing you and reminding them."},
   {"bg": "deep", "h": "One catches demand. The other builds it.", "p": "A burst pipe goes to Google. A kitchen remodel someone has been thinking about for a year often starts on Meta."},
   {"bg": "dark", "k": "Rule of thumb", "h": "Which one for what.", "doc": {"title": "WHERE IT FITS", "meta": "Rule of thumb", "rows": [["Emergency repairs", "Google"], ["Planned projects", "Meta, then Google"], ["Past customers and estimates", "Meta retargeting"], ["Reviews and reminders", "Meta"]]}},
   cta("Where the money went is check three of five.", 3)],
  "cap_c": f"Google and Meta are two different tools. One answers people who are searching right now. The other reaches people before they search.\n\nIf all your budget sits in one of them, ask why. There may be a good reason, and you should hear it.\n\nWant a second opinion on the split? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "deep", "k": "December 24", "h": "Merry Christmas Eve from all of us at Brinson Designs.", "hs": 78, "p": "To every crew on call tonight: thank you.", "foot": "Atlanta, Georgia"},
  "cap_g": "Merry Christmas Eve from all of us at Brinson Designs.\n\nTo every crew on call tonight keeping the heat on and the water running: thank you. We hope the phone stays quiet and you get home early.",
  "text": {"bg": "dark", "k": "Try this today", "h": "You should be able to log in to your own ad account.", "hs": 76, "sub": "ads.google.com and business.facebook.com"},
  "cap_t": "You should be able to log in to your own ad account today. Try it before the holiday.\n\nIf you get in, look around. If you cannot, you have your first question for January."},

 {"n": 16, "date": "2026-12-25", "li": False, "g_time": "10:05",
  "graphic": {"bg": "deep", "k": "December 25", "h": "Merry Christmas.", "hs": 120, "p": "From our family to yours, and to every crew that keeps homes warm, dry and running.", "foot": "Atlanta, Georgia"},
  "cap_g": "Merry Christmas from Brinson Designs.\n\nFrom our family to yours, and to every crew that keeps homes warm, dry and running. Enjoy the day."},

 {"n": 17, "date": "2026-12-26", "li": False,
  "carousel": [
   {"bg": "dark", "k": EV, "h": "21 tickets to 82. The ads *had help.*"},
   {"bg": "light", "h": "Two things ran at the same time.", "list": ["A $1,000 Meta budget aimed at warm audiences.", "Her own outreach to people she knew."]},
   {"bg": "deep", "k": "Aug 14 to Oct 7", "h": "Ticket sales grew from 21 to 82.", "sub": "About $11,500 to $14,700 in new ticket sales."},
   {"bg": "light", "h": "The credit belongs to both.", "p": "It was an event, The Master Connector's In The Room in Atlanta, and the principle carries over to a home service company."},
   {"bg": "light", "k": "For a contractor", "h": "Your version of outreach.", "list": ["Call back the estimates that went quiet.", "Ask happy customers for a review.", "Answer every lead the same day."]},
   {"bg": "dark", "h": "Ads bring people in. Follow-up closes them.", "hs": 76, "p": "A review of your ad account tells you about the first half. The second half is yours."},
   cta("Want the first half checked?", 0)],
  "cap_c": f"This result came from an event, and from two efforts running together: a small ad budget and her own outreach. I would not credit either one alone.\n\nThe same holds for a contractor. Ads fill the top. Callbacks, reviews and fast answers do the rest.\n\nWant your ad side checked? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": T, "h": "The search terms report: what people typed before they clicked.", "hs": 62, "doc": {"title": "SEARCH TERMS", "meta": "Example", "rows": [["roof repair near me", "Keep"], ["roof leak emergency", "Keep"], ["roofing jobs hiring", "Block"], ["how to fix a roof yourself", "Block"]]}, "after": "You pay for every click on this list."},
  "cap_g": "Google keeps a list of what people typed before clicking your ad. It is called the search terms report, and it is a quick way to find wasted spend.\n\nAsk to see yours. Job seekers and do-it-yourself searches should be blocked.",
  "text": {"bg": "deep", "k": M, "h": "Closing 1 in 3 or 1 in 8 changes what a lead is worth.", "hs": 68, "sub": "Example: at $120 a lead, that is $360 or $960 per booked job."},
  "cap_t": "Example: at $120 a lead, closing 1 in 3 means $360 in ads per booked job. Closing 1 in 8 means $960.\n\nSame ads, same leads. What changes is what happens after the phone rings. Do you know your close rate on ad leads?"},

 {"n": 18, "date": "2026-12-27", "li": False,
  "carousel": [
   {"bg": "dark", "k": M, "h": "Storm season and slow season. Should your ad budget *move?*", "hs": 76},
   {"bg": "light", "h": "Your phone is busier some months than others.", "p": "Lead volume and ad costs follow the same swings."},
   {"bg": "light", "k": "Example year", "h": "Leads per $1,000 spent.", "doc": {"title": "ROOFING, EXAMPLE", "meta": "Leads per $1,000", "rows": [["Spring storm months", "14"], ["Summer", "9"], ["Late fall", "6"], ["Winter", "5"]]}},
   {"bg": "deep", "h": "A flat monthly budget overpays in slow months and runs short in busy ones.", "hs": 64},
   {"bg": "dark", "k": "What to ask", "h": "Three questions.", "doc": {"title": "SEASON CHECK", "meta": "Yes or no", "rows": [["The budget changes by season", "[]"], ["Last year's best months are known", "[]"], ["Slow months have a different goal", "[]"]]}},
   cta("Where the money went is check three of five.", 3)],
  "cap_c": f"Most home service companies have a busy season and a slow one. If the ad budget is the same every month, it is probably off in both.\n\nYour account history already shows which months paid off. Ask to see spend and leads by month for last year.\n\nWant help reading it? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "dark", "k": "Red flag", "h": "You get a report, but no login.", "p": "A report shows what someone chose to show you.", "doc": {"title": "WHAT A LOGIN SHOWS", "meta": "", "rows": [["Every campaign", "Yes"], ["What Google and Meta charged", "Yes"], ["Search terms", "Yes"], ["Who has access", "Yes"]]}},
  "cap_g": "A monthly report is a summary someone else wrote. Your own login shows the whole account: every campaign, every charge, every person with access.\n\nYou are entitled to both. Ask for the login.",
  "text": {"bg": "dark", "k": T, "h": "Forms, calls and messages. Count all three.", "sub": "A lead is a lead, however it arrives."},
  "cap_t": "Leads come in three ways: forms, calls and messages. Count all three.\n\nIf your report only counts forms, it may be missing a lot of what a home service business gets. Which ones does yours count?"},

 {"n": 19, "date": "2026-12-28", "li": True,
  "carousel": [
   {"bg": "dark", "k": "The Ad Account Review", "h": "Check 4: what does a lead *cost you?*", "p": "How we find the real number."},
   {"bg": "light", "k": "Step 1", "h": "Start with what the platforms charged.", "p": "Google and Meta spend, taken from the account itself."},
   {"bg": "light", "k": "Step 2", "h": "Count real inquiries only.", "list": ["Calls from people who want work done.", "Forms with a real request.", "Messages that ask for a quote."]},
   {"bg": "deep", "k": "Step 3", "h": "Divide. Then compare it to a job.", "sub": "Example: $3,000 &divide; 24 inquiries = $125 a lead"},
   {"bg": "light", "k": "How it gets scored", "h": "Green, yellow or red.", "scale": ["You know cost per lead and per booked job.", "You know cost per lead only.", "You see clicks and impressions only."]},
   cta("What a lead costs is check four of five.", 4)],
  "cap_c": f"Cost per lead sounds simple until you ask what was counted. We take spend from the account itself and count only real inquiries.\n\nThat can move the number, sometimes by a lot.\n\nFor home service companies spending $1,500 or more a month on ads. Request an Ad Account Review: {URL}",
  "graphic": {"bg": "deep", "k": EV, "h": "$1,000 budget. Warm audiences first.", "hs": 78, "doc": {"title": "IN THE ROOM", "meta": "Atlanta, 2026", "rows": [["Budget", "$1,000 on Meta"], ["Aimed at", "Warm audiences, with<br>pixel retargeting"], ["Aug 14", "21 tickets"], ["Oct 7", "82 tickets"]], "call": "The ads and her own outreach did this together."}},
  "cap_g": "An event campaign from 2026, so treat it as an approach. Your numbers will differ.\n\n$1,000 on Meta went to warm audiences first, with pixel retargeting. Tickets went from 21 to 82 between Aug 14 and Oct 7, with her own outreach running alongside.",
  "text": {"bg": "dark", "k": "One question for your agency", "h": "What did Google and Meta charge us last month?", "hs": 76, "sub": "One number for each, apart from any fee."},
  "cap_t": "One question for whoever runs your ads: what did Google and Meta charge us last month?\n\nYou want one number for each platform, apart from any management fee. How fast can you get it?"},

 {"n": 20, "date": "2026-12-29", "li": True,
  "carousel": [
   {"bg": "dark", "k": T, "h": "Return on ad spend, worked through *one gutter job.*", "hs": 76},
   {"bg": "light", "k": "The idea", "h": "Dollars back for every dollar in.", "p": "It is usually written as a ratio, like 4 to 1."},
   {"bg": "light", "k": "Example month", "h": "A gutter company.", "doc": {"title": "EXAMPLE", "meta": "One month", "rows": [["Ad spend", "$2,000"], ["Jobs booked from ads", "5"], ["Average job", "$1,800"], ["Revenue from ads", "$9,000", "hi"]]}},
   {"bg": "deep", "k": "The answer", "h": "4.5 to 1.", "sub": "$9,000 &divide; $2,000 = 4.5"},
   {"bg": "light", "k": "Example, continued", "h": "Now read it next to your margin.", "p": "If those jobs leave 40% after labor and materials, $9,000 in revenue is $3,600. The ads cost $2,000."},
   cta("What a lead costs is check four of five.", 4)],
  "cap_c": f"Return on ad spend counts revenue. Your bank account counts what is left after labor and materials.\n\nA 4.5 to 1 return can be great or thin depending on your margin, so always read the two together. These are example numbers.\n\nWant yours worked out? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "light", "k": M, "h": "Break-even cost per lead on a $15,000 siding job.", "hs": 66, "doc": {"title": "EXAMPLE", "meta": "Siding", "rows": [["Job price", "$15,000"], ["Gross profit at 30%", "$4,500"], ["Close rate", "1 in 5"], ["Break-even cost per lead", "$900", "hi"]]}, "after": "Above $900 a lead, the job loses money on ads alone. You will want to be well below it."},
  "cap_g": "Break-even is the most a lead can cost before the job stops paying for its own advertising. It is a ceiling, and a good target sits well under it.\n\nRun this with your own job price, margin and close rate. These are example numbers.",
  "text": {"bg": "deep", "k": "The Ad Account Review", "h": "Who it is for.", "sub": "Home service companies spending $1,500 or more a month on ads, with no clear answer on what it bought."},
  "cap_t": f"Who the Ad Account Review is for: home service companies spending $1,500 or more a month on ads, with no clear answer on what it bought.\n\nIf that is you, request yours: {URL}"},

 {"n": 21, "date": "2026-12-30", "li": True,
  "carousel": [
   {"bg": "dark", "k": "Red flags", "h": "Tried ads and got nothing? Rule out *three setup problems* first.", "hs": 70},
   {"bg": "light", "k": "Problem 1", "h": "Nothing was being counted.", "p": "With no tracking, good months and bad months look the same."},
   {"bg": "light", "k": "Problem 2", "h": "The ad went to the wrong page.", "p": "A click that lands on a home page has to work hard to become a call."},
   {"bg": "deep", "k": "Problem 3", "h": "The ads ran in the wrong places.", "p": "Wrong towns, wrong search terms, or people who were never going to hire a contractor."},
   {"bg": "dark", "k": "Before you write ads off", "h": "Check the setup.", "doc": {"title": "SETUP CHECK", "meta": "Yes or no", "rows": [["Calls and forms were tracked", "[]"], ["Each ad had its own page", "[]"], ["Service area and search terms were checked", "[]"]]}},
   cta("Want the setup checked?", 0)],
  "cap_c": f"Plenty of owners have tried ads once and walked away. Sometimes ads were the wrong fit. Other times the setup was never right, so nobody could tell.\n\nIf you still have access to that old account, the answers are in it.\n\nWant someone to look? Request an Ad Account Review: {URL}",
  "graphic": {"bg": "dark", "k": T, "h": "Are your ads showing in towns you do not serve?", "hs": 70, "doc": {"title": "LOCATION REPORT", "meta": "Example", "rows": [["Marietta", "In service area"], ["Roswell", "In service area"], ["Macon", "About 85 miles away"], ["Chattanooga", "Another state"]]}, "after": "A click from outside your area is paid for and cannot become a job."},
  "cap_g": "Google and Meta both report where your ads were shown. If towns you do not serve are on that list, you are paying for clicks that cannot become jobs.\n\nAsk for the location report. It takes two minutes to read.",
  "text": {"bg": "dark", "quote": True, "h": "Your crew measures twice. Your ad account *should too.*", "hs": 84},
  "cap_t": "Your crew measures twice. Your ad account should too.\n\nWhat is one number about your ads you wish you had?"},
]
if __name__ == "__main__":
    build(DAYS, "b4")
