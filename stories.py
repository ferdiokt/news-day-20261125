"""Ledger for the 25 November 2026 page: one source of truth for entry.png and SOURCES.md.

kind: lead (3), card (12) or brief. utc: hour of day in UTC (float) when a report gives a
time, else None. time: what the reports say, in local time. Every story has 2+ outlets.
"""

DATE_DAY = "Wednesday"
DATE_LINE = "25 November 2026"
DEK = "US tariff plan targets 14 economies; Houthis claim Saudi refinery strike; Cairo fire kills 31"

REGIONS = ["Americas", "Europe", "Middle East", "Africa", "Asia-Pacific"]
TAGS = ["REPORTED", "CLAIM", "FORECAST"]
FIELDS = ["conflict", "politics", "diplomacy", "economy", "markets", "disaster", "science", "law",
          "society", "sport", "health", "tech"]

STORIES = [
    # ------------------------------------------------------------------ leads
    dict(kind="lead", scene="tariff", region="Americas", place="Washington, US", field="economy",
         tag="FORECAST", time="Wednesday (EST); proposals published by the US Trade Representative", utc=None,
         lon=-77.0, lat=38.9,
         head="US proposes new tariffs on 14 trade partners",
         fact="Plan: up to 20% on some Chinese goods, 15% on the EU and up to 25% on India, over 'excess capacity'.",
         urls=["https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ustr-makes-determinations-and-proposes-actions-14-section-301-investigations-relating-structural",
               "https://www.aljazeera.com/news/2026/11/25/trump-announces-new-trade-tariffs-which-countries-will-they-target",
               "https://www.dw.com/en/us-plans-new-tariffs-on-eu-china-and-12-others/a-80050872",
               "https://globaltradealert.org/blog/section-301-excess-capacity-proposals-overview"]),
    dict(kind="lead", scene="refinery", region="Middle East", place="Ras Tanura, Saudi Arabia", field="conflict",
         tag="CLAIM", time="Wednesday (AST); time of attack not reported", utc=None,
         lon=50.1, lat=26.6,
         head="Houthis say they hit Saudi Arabia's largest refinery",
         fact="Satellite images show smoke; the Saudi-led coalition says it downed four drones. Brent rose 3.5%.",
         urls=["https://www.nbcnews.com/world/saudi-arabia/yemen-houthi-rebels-attack-saudi-arabia-largest-oil-refinery-rcna611319",
               "https://www.thenationalnews.com/news/gulf/2026/11/25/yemens-houthis-say-they-attacked-saudi-arabias-ras-tanura-refinery/",
               "https://www.dw.com/en/houthis-claim-attacks-on-saudi-refinery-financial-district/a-80043632",
               "https://www.nationthailand.com/news/world/40073934"]),
    dict(kind="lead", scene="fire", region="Africa", place="Giza, Egypt", field="disaster",
         tag="REPORTED", time="Wednesday (EET); time of crash not reported", utc=None,
         lon=31.2, lat=30.0,
         head="Tanker fire on Cairo's Ring Road kills 31",
         fact="The tanker crash set cars ablaze in Giza's Waraq district; the health ministry says 21 were injured.",
         urls=["https://apnews.com/article/cairo-highway-fire-ring-road-89e4cd3d3d53016c9c35440b57c5ea1e",
               "https://www.dw.com/en/egypt-at-least-31-dead-after-fuel-truck-overturns-on-highway/a-80055175",
               "https://edition.cnn.com/2026/11/25/middleeast/cairo-egypt-tanker-fire-latam-intl",
               "https://www.aa.com.tr/en/middle-east/31-killed-21-injured-in-fuel-tanker-fire-in-giza-egypt/4137884"]),
    # ------------------------------------------------------------------ cards
    dict(kind="card", region="Europe", place="Ukraine", field="conflict", tag="REPORTED",
         time="overnight into Wednesday (EET)", utc=None, lon=30.5, lat=50.4,
         head="Russian strikes cut power in five Ukrainian regions",
         fact="At least five killed; Kyiv says its drones hit oil refineries inside Russia.",
         urls=["https://www.aljazeera.com/news/2026/11/25/russian-strikes-on-ukraine-cause-power-outages-in-five-regions",
               "https://www.euronews.com/2026/11/25/russian-strikes-kill-seven-in-ukraine-as-kyiv-hits-three-refineries"]),
    dict(kind="card", region="Europe", place="Warsaw, Poland", field="politics", tag="FORECAST",
         time="Wednesday (CET)", utc=None, lon=21.0, lat=52.2,
         head="Poland plans no-fly zone along Ukraine border",
         fact="Rule due by early 2027; Warsaw asks NATO to weigh downing Russian missiles.",
         urls=["https://kyivindependent.com/poland-plans-no-fly-zone-near-ukraine-border-asks-nato-to-intercept-russian-missiles-over-ukraine/",
               "https://www.pap.pl/en/news/poland-introduce-no-fly-zone-east-amid-russian-missile-threat"]),
    dict(kind="card", region="Europe", place="Berlin, Germany", field="politics", tag="REPORTED",
         time="Wednesday (CET), Bundestag budget debate", utc=None, lon=13.4, lat=52.5,
         head="Merz warns Russia 'wants more than Ukraine'",
         fact="The chancellor defended defence spending and aid to Kyiv in the budget debate.",
         urls=["https://www.channelnewsasia.com/world/russia-wants-more-ukraine-says-germanys-merz-he-defends-aid-kyiv-6582701",
               "https://english.nv.ua/nation/friedrich-merz-warns-of-major-russian-escalation-and-threat-to-europe-50662500.html"]),
    dict(kind="card", region="Middle East", place="Gaza City", field="conflict", tag="REPORTED",
         time="overnight into Wednesday (EET)", utc=None, lon=34.45, lat=31.5,
         head="Israeli strike kills Hamas security chief and family",
         fact="Gaza officials say his wife and two daughters died; at least seven killed.",
         urls=["https://www.aljazeera.com/news/2026/11/25/israeli-strike-kills-hamas-official-his-wife-and-children",
               "https://www.arabnews.com/middle-east/israeli-strike-kills-hamas-official-his-wife-and-children-3013963"]),
    dict(kind="card", region="Middle East", place="Baghdad, Iraq", field="law", tag="REPORTED",
         time="Wednesday (AST)", utc=None, lon=44.4, lat=33.3,
         head="Iraq's top court backs Baghdad on Kurdish oil",
         fact="Ruling lets the federal government take over the Kurdish region's borders.",
         urls=["https://www.aljazeera.com/news/2026/11/25/iraqs-top-court-rules-government-can-take-over-kurdish-borders-oil-fields",
               "https://www.rudaw.net/english/categories/iraq/1080314"]),
    dict(kind="card", region="Middle East", place="Strait of Hormuz", field="conflict", tag="CLAIM",
         time="Wednesday (IRST)", utc=None, lon=56.3, lat=26.6,
         head="Iran says two tankers hit mines in Hormuz",
         fact="Revolutionary Guards' claim; the JMIC maritime centre says none confirmed.",
         urls=["https://marineinsight360.com/news/iran-guards-hormuz-mine-claims-unconfirmed",
               "https://www.aljazeera.com/news/liveblog/2026/11/25/iran-war-live-houthis-threaten-saudi-ports-over-coalitions-hodeidah-order",
               "https://www.reuters.com/world/iran-says-ships-hit-mines-hormuz-warns-vessels-coordinate-passage-2026-11-25"]),
    dict(kind="card", region="Africa", place="Cape Town, South Africa", field="law", tag="REPORTED",
         time="Wednesday morning (SAST)", utc=None, lon=18.4, lat=-33.9,
         head="Court throws out Phala Phala report on Ramaphosa",
         fact="Ruling halts parliament's impeachment steps over cash stolen from his farm.",
         urls=["https://apnews.com/article/south-africa-ramaphosa-report-impeachment-dollars-d70ce10ee1099320fdb28a40c112d7b2",
               "https://mg.co.za/news/south-africa/2026-11-25-phala-phala-report-set-aside-and-impeachment-process-halted/"]),
    dict(kind="card", region="Asia-Pacific", place="Canberra, Australia", field="diplomacy", tag="REPORTED",
         time="Wednesday (AEDT)", utc=None, lon=149.1, lat=-35.3,
         head="Solomon Islands signs security treaty with Australia",
         fact="Australia becomes 'primary security partner'; no foreign military base allowed.",
         urls=["https://www.aljazeera.com/news/2026/11/25/solomon-islands-signs-security-deal-with-australia",
               "https://www.abc.net.au/news/2026-11-25/australia-signs-pact-with-solomon-islands-in-blow-to-china/107424550",
               "https://www.france24.com/en/live-news/20261125-australia-solomon-islands-sign-sweeping-pact-stymieing-china"]),
    dict(kind="card", region="Asia-Pacific", place="Tiangong, in orbit", field="science", tag="REPORTED",
         time="docked 11:56 Beijing time (exact)", utc=3 + 56 / 60, lon=100.3, lat=40.9,
         head="First foreign astronaut boards China's space station",
         fact="Pakistan's Muhammad Zeeshan Ali arrived on Shenzhou-24 with two Chinese crew.",
         short="Shenzhou-24 docks",
         urls=["https://english.news.cn/20261125/f0827132a46b47b18cb7f47ff5117774/c.html",
               "https://www.theguardian.com/science/2026/nov/25/china-sends-first-pakistani-astronaut-into-space",
               "https://www.reuters.com/science/chinas-shenzhou-24-space-flight-takes-off-with-pakistani-national-first-foreign-2026-11-25/"]),
    dict(kind="card", region="Asia-Pacific", place="Gazipur, Bangladesh", field="society", tag="REPORTED",
         time="Wednesday morning (BST, UTC+6)", utc=None, lon=90.4, lat=24.0,
         head="Garment workers clash with police over pay",
         fact="At least 140 factories shut as workers reject a Tk17,000 monthly minimum.",
         urls=["https://www.thedailystar.net/news/news/140-garment-factories-closed-gazipur-savar-ashulia-amid-wage-protests-4332861",
               "http://www.tbsnews.net/economy/rmg/police-fire-tear-gas-sound-grenades-garment-workers-block-dhaka-tangail-highway-1613231",
               "https://www.bssnews.net/news/449852"]),
    dict(kind="card", region="Americas", place="Washington, US", field="economy", tag="REPORTED",
         time="data released 8:30 a.m. EST (exact)", utc=13.5, lon=-77.0, lat=38.9,
         head="US inflation gauge climbs to 3.8%",
         fact="October PCE prices up 3.8% on a year; third-quarter growth revised to 4.3%.",
         short="US PCE inflation data",
         urls=["https://www.bea.gov/news/2026/personal-income-and-outlays-october-2026",
               "https://www.cnbc.com/2026/11/25/pce-inflation-report-october-2026.html",
               "https://www.benzinga.com/markets/economic-data/26/11/63619838/pce-inflation-october-gdp-second-estimate"]),
    dict(kind="card", region="Americas", place="Cartagena, Colombia", field="law", tag="REPORTED",
         time="about 1:30 a.m. Wednesday (COT, UTC-5)", utc=6.5, lon=-75.5, lat=10.4,
         head="Colombian forces end Cartagena hostage siege",
         fact="All hostages freed after about 17 hours, police say; one person was killed.",
         short="Cartagena hostages freed",
         urls=["https://www.theguardian.com/world/2026/nov/25/hostages-freed-colombia-security-forces-storm-cartagena-supermarket",
               "https://www.bbc.co.uk/news/articles/ckp80mjr9emyo",
               "https://www.dw.com/en/colombian-security-forces-storm-supermarket-free-hostages/a-80043016"]),
    # ------------------------------------------------------------------ briefs
    dict(kind="brief", region="Americas", place="Middletown, Iowa", field="health", tag="REPORTED",
         time="about 9:00 a.m. CST (Army)", utc=15.0, lon=-91.1, lat=40.8,
         head="US Army detonates five tons of lead azide",
         brief="Iowa: Army detonates nearly 5 tons of lead azide",
         fact="Controlled detonation at the Iowa Army Ammunition Plant despite contamination fears.",
         short="Iowa lead azide blast",
         urls=["https://www.army.mil/article/297039",
               "https://www.cbsnews.com/news/iowa-army-ammunition-plant-unstable-explosives-detonation/",
               "https://www.democracynow.org/2026/11/25/headlines"]),
    dict(kind="brief", region="Americas", place="New York, US", field="markets", tag="REPORTED",
         time="market close 4:00 p.m. EST (exact)", utc=21.0, lon=-74.0, lat=40.7,
         head="Dow erases 1,100-point drop to close higher",
         brief="Wall St: Dow erases 1,100-point fall, ends up",
         fact="Dow +0.33% to 50,182.95; S&P 500 -0.25%; Nasdaq -0.62% after an AI-led sell-off.",
         short="Wall Street close",
         urls=["https://apnews.com/article/wall-street-stocks-dow-nasdaq-94fdb0ecb060ec65c0b02879ce0d2d09",
               "https://www.cnbc.com/2026/11/24/stock-market-today-live-updates-.html"]),
    dict(kind="brief", region="Americas", place="Washington, US", field="tech", tag="REPORTED",
         time="Wednesday (EST)", utc=None, lon=-77.0, lat=38.9,
         head="FCC clears SpaceX plan for space data centres",
         brief="FCC clears SpaceX for 1m data-centre satellites",
         fact="The FCC authorised up to one million 'Starmind' satellites.",
         urls=["https://techcrunch.com/2026/11/25/fcc-approves-spacex-plan-to-put-ai-data-centers-in-space",
               "https://spacepolicyonline.com/news/fcc-approves-elon-musks-one-million-orbital-data-centers",
               "https://docs.fcc.gov/public/attachments/DOC-427572A1.pdf"]),
    dict(kind="brief", region="Americas", place="New York, US", field="society", tag="REPORTED",
         time="Wednesday afternoon (EST)", utc=None, lon=-74.0, lat=40.7,
         head="Macy's parade postponed to Saturday by storms",
         brief="Macy's Thanksgiving parade moved to Saturday",
         fact="First postponement in the parade's history, Macy's said.",
         urls=["https://www.nbcnews.com/news/us-news/macys-thanksgiving-day-parade-weather-delay-rcna611355",
               "https://www.axios.com/2026/11/25/macys-thanksgiving-parade-2026-balloons-weather"]),
    dict(kind="brief", region="Europe", place="Strasbourg, France", field="diplomacy", tag="REPORTED",
         time="Wednesday (CET)", utc=None, lon=7.75, lat=48.6,
         head="EU team to join next Ukraine peace talks",
         brief="Von der Leyen: EU team to join Ukraine talks",
         fact="Kremlin says it has not agreed to a European presence.",
         urls=["https://www.kyivpost.com/post/91182",
               "https://www.politico.eu/article/von-der-leyen-energy-ceasefire-would-show-putin-is-serious-about-peace-talks/"]),
    dict(kind="brief", region="Europe", place="Athens, Greece", field="society", tag="REPORTED",
         time="Wednesday, 24-hour strike (EET)", utc=None, lon=23.7, lat=38.0,
         head="Greek general strike over wages and services",
         brief="Greece: 24-hour strike over pay and services",
         fact="Thousands marched in Athens; transport disrupted.",
         urls=["https://en.protothema.gr/2026/11/25/strike-today-25-november-march-under-way-in-athens-as-three-city-centre-roads-close/",
               "https://www.tovima.com/society/protests-sweep-greece-what-is-driving-todays-strike-photos/",
               "http://www.euronews.com/video/2026/11/25/greece-14000-march-in-athens-against-rising-living-costs"]),
    dict(kind="brief", region="Europe", place="Brussels, Belgium", field="economy", tag="REPORTED",
         time="Wednesday (CET)", utc=None, lon=4.35, lat=50.85,
         head="EU and UK fine fragrance cartel",
         brief="EU, UK fine fragrance makers over EUR570m",
         fact="Givaudan, Firmenich and IFF fined for a 2019-23 cartel.",
         urls=["https://www.afp.com/en/eu-uk-fine-fragrance-firms-over-570-mn-euros-international-cartel",
               "https://www.swissinfo.ch/eng/global-trade/eu-imposes-antitrust-fines-on-givaudan-and-firmenich/92437764"]),
    dict(kind="brief", region="Europe", place="London, UK", field="economy", tag="REPORTED",
         time="Wednesday (GMT)", utc=None, lon=-0.1, lat=51.5,
         head="Poundland collapses into administration",
         brief="UK: Poundland collapses; 10,000+ jobs at risk",
         fact="BBC puts jobs at risk at 11,000; Guardian at more than 10,000.",
         urls=["https://www.bbc.co.uk/news/articles/cm3vgdn037z4o",
               "https://www.theguardian.com/business/2026/nov/25/poundland-administration-jobs-at-risk-gordon-brothers"]),
    dict(kind="brief", region="Europe", place="Madrid, Spain", field="law", tag="REPORTED",
         time="Wednesday (CET)", utc=None, lon=-3.7, lat=40.4,
         head="Abrego Garcia arrives in Spain from US",
         brief="Wrongly deported Abrego Garcia lands in Spain",
         fact="The Salvadoran left the US under a departure deal.",
         urls=["https://apnews.com/article/spain-deportation-abrego-garcia-arrives-madrid-f6453face7e5c20c8750413956118e04",
               "https://www.afp.com/en/wrongly-deported-salvadoran-man-arrives-spain-us"]),
    dict(kind="brief", region="Europe", place="Baku, Azerbaijan", field="sport", tag="REPORTED",
         time="Wednesday evening", utc=None, lon=49.9, lat=40.4,
         head="Barcelona win 4-1 at Sabah",
         brief="Champions League: Barcelona win 4-1 at Sabah",
         fact="Anthony Gordon scored twice.",
         urls=["https://www.theguardian.com/football/2026/nov/25/champions-league-barcelona-psg-roma-lille-bayern-munich-villarreal",
               "https://www.flashscoreusa.com/news/champions-league-live-updates-scores-tracker-24th-25th-november-2026/ht0EoffA/"]),
    dict(kind="brief", region="Middle East", place="Hasakah, Syria", field="conflict", tag="REPORTED",
         time="Wednesday (EET)", utc=None, lon=40.75, lat=36.5,
         head="IS attack kills two Syrian security personnel",
         brief="Syria: IS bomb attack kills two in Hasakah",
         fact="Five more wounded at a security building, state media say.",
         urls=["https://www.reuters.com/5f374b32b07b/world/middle-east/islamic-state-attack-kills-two-syrian-security-personnel-hasaka-state-media-says-2026-11-25/",
               "https://www.thenationalnews.com/news/mena/2026/11/25/two-members-of-syrian-security-forces-killed-in-isis-attack-state-media-says/"]),
    dict(kind="brief", region="Middle East", place="Ankara, Turkey", field="diplomacy", tag="REPORTED",
         time="Wednesday (TRT)", utc=None, lon=32.85, lat=39.9,
         head="Libya's Haftar makes first official Turkey visit",
         brief="Libya's Haftar meets Erdogan in Ankara",
         fact="Marks a thaw between longtime rivals.",
         urls=["https://www.france24.com/en/live-news/20261125-eastern-libya-leader-haftar-visits-erdogan-in-turkey-as-ties-thaw",
               "https://www.arabnews.com/middle-east/erdogan-meets-eastern-libya-leader-haftar-3014006"]),
    dict(kind="brief", region="Africa", place="Dakar, Senegal", field="politics", tag="REPORTED",
         time="Wednesday (GMT)", utc=None, lon=-17.45, lat=14.7,
         head="Senegal parliament rejects president's budget decree",
         brief="Senegal MPs demand budget decree's withdrawal",
         fact="The National Assembly adopted a resolution against the decree.",
         urls=["https://www.reuters.com/world/africa/senegal-parliament-adopts-resolution-opposing-presidents-decision-implement-2026-11-25",
               "https://beninwebtv.bj/en/senegal-lawmakers-demand-withdrawal-of-budget-decree-diomaye-faye-maintains-course/"]),
    dict(kind="brief", region="Asia-Pacific", place="Ream, Cambodia", field="diplomacy", tag="REPORTED",
         time="Wednesday morning (ICT)", utc=None, lon=103.6, lat=10.5,
         head="Cambodia and China begin Golden Dragon drills",
         brief="Cambodia, China open Golden Dragon drills",
         fact="2,940 troops, 25 November to 9 December.",
         urls=["https://apnews.com/article/cambodia-china-military-army-naval-base-45c1eb364c82c346340916e6174ea8e3",
               "https://www.khmertimeskh.com/502062308/cambodia-china-golden-dragon-2026-exercise-opens-with-2940-military-personnel/"]),
    dict(kind="brief", region="Asia-Pacific", place="Canberra, Australia", field="tech", tag="REPORTED",
         time="Wednesday (AEDT)", utc=None, lon=149.1, lat=-35.3,
         head="Australia passes digital duty of care law",
         brief="Australia passes online 'duty of care' law",
         fact="Fines of up to 5% of global revenue; takes effect in a year.",
         urls=["https://minister.infrastructure.gov.au/wells/media-release/australias-digital-duty-care-becomes-law",
               "https://thenextweb.com/news/australia-duty-of-care-right-to-sue-fines-2"]),
    dict(kind="brief", region="Asia-Pacific", place="New Delhi, India", field="law", tag="REPORTED",
         time="Wednesday (IST)", utc=None, lon=77.2, lat=28.6,
         head="Supreme Court voids probe order on Rahul Gandhi",
         brief="India court voids Rahul Gandhi probe order",
         fact="Sent the case back to the Allahabad High Court.",
         urls=["https://www.thehindu.com/news/national/supreme-court-sets-aside-allahabad-high-court-order-for-cbi-ed-enquiries-into-da-complaint-against-rahul-gandhi/article71741683.ece",
               "https://www.hindustantimes.com/india-news/supreme-court-sets-aside-allahabad-hc-order-directing-probe-into-rahul-gandhi-s-assets-orders-fresh-hearing-101795597229111.html"]),
    dict(kind="brief", region="Asia-Pacific", place="Ulaanbaatar, Mongolia", field="disaster", tag="REPORTED",
         time="Wednesday (ULAT)", utc=None, lon=106.9, lat=47.9,
         head="Mongolia prices October wildfire damage",
         brief="Mongolia puts wildfire damage at $928m",
         fact="MNT 3.35 trillion, the environment minister said.",
         urls=["https://montsame.mn/en/article/H9HrVsOjt-IIszsCNiFvE",
               "https://english.news.cn/20261125/59b39145cde5463a88dea1030bd6a7e2/c.html"]),
]

# (value, label, story number) - number is filled in after numbering below
KEY_NUMBERS_SRC = [
    ("31", "dead in Cairo tanker fire", "Tanker fire on Cairo's Ring Road kills 31"),
    ("14", "economies in US tariff plan", "US proposes new tariffs on 14 trade partners"),
    ("+3.5%", "Brent, to $94.61", "Houthis say they hit Saudi Arabia's largest refinery"),
    ("3.8%", "US PCE inflation, Oct", "US inflation gauge climbs to 3.8%"),
    ("Tk17,000", "Bangladesh garment wage", "Garment workers clash with police over pay"),
    ("1 million", "SpaceX satellites cleared", "FCC clears SpaceX plan for space data centres"),
]

DROPPED = [
    dict(real_date="2026-11-19", story="China, Russia and US leaders meet in Shenzhen", why="summit date per China's Taiwan Affairs Office"),
    dict(real_date="2026-11-19", story="Japan-India joint statement on missile drills", why="Japan MoD statement dated 19 Nov"),
    dict(real_date="2026-11-23", story="Reports that Russia may launch a nuclear-armed satellite", why="first reported 23 Nov (Guardian, Reuters)"),
    dict(real_date="2026-11-23", story="Zambia's Mundubile indicted for treason", why="committed to High Court 23 Nov"),
    dict(real_date="2026-11-24", story="US jury convicts Huawei in Brooklyn", why="verdict 24 Nov (Bloomberg 20:23 UTC)"),
    dict(real_date="2026-11-24", story="CAS restores Senegal's Afcon 2025 title", why="ruling 24 Nov; Morocco's response also 24 Nov"),
    dict(real_date="2026-11-24", story="China opens probe of Politburo member Chen Jining", why="CCDI notice 24 Nov 19:35 Beijing"),
    dict(real_date="2026-11-24", story="Magyar and Zelenskyy meet in Zakarpattia", why="meeting 24 Nov"),
    dict(real_date="2026-11-24", story="Houthi strike on Riyadh's PIF tower injures 11", why="Saudi civil defence, 24 Nov"),
    dict(real_date="2026-11-24", story="RSF drone strikes kill civilians in Blue Nile, Sudan", why="strikes on Tuesday evening"),
    dict(real_date="2026-11-24", story="Militants kill 30 in Nigeria's Niger state", why="attack on Tuesday evening"),
    dict(real_date="2026-11-24", story="WHO staff evacuated from Akwe hospital, DR Congo", why="announced 24 Nov"),
    dict(real_date="2026-11-24", story="UN: five women killed every hour by partners or family", why="UNODC/UN Women data, 24 Nov"),
    dict(real_date="2026-11-24", story="Gaza declares meningitis epidemic alert", why="ministry alert, 24 Nov"),
    dict(real_date="2026-11-26", story="Kenya court rules on US-backed Ebola quarantine site", why="ruling 26 Nov"),
    dict(real_date="2026-11-26", story="Tanker sinks off Ibiza, one crew member dies", why="26 Nov"),
]
DROPPED_SHORT = [
    "19 Nov: China, Russia, US leaders meet in Shenzhen",
    "24 Nov: US jury convicts Huawei; CAS returns Afcon to Senegal",
    "24 Nov: China opens probe of Politburo's Chen Jining",
    "23 Nov: reports Russia may orbit a nuclear weapon",
]

NUDGE = {}  # story number -> (dlon, dlat) for pins closer than about 2 degrees; filled below

# number stories in print order: leads, cards, briefs
_order = {"lead": 0, "card": 1, "brief": 2}
STORIES.sort(key=lambda st: _order[st["kind"]])
for i, st in enumerate(STORIES, 1):
    st["n"] = i
    st.setdefault("brief", st["head"])
    st.setdefault("short", st["head"])
_by_head = {st["head"]: st["n"] for st in STORIES}
KEY_NUMBERS = [(v, lab, _by_head[h]) for v, lab, h in KEY_NUMBERS_SRC]
NUDGE[_by_head["Tanker fire on Cairo's Ring Road kills 31"]] = (-3.0, -3.0)
NUDGE[_by_head["Israeli strike kills Hamas security chief and family"]] = (1.5, 2.0)
NUDGE[_by_head["Houthis say they hit Saudi Arabia's largest refinery"]] = (-1.5, 0.0)
NUDGE[_by_head["US inflation gauge climbs to 3.8%"]] = (14.0, 4.0)  # same city as story 1
NUDGE[_by_head["Solomon Islands signs security treaty with Australia"]] = (-9.0, 2.0)  # clear of the inset

SOURCE_NAMES = "Reuters, AP, AFP, BBC, Al Jazeera, The Guardian, DW, CNBC, Xinhua, ABC Australia, Kyiv Independent, PAP, The Daily Star"
FOOTER1 = ("Every story on this page happened, or was first reported, on Wednesday 25 November 2026. "
           "Older stories are listed apart in the date check.")
FOOTER2 = ("REPORTED: named outlets report it as fact.  CLAIM: one side says so, unconfirmed.  "
           "FORECAST: proposed or planned, not yet in force.")
FOOTER3 = f"Each story checked in two or more outlets, including {SOURCE_NAMES}. Full list in SOURCES.md."


def region_counts():
    return [(r, sum(1 for st in STORIES if st["region"] == r)) for r in REGIONS]


# self-check: the ledger is the trust boundary for every printed word
assert [st["kind"] for st in STORIES].count("lead") == 3
assert [st["kind"] for st in STORIES].count("card") == 12
for st in STORIES:
    assert st["region"] in REGIONS, st["place"]
    assert st["tag"] in TAGS, st["place"]
    assert st["field"] in FIELDS, st["place"]
    assert len(st["head"].split()) <= 8, st["head"]
    assert len(st["urls"]) >= 2 and all(u.startswith("http") for u in st["urls"]), st["head"]
    assert len(set(st["urls"])) == len(st["urls"]), st["head"]
    assert st["utc"] is None or 0 <= st["utc"] < 24, st["head"]
assert len({st["head"] for st in STORIES}) == len(STORIES)
assert sum(c for _, c in region_counts()) == len(STORIES)
