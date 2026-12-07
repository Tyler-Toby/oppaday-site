import sys, os, re, html, json, hashlib, datetime, shutil
sys.path.insert(0, "/home/claude/oppaday-site"); sys.path.insert(0, "/home/claude/oppaday-site/tools")
from make_graphic import render as square
from make_preview import render as preview
REPO="/home/claude/oppaday-site"; RAW="https://raw.githubusercontent.com/Tyler-Toby/oppaday-site/linkedin-images/"
SP=chr(0x2800); HASH="#ColdEmail #OutboundSales #B2BSales"
T=open(f"{REPO}/tools/article_template.html").read()
OG='<meta content="Oppaday" property="og:site_name"/>'
CAT="Sales Leadership"; TS="sales-leadership"
e=lambda s: html.escape(s, quote=True)
def slugify(s): return re.sub(r"-+","-",re.sub(r"[^a-z0-9]+","-",s.lower())).strip("-")
def P(*xs): return "".join(f"<p>{x}</p>" for x in xs)
def UL(*xs): return "<ul>"+"".join(f"<li>{x}</li>" for x in xs)+"</ul>"
def OL(*xs): return "<ol>"+"".join(f"<li>{x}</li>" for x in xs)+"</ol>"
FR='<p><a href="/fractional/">{}</a></p>'
A=[]
A.append(dict(slug="fractional-vp-sales-with-sales-engine", title="A Fractional VP of Sales Who Brings the Sales Engine",
 desc="Most fractional sales leaders bring experience. The useful ones also bring a way to fill the pipeline.",
 intro=["When a growing B2B company decides it needs a sales leader, the usual plan is to hire a full-time VP of Sales. The search starts, the interviews stack up, and the pipeline waits.",
  "A fractional VP of Sales is a faster option: an experienced leader who works with your company part time, on a month-to-month basis. But many fractional leaders arrive with only half of what the role needs. They bring judgment, coaching and process. They do not bring a working way to create new conversations with buyers.",
  "That gap matters more than it looks."],
 sections=[("Leadership without pipeline is a slow start", P("A new sales leader, full time or fractional, usually spends the first months learning the team, reviewing deals and writing a plan. All useful. But if the pipeline is thin, the plan has nothing to run on. Reps keep working the same accounts, the forecast stays soft, and the leader ends up managing a shortage instead of fixing it.",
   "The question an owner should ask isn’t only “Can this person lead the team?” It’s also “Where will the next 20 conversations come from, and when?”")),
  ("What bringing the engine means", P("At Oppaday, the fractional VP of Sales role comes with our outbound system already built. That means two jobs run at the same time:","<strong>Leadership</strong>")
   +UL("A sales plan: target accounts, territories and priorities","Coaching for the reps you already have","Weekly pipeline reviews and a forecast the owner can trust","Reporting to the owner or board","Help hiring a full-time leader later, if that’s the goal")
   +P("<strong>The outbound engine</strong>")+UL("Contact lists built around your ideal buyers","Email scripts written for your offer","Sending infrastructure and email automation","Campaign launch, then ongoing testing and tuning","Account support so nothing stalls")
   +P("The leadership side decides who to go after and how the team should sell. The engine side starts those conversations right away. Each one makes the other better: the plan tells the engine who to target, and the engine’s replies show the plan what’s working.")),
  ("Why it builds pipeline from week one", P("Outbound doesn’t need to wait for a new hire to settle in. Once the target buyer is clear, the lists, scripts and sending setup can go live in the first weeks. The reps get new conversations to work while the leader is still tightening the process around them.","That’s the difference between a leader who studies the pipeline and one who adds to it.")),
  ("Who this fits", P("This model fits B2B companies with roughly 10 to 200 employees that are:")+UL("Hiring, or about to hire, a VP or Director of Sales","Relying on the founder to close most deals","Seeing referrals slow down with no outbound process to replace them","Running a few reps with no one coaching them day to day")),
  ("How it starts", P("We begin with a 20-minute call about your team, your pipeline and what the hire was meant to fix. From there, a fixed 30-day sales diagnostic and launch sets the plan and starts the outbound engine. After that it runs month to month, a few days a week, with no long contract.","If you’re about to spend a quarter searching for a sales leader, it’s worth asking what that quarter could look like with leadership and pipeline already in motion.")+FR.format("See how the fractional VP of Sales works →"))],
 g=("A sales leader who brings the pipeline", "Fractional VP of Sales + outbound engine.", "Leadership and new conversations from week one."),
 post=["Most fractional sales leaders bring experience.","The useful ones also bring a way to fill the pipeline.",
  "When a company hires a VP of Sales, the first months usually go to learning the team, reviewing deals and writing a plan. All useful. But if the pipeline is thin, the plan has nothing to run on.",
  "So I'm doing it differently. As a fractional VP of Sales, I bring Oppaday's outbound engine with me:",
  "• Leadership: the sales plan, rep coaching, pipeline reviews, a forecast you can trust\n• The engine: contact lists, email scripts, sending setup and campaigns, live in the first weeks",
  "The plan tells the engine who to target. The replies show the plan what's working.",
  "Leadership and new conversations from week one, not after a quarter of searching.",
  "I wrote up how it works:","A Fractional VP of Sales Who Brings the Sales Engine","https://oppaday.com/fractional-vp-sales-with-sales-engine/",
  "Owners: where will your next 20 sales conversations come from?"]))
A.append(dict(slug="fractional-vp-sales-first-30-days", title="The First 30 Days With a Fractional VP of Sales",
 desc="What a fractional sales leader should do in month one, and why pipeline work shouldn’t wait for month two.",
 intro=["The first month with a new sales leader sets the tone. Too often it’s spent entirely on discovery: meetings, deal reviews, a plan deck. By day 30 the company understands its problems better but has no more pipeline than when it started.",
  "We run the first 30 days as a diagnostic and a launch at the same time. Here’s how it breaks down."],
 sections=[("Week 1: Learn the team and the numbers", UL("Meet each rep and review their open deals","Look at where the last 12 months of revenue actually came from","Check the CRM: what’s tracked, what’s missing, what’s stale","Agree on the ideal buyer: industry, company size, location and the titles that own the problem")+P("The ideal-buyer work matters most. It’s the input for everything else, including the outbound engine.")),
  ("Week 2: Build the outbound foundation", UL("Build the first contact lists from the ideal-buyer definition","Verify every email address before it’s used","Set up or check the sending domains and inboxes","Write the first email scripts in the company’s voice")+P("While this happens, the leadership work continues: one-on-ones with reps and a first pass at the sales process.")),
  ("Week 3: Launch and coach", UL("Launch the first outbound campaigns at a careful volume","Set up how replies get routed to reps","Start a weekly pipeline review","Coach reps on the first conversations the campaigns produce")+P("This is where the two halves connect. The reps aren’t waiting for leads; they’re working new conversations with a leader in the room.")),
  ("Week 4: Read the results and set the plan", UL("Review replies, bounces and meetings booked","Adjust targeting and scripts based on what buyers responded to","Write the sales plan for the next 90 days: targets, territories, activity, forecast","Report back to the owner with what was found and what comes next")),
  ("What the owner has at day 30", UL("A clear picture of the team, the process and the pipeline","Outbound campaigns already running, with early results to learn from","A 90-day plan built on real buyer responses, not guesses","A decision point: continue month to month, adjust the focus, or use what was learned to hire a full-time leader")
   +P("A month is short. It’s long enough to learn a lot and start a lot, as long as pipeline work starts in week two, not after the plan is approved.")+FR.format("Read how the fractional VP of Sales role works →"))],
 g=("The first 30 days with a fractional VP of Sales", "Diagnose the team. Launch outbound.", "Pipeline work starts in week two."),
 post=["The first month with a new sales leader usually goes to discovery: meetings, deal reviews, a plan deck.","By day 30 the company understands its problems better. But the pipeline hasn't grown.",
  "When I step in as a fractional VP of Sales, the first 30 days are a diagnostic and a launch at the same time:",
  "Week 1: learn the team, the numbers and the ideal buyer\nWeek 2: build lists, verify emails, set up sending, write scripts\nWeek 3: launch campaigns and coach reps on the first conversations\nWeek 4: read the results and write the 90-day plan",
  "By day 30 the owner has a clear picture, campaigns already running, and a plan built on real buyer responses.",
  "The full breakdown:","The First 30 Days With a Fractional VP of Sales","https://oppaday.com/fractional-vp-sales-first-30-days/",
  "What should a new sales leader have done by day 30?"]))
TABLE=('<table><thead><tr><th></th><th>Full-time VP of Sales</th><th>Fractional VP of Sales with an outbound engine</th></tr></thead><tbody>'
 '<tr><td>Time to start</td><td>Often a quarter or more of searching, then ramp-up</td><td>Weeks, starting with a 30-day diagnostic and launch</td></tr>'
 '<tr><td>Commitment</td><td>Salary, benefits, often equity and a recruiter fee</td><td>Month to month, no long contract</td></tr>'
 '<tr><td>Time spent</td><td>Full time</td><td>A few days a week</td></tr>'
 '<tr><td>New pipeline</td><td>Depends on what the leader builds after joining</td><td>Outbound campaigns launch in the first weeks</td></tr>'
 '<tr><td>Best when</td><td>The process works and needs a long-term owner</td><td>The process, the pipeline or both need building first</td></tr></tbody></table>')
A.append(dict(slug="full-time-vs-fractional-vp-sales", title="Full-Time VP of Sales or a Fractional Leader With an Engine?",
 desc="An honest look at when each option makes sense for a growing B2B company.",
 intro=["A full-time VP of Sales is the right answer for many companies. It isn’t always the right first step. The choice usually comes down to three things: how soon you need pipeline, how much you can commit, and whether a sales process already exists for the leader to run."],
 sections=[("How the two options compare", TABLE),
  ("When a full-time hire makes more sense", UL("You already have a steady flow of qualified opportunities","The team is large enough to need a leader every day","You want someone fully embedded for years, with equity to match")),
  ("When a fractional leader with an engine makes more sense", UL("Pipeline is the main problem, not management","The founder is still the company’s best closer and needs to step back","Referrals have slowed and there’s no outbound process","You’re not yet sure what the full-time role should look like")),
  ("It doesn’t have to be either-or", P("Many companies use a fractional leader first and hire full time later. The fractional period builds the sales plan and a working outbound process, and it shows what the permanent role actually needs. The full-time hire then joins a team with pipeline already moving, instead of starting from zero.","That’s often the lower-risk path: get pipeline and leadership now, and make the big hire with better information.")+FR.format("Compare the options for your company →"))],
 g=("Full-time VP of Sales or fractional with an engine?", "Time to pipeline. Commitment. Fit.", "When each option makes sense."),
 post=["A full-time VP of Sales is the right answer for a lot of companies.","It isn't always the right first step.",
  "The choice usually comes down to three questions:",
  "1. How soon do you need pipeline?\n2. How much can you commit right now?\n3. Is there a sales process for a new leader to run?",
  "If the process works and just needs an owner, hire full time.","If pipeline is the problem, the founder is still closing most deals, or referrals have slowed, a fractional leader who brings an outbound engine can start building now.",
  "It doesn't have to be either-or. Go fractional first, then make the full-time hire with pipeline already moving.",
  "I compared the two side by side:","Full-Time VP of Sales or a Fractional Leader With an Engine?","https://oppaday.com/full-time-vs-fractional-vp-sales/",
  "Which would you choose for a 30-person company?"]))
A.append(dict(slug="signs-you-need-a-sales-leader", title="Five Signs You Need a Sales Leader, Not Another Rep",
 desc="When adding reps won’t fix the number, the gap is usually leadership and pipeline.",
 intro=["When sales stalls, the first instinct is to hire another rep. Sometimes that works. Often the real gap is above the reps."],
 sections=[("Five signs", OL("<strong>The founder still closes most deals.</strong> Growth is capped by one person’s calendar.","<strong>Reps are busy, but the pipeline isn’t growing.</strong> They’re working the same accounts instead of opening new ones.","<strong>No one can give a forecast you trust.</strong> Deals slip and surprise you every month.","<strong>Referrals have slowed, and there’s no outbound plan.</strong> New conversations depend on luck.","<strong>New reps take months to produce.</strong> There’s no process, script or coaching to ramp them faster.")
   +P("If three or more sound familiar, another rep will probably inherit the same problems.","A fractional VP of Sales can lead the team and, with an outbound engine, start new buyer conversations in the first weeks.")
   +'<p><a href="/fractional-vp-sales-with-sales-engine/">Read: A Fractional VP of Sales Who Brings the Sales Engine →</a></p>')],
 g=("Five signs you need a sales leader, not another rep", "When more reps won't fix the number,", "the gap is leadership and pipeline."),
 post=["When sales stalls, the first instinct is to hire another rep.","Often the real gap is above the reps.",
  "Five signs you need a sales leader instead:",
  "1. The founder still closes most deals\n2. Reps are busy, but the pipeline isn't growing\n3. No one can give a forecast you trust\n4. Referrals have slowed and there's no outbound plan\n5. New reps take months to produce",
  "If three or more sound familiar, another rep will probably inherit the same problems.",
  "The short version:","Five Signs You Need a Sales Leader, Not Another Rep","https://oppaday.com/signs-you-need-a-sales-leader/",
  "Which of these shows up most in growing companies you know?"]))
DATES=["2026-12-08","2027-01-05","2027-01-12","2027-01-19"]
out="/home/claude/fractional/site"; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
def card(a, mins): return (f'<a class="article-item" data-category="{e(CAT)}" href="/{a["slug"]}/index.html"><span class="category">{e(CAT)}</span><h3>{e(a["title"])}</h3><p>{e(a["desc"])}</p><div class="card-meta"><span>{mins} min read</span><span>Read article ↗</span></div></a>')
mins_of={}
for a in A:
    body="".join(f"<p>{e(p)}</p>" for p in a["intro"]); toc=""
    for h,c in a["sections"]:
        sid=slugify(h); body+=f'<h2 id="{sid}">{e(h)}</h2>'+c; toc+=f'<a href="#{sid}">{e(h)}</a>'
    a["body"],a["toc"]=body,toc
    words=len(re.sub(r"<[^>]+>"," ",body).split()); mins_of[a["slug"]]=max(1,-(-words//200)); a["words"]=words
for i,a in enumerate(A):
    url=f"{RAW}previews/{a['slug']}-preview.jpg"
    rel="".join(card(b, mins_of[b["slug"]]) for b in A if b is not a)
    rep={"{{TITLE}}":e(a["title"]),"{{DESC}}":e(a["desc"]),"{{SLUG}}":a["slug"],"{{CATEGORY}}":e(CAT),"{{CATEGORY_LOWER}}":e(CAT.lower()),"{{TOPIC_SLUG}}":TS,
         "{{DATE_ISO}}":"2026-12-07","{{DATE_LONG}}":"December 7, 2026","{{READ_MIN}}":str(mins_of[a["slug"]]),"{{BODY}}":a["body"],"{{TOC}}":a["toc"],"{{RELATED}}":rel}
    t=T
    for k,v in rep.items(): t=t.replace(k,v)
    og=(f'<meta content="{url}" property="og:image"/><meta content="image/jpeg" property="og:image:type"/><meta content="1200" property="og:image:width"/><meta content="627" property="og:image:height"/><meta content="{e(a["title"])}" property="og:image:alt"/><meta content="{url}" name="twitter:image"/>')
    t=t.replace(OG,OG+og,1).replace('<meta content="summary" name="twitter:card"/>','<meta content="summary_large_image" name="twitter:card"/>')
    assert "{{" not in t
    os.makedirs(f"{out}/{a['slug']}"); open(f"{out}/{a['slug']}/index.html","w").write(t)
    preview(f"{REPO}/previews/{a['slug']}-preview.jpg", a["title"], a["desc"])
    a["card"]=card(a, mins_of[a["slug"]])
json.dump([{k:a[k] for k in ("slug","title","desc","g","post","card","words")}|{"date":d,"mins":mins_of[a["slug"]]} for a,d in zip(A,DATES)], open("/home/claude/fractional/articles.json","w"), indent=1, ensure_ascii=False)
for a in A: print(a["slug"], a["words"], mins_of[a["slug"]])
