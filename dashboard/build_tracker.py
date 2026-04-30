from openpyxl import Workbook
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = Workbook()

# ── Palette ──────────────────────────────────────────────────────────────────
DARK    = "1C1C1C"; MID = "2D2D2D"; AMBER = "F0A500"; AMBER_L = "FEF3C7"
WHITE   = "FFFFFF"; GREY_L = "F9FAFB"; GREY_M = "E5E7EB"
REEL_H  = "1E3A5F"; CAR_H  = "3B1F6E"; CAP_H  = "14532D"
INPUT_B = "DBEAFE"  # light blue bg = user-input cells
GREEN   = "14532D"; RED = "7F1D1D"

def _s(c): return Side(style="thin", color=c)
def fill(c): return PatternFill("solid", fgColor=c)
def bdr(c=GREY_M): s = _s(c); return Border(left=s,right=s,top=s,bottom=s)
def al(h="center", v="center", wrap=True): return Alignment(horizontal=h,vertical=v,wrap_text=wrap)
def fnt(bold=False,sz=9,color="000000",it=False): return Font(name="Arial",bold=bold,size=sz,color=color,italic=it)

def hcell(ws, r, c, val, bg=DARK, fg=WHITE, bold=True, sz=9, h="center", span=None):
    if span: ws.merge_cells(start_row=r,start_column=c,end_row=r,end_column=c+span-1)
    cell = ws.cell(row=r,column=c,value=val)
    cell.font=fnt(bold=bold,sz=sz,color=fg); cell.fill=fill(bg)
    cell.alignment=al(h=h); cell.border=bdr(); return cell

def dcell(ws, r, c, val=None, bold=False, sz=9, fg="000000", bg=None,
          h="center", fmt=None, wrap=True, it=False):
    cell=ws.cell(row=r,column=c,value=val)
    cell.font=fnt(bold=bold,sz=sz,color=fg,it=it)
    cell.alignment=al(h=h,wrap=wrap); cell.border=bdr()
    if bg: cell.fill=fill(bg)
    if fmt: cell.number_format=fmt
    return cell

def w(ws,col,width): ws.column_dimensions[get_column_letter(col)].width=width
def rh(ws,row,h): ws.row_dimensions[row].height=h
def blank(ws,r,h=6): rh(ws,r,h)

def section_hdr(ws, r, c, label, span, bg=AMBER):
    hcell(ws,r,c,label,bg=bg,fg=DARK,bold=True,sz=9,span=span)
    rh(ws,r,18)

def alt(i): return GREY_L if i%2==0 else WHITE

# ── Raw data ─────────────────────────────────────────────────────────────────
# name, date, pillar, score, music, intr, pred_v, pred_s, pred_sh, status, source
# Reels: Mon/Wed/Fri — anchored on Apr 20 (Humans Seek Patterns confirmed posted)
# Order: best virality score first
REELS = [
    ("Humans Seek Patterns",      "20 Apr 2026","First Principles / Self as Origin",      58,"Tension",    "62/365",2500, 80, 60,"Posted",    "reels/01-humans-seek-patterns.md"),
    ("Kindest Person Most Broken","22 Apr 2026","Radical Ownership / Self as Origin",      57,"Warm",       "63/365",2000, 75, 55,"Scheduled", "reels/02-kindest-person-most-broken.md"),
    ("You Exist Because of Me",   "24 Apr 2026","Self as Origin Point",                    51,"Tension",    "64/365", 800, 30, 20,"Scheduled", "reels/03-you-exist-because-of-me.md"),
    ("Success Path Is Unique",    "27 Apr 2026","First Principles / Zero Blame",           51,"Tension",    "65/365", 800, 30, 18,"Scheduled", "reels/04-success-path-is-unique.md"),
    ("Have Bigger Problems",      "29 Apr 2026","Radical Ownership / Fun Philosophy",      47,"Tension",    "66/365", 500, 18, 12,"Scheduled", "reels/05-have-bigger-problems.md"),
    ("Life Is a Landscape",       "01 May 2026","Self as Origin / Absurdist Takes",        46,"Atmospheric","67/365", 450, 16, 10,"Scheduled", "reels/06-life-is-a-landscape.md"),
    ("Face Boredom",              "04 May 2026","First Principles / Radical Ownership",    46,"Atmospheric","68/365", 450, 16, 10,"Scheduled", "reels/07-face-boredom.md"),
    ("I Love Your Style",         "06 May 2026","Fun as Philosophy",                       45,"Warm",       "69/365", 400, 15, 20,"Scheduled", "reels/08-i-love-your-style.md"),
    ("Ask a Fish",                "08 May 2026","First Principles / Radical Ownership",    43,"Atmospheric","70/365", 400, 15,  8,"Scheduled", "reels/09-ask-a-fish.md"),
]

# title, based_on, slides, date, source
# Carousels: Tue/Thu — day after corresponding reel (Mon reel → Tue carousel, Wed reel → Thu carousel)
# Fri reel (Life Is a Landscape) → carousel on Thu May 7 (following week Thu slot)
CAROUSELS = [
    ("Why You're Attracted to Familiar Pain","Humans Seek Patterns",       9, "21 Apr 2026","carousels/carousel-humans-seek-patterns.md"),
    ("The Anatomy of Extreme Kindness",      "Kindest Person Most Broken", 9, "23 Apr 2026","carousels/carousel-kindest-person-most-broken.md"),
    ("Why No Blueprint Will Work For You",   "Success Path Is Unique",    10, "28 Apr 2026","carousels/carousel-success-path-is-unique.md"),
    ("What Your Problems Say About You",     "Have Bigger Problems",       8, "30 Apr 2026","carousels/carousel-have-bigger-problems.md"),
    ("The Phases — And Where 99% Quit",      "Face Boredom",               9, "05 May 2026","carousels/carousel-face-boredom.md"),
    ("The Mona Lisa Problem",                "Life Is a Landscape",        10, "07 May 2026","carousels/carousel-life-is-a-landscape.md"),
]

# title, based_on, intr, date, quote, source
# Captions: Sat/Sun — quote posts filling the weekend slots each week
CAPTIONS = [
    ("Recognition Is Not a Compass","Humans Seek Patterns",       "77/365","25 Apr 2026","Recognition is not a compass. It is just a memory.",        "captions/caption-humans-seek-patterns.md"),
    ("Built From Rubble",            "Kindest Person Most Broken", "78/365","26 Apr 2026","They built kindness from rubble.",                           "captions/caption-kindest-person-most-broken.md"),
    ("Get Bigger Problems",          "Have Bigger Problems",       "79/365","02 May 2026","The goal was never fewer problems. The goal was better ones.","captions/caption-have-bigger-problems.md"),
    ("Excitement Is for Beginners",  "Face Boredom",               "80/365","03 May 2026","Excitement is for beginners.",                               "captions/caption-face-boredom.md"),
    ("The Starry Night",             "Life Is a Landscape",        "81/365","09 May 2026","Build your life like The Starry Night.",                      "captions/caption-life-is-a-landscape.md"),
    ("Your Path Has No Template",    "Success Path Is Unique",     "82/365","10 May 2026","Your path does not have a template. That is not the problem. That is the point.", "captions/caption-success-path-is-unique.md"),
    ("Everyone Is a Character",      "You Exist Because of Me",    "83/365","16 May 2026","Everyone in your life is a character. You are the only one who wrote the story.", "captions/caption-you-exist-because-of-me.md"),
    ("Fun Is What You Give",         "I Love Your Style",          "84/365","17 May 2026","Sometimes fun is not what you receive. It is what you give, fast, to no one who expects it.", "captions/caption-i-love-your-style.md"),
    ("Intelligence From the Inside", "Ask a Fish",                 "85/365","23 May 2026","Get your intelligence from the inside. Do the work on the outside.", "captions/caption-ask-a-fish.md"),
]

def tier(s):
    return "S — Must Post First" if s>=55 else ("A — High Priority" if s>=50 else ("B — Standard" if s>=45 else "C — Filler"))

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 1 — DASHBOARD
# ═════════════════════════════════════════════════════════════════════════════
ws = wb.active; ws.title = "Dashboard"; ws.sheet_view.showGridLines = False

for col,width in [(1,2),(2,22),(3,15),(4,15),(5,14),(6,14),(7,14),(8,14),(9,2)]:
    w(ws,col,width)

# Title block
ws.merge_cells("B1:H1"); c=ws["B1"]; c.value="@caffinedfounder — Unified Content Distribution Tracker"
c.font=Font(name="Arial",bold=True,size=15,color=AMBER); c.fill=fill(DARK); c.alignment=al(h="left"); rh(ws,1,30)

ws.merge_cells("B2:H2"); c=ws["B2"]; c.value="Goal: 10,000 followers by 31 Dec 2026  ·  Handle: @caffinedfounder  ·  Baseline: 30 followers (Apr 2026)"
c.font=fnt(sz=9,color="AAAAAA",it=True); c.fill=fill(DARK); c.alignment=al(h="left"); rh(ws,2,15)
blank(ws,3)

# Follower progress
section_hdr(ws,4,2,"FOLLOWER PROGRESS",7)
for c2,v in [(2,"Baseline"),(3,"Current ← enter"),(4,"Target"),(5,"% to Goal"),(6,"Remaining"),(7,"Daily Rate Needed"),(8,"Deadline")]:
    hcell(ws,5,c2,v,bg=MID,sz=8); rh(ws,5,18)

vals = [
    (2, 30,            "#,##0",  GREY_L,  False),
    (3, 30,            "#,##0",  INPUT_B, True),   # blue = user input
    (4, 10000,         "#,##0",  GREY_L,  False),
    (5, "=C6/D6",      "0.0%",   GREY_L,  False),
    (6, "=D6-C6",      "#,##0",  GREY_L,  False),
    (7, "=IF(C6=B6,\"—\",ROUND((D6-C6)/MAX(1,253),0))", "#,##0", GREY_L, False),
    (8, "31 Dec 2026", "@",      GREY_L,  False),
]
for col,val,fmt,bg,is_input in vals:
    c2=ws.cell(row=6,column=col,value=val)
    c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al()
    c2.font=Font(name="Arial",bold=is_input,sz=9,color="0000FF" if is_input else "000000")
    c2.number_format=fmt
rh(ws,6,18); blank(ws,7)

# Phase progress
section_hdr(ws,8,2,"GROWTH PHASES",7)
for c2,v in [(2,"Phase"),(3,"Period"),(4,"Follower Target"),(5,"Status"),(6,"Current"),(7,"Gap to Target"),(8,"Notes")]:
    hcell(ws,9,c2,v,bg=MID,sz=8); rh(ws,9,18)

PHASES=[("Phase 1 — Foundation","Apr–May 2026",200,"▶ IN PROGRESS","Revised from 500 → 150-200 (realistic)"),
        ("Phase 2 — Early Traction","May–Aug 2026",2500,"Upcoming",""),
        ("Phase 3 — Acceleration","Aug–Oct 2026",5000,"Upcoming",""),
        ("Phase 4 — Final Push","Oct–Dec 2026",10000,"Upcoming","")]
for i,(ph,pd,tgt,st,note) in enumerate(PHASES):
    r=10+i; bg=AMBER_L if i==0 else alt(i)
    for col,val,fmt in [(2,ph,None),(3,pd,None),(4,tgt,"#,##0"),(5,st,None),
                        (6,"=Dashboard!C6","#,##0"),(7,f"={tgt}-Dashboard!C6","#,##0"),(8,note,None)]:
        c2=ws.cell(row=r,column=col,value=val); c2.fill=fill(bg)
        c2.font=fnt(bold=(i==0),sz=9); c2.border=bdr(); c2.alignment=al(h="left" if col in [2,3,8] else "center")
        if fmt: c2.number_format=fmt
    rh(ws,r,18)

blank(ws,14)

# Content pipeline
section_hdr(ws,15,2,"CONTENT PIPELINE SUMMARY",7)
for c2,v in [(2,"Type"),(3,"Total"),(4,"Scheduled"),(5,"Posted"),(6,"Post Rate"),(7,"Avg Virality /60"),(8,"Predicted Total Views")]:
    hcell(ws,16,c2,v,bg=MID,sz=8); rh(ws,16,18)

pipe=[("Reels",    9,9,0,REEL_H,"=AVERAGE('Reel Tracker'!E2:E10)","=SUM('Reel Tracker'!H2:H10)"),
      ("Carousels",6,6,0,CAR_H, "—","—"),
      ("Captions", 9,9,0,CAP_H, "—","—")]
for i,(tp,tot,sch,post,bg,avg,reach) in enumerate(pipe):
    r=17+i
    for col,val,fmt in [(2,tp,None),(3,tot,"#,##0"),(4,sch,"#,##0"),(5,post,"#,##0"),
                        (6,"=E{}/C{}".format(r,r),"0%"),(7,avg,None),(8,reach,None)]:
        c2=ws.cell(row=r,column=col,value=val); c2.fill=fill(bg)
        c2.font=fnt(bold=(col==2),sz=9,color=WHITE); c2.border=bdr(); c2.alignment=al()
        if fmt and isinstance(val,str) and val.startswith("="): c2.number_format=fmt
    rh(ws,r,18)

blank(ws,20)

# Algorithm priority
section_hdr(ws,21,2,"INSTAGRAM ALGORITHM PRIORITY",7)
for c2,v in [(2,"#"),(3,"Signal"),(4,"Weight"),(5,"Why It Matters"),(6,"Baseline Rate"),(7,"Target Rate"),(8,"Gap")]:
    hcell(ws,22,c2,v,bg=MID,sz=8); rh(ws,22,18)

algo=[(1,"Shares",    "★★★★★","Highest reach signal — triggers algorithm distribution push","0.3%","0.5%+","▲ Critical"),
      (2,"Saves",     "★★★★☆","Signals high-value content, boosts future post reach",       "0.6%","0.8%+","▲ Close"),
      (3,"Comments",  "★★★☆☆","Conversation quality — reply within first hour",             "0.05%","0.2%+","⚠ Critical"),
      (4,"Watch Time","★★★☆☆","Hook must hold 3+ sec — avoid skip penalty",                "Unknown","60%+","— Track"),
      (5,"Likes",     "★★☆☆☆","Least impactful — do not optimise for likes alone",          "3.6%","4%+","▲ OK")]
for i,(rank,sig,wt,why,base,tgt,gap) in enumerate(algo):
    r=23+i; bg=AMBER_L if rank==1 else alt(i)
    for col,val in [(2,rank),(3,sig),(4,wt),(5,why),(6,base),(7,tgt),(8,gap)]:
        c2=ws.cell(row=r,column=col,value=val); c2.fill=fill(bg)
        c2.font=fnt(sz=9); c2.border=bdr()
        c2.alignment=al(h="center" if col in [2,4,6,7,8] else "left")
    rh(ws,r,18)

blank(ws,28)

# Distribution strategy
section_hdr(ws,29,2,"DISTRIBUTION STRATEGY",7)
hcell(ws,30,2,"Area",bg=MID,sz=8); hcell(ws,30,3,"Guideline",bg=MID,sz=8,span=6); rh(ws,30,18)

strat=[
    ("Posting Cadence",   "Mon / Wed / Fri reels (Apr 20–May 8). Carousels Tue / Thu. Quote posts Sat / Sun. 9 reels scheduled across 3 weeks."),
    ("Content Mix",       "60% Reels (reach/discovery) · 25% Carousels (saves/depth) · 15% Captions (brand voice). Reels drive top-of-funnel; carousels convert viewers to savers."),
    ("Sequencing Rule",   "Carousel posts the day after its reel: Mon reel → Tue carousel · Wed reel → Thu carousel · Fri reel → following Thu slot. Same week, same idea, different format."),
    ("First Hour Rule",   "Reply to ALL comments within 60 minutes of posting. Algorithm weights comment velocity hard in the first hour. Even one-word replies count."),
    ("Hashtag Rule",      "5 hashtags only. Rotation: 1 large (500k–1M posts) · 2 medium (50k–500k) · 2 small (<50k). Never repeat exact same 5 on consecutive posts."),
    ("Conversion Fix",    "Baseline follower conversion is 0.16% — near zero. Profile bio and pinned posts must sell the follow before the reel ends. Target: 0.5%+."),
]
for i,(area,guide) in enumerate(strat):
    r=31+i; bg=alt(i)
    c2=ws.cell(row=r,column=2,value=area); c2.font=fnt(bold=True,sz=9); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(h="left")
    ws.merge_cells(start_row=r,start_column=3,end_row=r,end_column=8)
    c2=ws.cell(row=r,column=3,value=guide); c2.font=fnt(sz=9); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(h="left")
    rh(ws,r,24)

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 2 — REEL TRACKER
# Cols: A# B:Name C:Date D:Pillar E:Score F:Music G:Intr H:PredV I:PredSv J:PredSh
#       K:ActV  L:ActLk M:ActCmt N:ActSv O:ActSh P:Watch% Q:FolGain
#       R:LkRate S:SvRate T:ShRate U:CmtRate V:ConvRate W:EngScore X:Status Y:Notes
# ═════════════════════════════════════════════════════════════════════════════
ws2 = wb.create_sheet("Reel Tracker")
ws2.freeze_panes = "C2"
ws2.sheet_view.showGridLines = False

reel_widths = [(1,4),(2,26),(3,13),(4,30),(5,8),(6,13),(7,9),
               (8,13),(9,12),(10,12),(11,12),(12,11),(13,12),(14,11),(15,11),
               (16,10),(17,10),(18,9),(19,9),(20,9),(21,9),(22,9),(23,11),(24,3),(25,30)]
for col,width in reel_widths: w(ws2,col,width)

# Section title
ws2.merge_cells("A1:Y1")
c2=ws2["A1"]; c2.value="REEL TRACKER — @caffinedfounder  |  Baseline avg views: 226  |  Blue cells = enter actual data after posting"
c2.font=fnt(bold=True,sz=9,color=WHITE); c2.fill=fill(DARK); c2.alignment=al(h="left"); rh(ws2,1,20)

# Column headers row 2
REEL_COLS = [
    (1,"#"),(2,"Video Name"),(3,"Post Date"),(4,"Pillar"),(5,"Virality\n/60"),(6,"Music Tier"),(7,"Intr. #"),
    (8,"Pred.\nViews"),(9,"Pred.\nSaves"),(10,"Pred.\nShares"),
    (11,"Actual\nViews"),(12,"Actual\nLikes"),(13,"Actual\nComments"),(14,"Actual\nSaves"),(15,"Actual\nShares"),
    (16,"Watch\nTime %"),(17,"Follower\nGain"),
    (18,"Like\nRate"),(19,"Save\nRate"),(20,"Share\nRate"),(21,"Comment\nRate"),(22,"Conv.\nRate"),(23,"Eng.\nScore"),
    (24,""),(25,"Notes"),
]
for col,label in REEL_COLS:
    bg = REEL_H if col<=10 else (MID if col<=17 else DARK)
    hcell(ws2,2,col,label,bg=bg,sz=8); rh(ws2,2,30)

# Data rows 3–11
for i,reel in enumerate(REELS):
    r = 3+i; bg=alt(i)
    name,date,pillar,score,music,intr,pv,ps,psh,status,*_ = reel
    # Static data
    for col,val,fmt in [
        (1,i+1,"#,##0"),(2,name,None),(3,date,None),(4,pillar,None),
        (5,score,"#,##0"),(6,music,None),(7,intr,None),
        (8,pv,"#,##0"),(9,ps,"#,##0"),(10,psh,"#,##0"),
    ]:
        c2=ws2.cell(row=r,column=col,value=val)
        c2.font=fnt(sz=9,bold=(col==2)); c2.fill=fill(bg); c2.border=bdr()
        c2.alignment=al(h="left" if col in [2,4] else "center")
        if fmt: c2.number_format=fmt

    # User-input columns K–Q (light blue)
    for col in range(11,18):
        c2=ws2.cell(row=r,column=col,value=None)
        c2.fill=fill(INPUT_B); c2.border=bdr(); c2.alignment=al()
        c2.font=Font(name="Arial",sz=9,color="0000FF")
        if col==16: c2.number_format="0.0%"

    # Formula columns R–W
    k=f"K{r}"
    for col,formula,fmt in [
        (18,f'=IF({k}="","",L{r}/{k})',"0.00%"),
        (19,f'=IF({k}="","",N{r}/{k})',"0.00%"),
        (20,f'=IF({k}="","",O{r}/{k})',"0.00%"),
        (21,f'=IF({k}="","",M{r}/{k})',"0.00%"),
        (22,f'=IF({k}="","",Q{r}/{k})',"0.00%"),
        (23,f'=IF({k}="","",(O{r}*4+N{r}*3+M{r}*2+L{r})/{k})',"0.000"),
    ]:
        c2=ws2.cell(row=r,column=col,value=formula)
        c2.font=fnt(sz=9); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al()
        c2.number_format=fmt

    # Status col X (blank spacer)
    c2=ws2.cell(row=r,column=24,value=""); c2.fill=fill(bg); c2.border=bdr()

    # Notes / Status col Y
    status_color = "166534" if status=="Posted" else "666666"
    c2=ws2.cell(row=r,column=25,value=status)
    c2.font=fnt(sz=9,it=True,color=status_color); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(h="left")
    rh(ws2,r,20)

# Benchmark row
r=12
ws2.merge_cells(f"A{r}:G{r}")
c2=ws2[f"A{r}"]; c2.value="BASELINE BENCHMARK (Jan–Apr 2026, 84 reels, 19k views)"
c2.font=fnt(bold=True,sz=8,color=WHITE); c2.fill=fill(MID); c2.border=bdr(); c2.alignment=al(h="left")
for col,val,fmt in [(8,226,"#,##0"),(9,1.36,"#,##0"),(10,0.71,"#,##0"),
                    (11,"—",None),(12,"—",None),(13,"—",None),(14,1.36,"#,##0"),(15,0.71,"#,##0"),
                    (16,"—",None),(17,"—",None),
                    (18,"3.6%",None),(19,"0.6%",None),(20,"0.3%",None),(21,"0.05%",None),(22,"0.16%",None),(23,"—",None)]:
    c2=ws2.cell(row=r,column=col,value=val)
    c2.font=fnt(sz=8,color=WHITE); c2.fill=fill(MID); c2.border=bdr(); c2.alignment=al()
    if fmt: c2.number_format=fmt
rh(ws2,r,18)

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 3 — CAROUSEL TRACKER
# Cols: A# B:Title C:BasedOn D:Slides E:Date F:Status
#       G:PredSaves H:PredShares I:ActReach J:ActSaves K:ActShares L:ActComments M:Swipe%
#       N:SaveRate O:ShareRate P:CommentRate Q:Notes
# ═════════════════════════════════════════════════════════════════════════════
ws3 = wb.create_sheet("Carousel Tracker")
ws3.freeze_panes = "B2"
ws3.sheet_view.showGridLines = False

car_widths = [(1,4),(2,36),(3,28),(4,7),(5,13),(6,11),(7,12),(8,12),
              (9,12),(10,12),(11,12),(12,14),(13,10),(14,9),(15,9),(16,9),(17,30)]
for col,width in car_widths: w(ws3,col,width)

ws3.merge_cells("A1:Q1")
c2=ws3["A1"]; c2.value="CAROUSEL TRACKER — @caffinedfounder  |  Post carousels 1–2 weeks after the corresponding reel  |  Blue = enter after posting"
c2.font=fnt(bold=True,sz=9,color=WHITE); c2.fill=fill(CAR_H); c2.alignment=al(h="left"); rh(ws3,1,20)

CAR_COLS = [(1,"#"),(2,"Carousel Title"),(3,"Based On (Reel)"),(4,"Slides"),(5,"Scheduled Date"),
            (6,"Status"),(7,"Pred.\nSaves"),(8,"Pred.\nShares"),
            (9,"Actual\nReach"),(10,"Actual\nSaves"),(11,"Actual\nShares"),(12,"Actual\nComments"),(13,"Swipe\nThru %"),
            (14,"Save\nRate"),(15,"Share\nRate"),(16,"Comment\nRate"),(17,"Notes")]
for col,label in CAR_COLS:
    hcell(ws3,2,col,label,bg=CAR_H,sz=8); rh(ws3,2,28)

for i,car in enumerate(CAROUSELS):
    r=3+i; bg=alt(i)
    title,based,slides,date,*_ = car
    pred_saves = round(slides*8)   # rough estimate: ~8 saves per slide quality
    pred_shares = round(slides*5)
    for col,val,fmt in [(1,i+1,"#,##0"),(2,title,None),(3,based,None),(4,slides,"#,##0"),
                        (5,date,None),(6,"Scheduled",None),(7,pred_saves,"#,##0"),(8,pred_shares,"#,##0")]:
        c2=ws3.cell(row=r,column=col,value=val)
        c2.font=fnt(sz=9,bold=(col==2)); c2.fill=fill(bg); c2.border=bdr()
        c2.alignment=al(h="left" if col==2 else "center")
        if fmt: c2.number_format=fmt

    for col in range(9,14):
        c2=ws3.cell(row=r,column=col); c2.fill=fill(INPUT_B); c2.border=bdr(); c2.alignment=al()
        c2.font=Font(name="Arial",sz=9,color="0000FF")
        if col==13: c2.number_format="0.0%"

    i_ref = f"I{r}"
    for col,formula,fmt in [
        (14,f'=IF({i_ref}="","",J{r}/{i_ref})',"0.00%"),
        (15,f'=IF({i_ref}="","",K{r}/{i_ref})',"0.00%"),
        (16,f'=IF({i_ref}="","",L{r}/{i_ref})',"0.00%"),
    ]:
        c2=ws3.cell(row=r,column=col,value=formula)
        c2.font=fnt(sz=9); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(); c2.number_format=fmt

    c2=ws3.cell(row=r,column=17,value=""); c2.font=fnt(sz=9,it=True); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(h="left")
    rh(ws3,r,20)

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 4 — CAPTION TRACKER
# Cols: A# B:Title C:BasedOn D:Quote(short) E:Intr F:Date G:Status
#       H:ActReach I:ActLikes J:ActComments K:ActSaves L:ActShares
#       M:LikeRate N:SaveRate O:ShareRate P:Notes
# ═════════════════════════════════════════════════════════════════════════════
ws4 = wb.create_sheet("Caption Tracker")
ws4.freeze_panes = "B2"
ws4.sheet_view.showGridLines = False

cap_widths = [(1,4),(2,26),(3,26),(4,40),(5,9),(6,13),(7,11),
              (8,12),(9,11),(10,13),(11,11),(12,11),(13,9),(14,9),(15,9),(16,30)]
for col,width in cap_widths: w(ws4,col,width)

ws4.merge_cells("A1:P1")
c2=ws4["A1"]; c2.value="CAPTION TRACKER — @caffinedfounder  |  Standalone quote/image posts  |  Blue = enter after posting"
c2.font=fnt(bold=True,sz=9,color=WHITE); c2.fill=fill(CAP_H); c2.alignment=al(h="left"); rh(ws4,1,20)

CAP_COLS = [(1,"#"),(2,"Caption Title"),(3,"Based On (Reel)"),(4,"Quote for Graphic"),(5,"Intr. #"),
            (6,"Scheduled Date"),(7,"Status"),
            (8,"Actual\nReach"),(9,"Actual\nLikes"),(10,"Actual\nComments"),(11,"Actual\nSaves"),(12,"Actual\nShares"),
            (13,"Like\nRate"),(14,"Save\nRate"),(15,"Share\nRate"),(16,"Notes")]
for col,label in CAP_COLS:
    hcell(ws4,2,col,label,bg=CAP_H,sz=8); rh(ws4,2,28)

for i,cap in enumerate(CAPTIONS):
    r=3+i; bg=alt(i)
    title,based,intr,date,quote,*_ = cap
    for col,val,fmt in [(1,i+1,"#,##0"),(2,title,None),(3,based,None),(4,quote,None),
                        (5,intr,None),(6,date,None),(7,"Scheduled",None)]:
        c2=ws4.cell(row=r,column=col,value=val)
        c2.font=fnt(sz=9,bold=(col==2)); c2.fill=fill(bg); c2.border=bdr()
        c2.alignment=al(h="left" if col in [2,3,4] else "center")
        if fmt: c2.number_format=fmt

    for col in range(8,13):
        c2=ws4.cell(row=r,column=col); c2.fill=fill(INPUT_B); c2.border=bdr(); c2.alignment=al()
        c2.font=Font(name="Arial",sz=9,color="0000FF")

    h_ref=f"H{r}"
    for col,formula,fmt in [
        (13,f'=IF({h_ref}="","",I{r}/{h_ref})',"0.00%"),
        (14,f'=IF({h_ref}="","",K{r}/{h_ref})',"0.00%"),
        (15,f'=IF({h_ref}="","",L{r}/{h_ref})',"0.00%"),
    ]:
        c2=ws4.cell(row=r,column=col,value=formula)
        c2.font=fnt(sz=9); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(); c2.number_format=fmt

    c2=ws4.cell(row=r,column=16,value=""); c2.font=fnt(sz=9,it=True); c2.fill=fill(bg); c2.border=bdr(); c2.alignment=al(h="left")
    rh(ws4,r,22)

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 5 — CONTENT CALENDAR
# ═════════════════════════════════════════════════════════════════════════════
ws5 = wb.create_sheet("Content Calendar")
ws5.freeze_panes = "A3"
ws5.sheet_view.showGridLines = False

cal_widths = [(1,5),(2,13),(3,26),(4,28),(5,10),(6,10),(7,11),(8,30),(9,38)]
for col,width in cal_widths: w(ws5,col,width)

ws5.merge_cells("A1:I1")
c2=ws5["A1"]; c2.value="CONTENT CALENDAR — @caffinedfounder  |  Apr 20–Jun 6 2026  |  24 posts: 9 Reels (Mon/Wed/Fri) · 6 Carousels (Tue/Thu) · 9 Captions (Sat/Sun)"
c2.font=fnt(bold=True,sz=9,color=WHITE); c2.fill=fill(DARK); c2.alignment=al(h="left"); rh(ws5,1,20)

for col,label in [(1,"#"),(2,"Date"),(3,"Title"),(4,"Content Type / Pillar"),(5,"Virality /60"),(6,"Intr. #"),(7,"Status"),(8,"Notes / Caption Line"),(9,"Source File")]:
    hcell(ws5,2,col,label,bg=MID,sz=8); rh(ws5,2,20)

# Build unified calendar — all content sorted by date
calendar = []
for i,r in enumerate(REELS):
    calendar.append(("Reel",r[1],r[0],r[2],r[3],r[5],r[9],"",r[10]))
for c in CAROUSELS:
    calendar.append(("Carousel",c[3],c[0],f"Based on: {c[1]}  ·  {c[2]} slides","—","—","Scheduled","",c[4]))
for c in CAPTIONS:
    calendar.append(("Caption",c[3],c[0],f"Based on: {c[1]}","—",c[2],"Scheduled",c[4][:60]+"…" if len(c[4])>60 else c[4],c[5]))

calendar.sort(key=lambda x: datetime.strptime(x[1], "%d %b %Y"))

for i,(ctype,date,title,detail,score,intr,status,note,source) in enumerate(calendar):
    r=3+i
    type_bg = {"Reel":REEL_H,"Carousel":CAR_H,"Caption":CAP_H}[ctype]
    row_bg = alt(i)
    c2=ws5.cell(row=r,column=1,value=i+1); c2.font=fnt(sz=9); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al()
    c2=ws5.cell(row=r,column=2,value=date); c2.font=fnt(sz=9); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al()
    c2=ws5.cell(row=r,column=3,value=title); c2.fill=fill(type_bg if ctype=="Reel" else row_bg)
    c2.font=fnt(bold=True,sz=9,color=WHITE if ctype!="Caption" else "000000"); c2.border=bdr(); c2.alignment=al(h="left")
    c2=ws5.cell(row=r,column=4,value=detail); c2.font=fnt(sz=8); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al(h="left")
    c2=ws5.cell(row=r,column=5,value=score); c2.font=fnt(bold=True,sz=9); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al()
    c2=ws5.cell(row=r,column=6,value=intr); c2.font=fnt(sz=9); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al()
    c2=ws5.cell(row=r,column=7,value=status); c2.font=fnt(sz=9,color="166534"); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al()
    c2=ws5.cell(row=r,column=8,value=note); c2.font=fnt(sz=8,it=True,color="555555"); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al(h="left")
    c2=ws5.cell(row=r,column=9,value=source); c2.font=fnt(sz=8,color="1D4ED8"); c2.fill=fill(row_bg); c2.border=bdr(); c2.alignment=al(h="left")
    rh(ws5,r,20)

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 6 — RANKINGS
# ═════════════════════════════════════════════════════════════════════════════
ws6 = wb.create_sheet("Rankings")
ws6.freeze_panes = "A3"
ws6.sheet_view.showGridLines = False

rnk_widths=[(1,6),(2,10),(3,28),(4,9),(5,22),(6,13),(7,11),(8,12),(9,11),(10,12),(11,30)]
for col,width in rnk_widths: w(ws6,col,width)

ws6.merge_cells("A1:K1")
c2=ws6["A1"]; c2.value="CONTENT RANKINGS — All 9 Reels ranked by virality score  ·  S-tier (55+) · A-tier (50–54) · B-tier (45–49) · C-tier (<45)"
c2.font=fnt(bold=True,sz=9,color=WHITE); c2.fill=fill(DARK); c2.alignment=al(h="left"); rh(ws6,1,20)

for col,label in [(1,"Rank"),(2,"Type"),(3,"Title"),(4,"Score\n/60"),(5,"Priority Tier"),
                  (6,"Post Date"),(7,"Music"),(8,"Pred.\nViews"),(9,"Pred.\nSaves"),(10,"Pred.\nShares"),(11,"Key Strength")]:
    hcell(ws6,2,col,label,bg=MID,sz=8); rh(ws6,2,28)

sorted_reels = sorted(enumerate(REELS), key=lambda x: -x[1][3])
TIER_COLORS = {"S":"7C3AED","A":"F0A500","B":"1E40AF","C":"6B7280"}
STRENGTHS = {
    "Humans Seek Patterns":      "Hook + Share trigger — familiar pain is universally relatable",
    "Kindest Person Most Broken":"Highest share + emotion spike — send-to-someone content",
    "You Exist Because of Me":   "Protagonist hook, strong confrontational energy",
    "Success Path Is Unique":    "Anti-course-seller angle — high founder audience resonance",
    "Have Bigger Problems":      "Polarising hook — strong comment trigger",
    "Life Is a Landscape":       "High rewatch factor — art metaphor rewards second view",
    "Face Boredom":              "Save-worthy — people screenshot for motivation",
    "I Love Your Style":         "Highest warmth — strong share via kindness angle",
    "Ask a Fish":                "Quiet intelligence — thinking-out-loud energy",
}
for rank,(orig_i,reel) in enumerate(sorted_reels):
    r=3+rank; bg=alt(rank)
    name,date,pillar,score,music,intr,pv,ps,psh,*_ = reel
    t=tier(score).split("—")[0].strip()
    tier_color=TIER_COLORS.get(t,"6B7280")
    for col,val,fmt,cell_bg in [
        (1,rank+1,"#,##0",None),(2,"Reel",None,REEL_H),(3,name,None,None),
        (4,score,"#,##0",None),(5,tier(score),None,None),(6,date,None,None),
        (7,music,None,None),(8,pv,"#,##0",None),(9,ps,"#,##0",None),(10,psh,"#,##0",None),
        (11,STRENGTHS.get(name,""),None,None),
    ]:
        c2=ws6.cell(row=r,column=col,value=val)
        c2.fill=fill(cell_bg if cell_bg else bg)
        c2.font=fnt(sz=9,bold=(col==3),color=WHITE if cell_bg else ("000000" if col!=5 else tier_color))
        c2.border=bdr(); c2.alignment=al(h="left" if col in [3,5,11] else "center")
        if fmt: c2.number_format=fmt
    rh(ws6,r,20)

# ═════════════════════════════════════════════════════════════════════════════
# SHEET 7 — HASHTAG LOG
# ═════════════════════════════════════════════════════════════════════════════
ws7 = wb.create_sheet("Hashtag Log")
ws7.freeze_panes = "A3"
ws7.sheet_view.showGridLines = False

for col,width in [(1,5),(2,13),(3,26),(4,22),(5,22),(6,22),(7,22),(8,22),(9,10),(10,20)]:
    w(ws7,col,width)

ws7.merge_cells("A1:J1")
c2=ws7["A1"]; c2.value="HASHTAG LOG — Track rotation to avoid repeating exact same 5 on consecutive posts  ·  Rule: never same combo back-to-back"
c2.font=fnt(bold=True,sz=9,color=WHITE); c2.fill=fill(DARK); c2.alignment=al(h="left"); rh(ws7,1,20)

for col,label in [(1,"#"),(2,"Post Date"),(3,"Title"),(4,"Hashtag 1\n(Large 500k–1M)"),(5,"Hashtag 2\n(Medium 50–500k)"),(6,"Hashtag 3\n(Medium 50–500k)"),(7,"Hashtag 4\n(Small <50k)"),(8,"Hashtag 5\n(Branded)"),(9,"Set"),(10,"Notes")]:
    hcell(ws7,2,col,label,bg=MID,sz=8); rh(ws7,2,30)

hashtags=[
    ("20 Apr","Humans Seek Patterns",  "#selfawareness","#firstprinciples","#healingjourney","#subliminalconditioning","#caffinedfounder","B"),
    ("22 Apr","Kindest Person",        "#kindness","#emotionalintelligence","#humanconnection","#gentlestrength","#caffinedfounder","C"),
    ("24 Apr","You Exist Because of Me","#protagonist","#radicalownership","#selforigin","#maincharacter","#caffinedfounder","D"),
    ("27 Apr","Success Path Is Unique","#entrepreneurmindset","#firstprinciples","#buildinpublic","#notemplate","#caffinedfounder","A"),
    ("29 Apr","Have Bigger Problems",  "#mindsetshift","#radicalgrowth","#selfawareness","#levelup","#caffinedfounder","B"),
    ("01 May","Life Is a Landscape",   "#philosophy","#resilience","#mindset","#emotionalindependence","#caffinedfounder","C"),
    ("04 May","Face Boredom",          "#discipline","#deepwork","#consistency","#boredomispower","#caffinedfounder","D"),
    ("06 May","I Love Your Style",     "#randomactsofkindness","#humanconnection","#bethechange","#spreadkindness","#caffinedfounder","A"),
    ("08 May","Ask a Fish",            "#firstprinciples","#problemsolving","#deepwork","#thinkdifferent","#caffinedfounder","A"),
]
for i,(date,name,h1,h2,h3,h4,h5,s) in enumerate(hashtags):
    r=3+i; bg=alt(i)
    for col,val in [(1,i+1),(2,date),(3,name),(4,h1),(5,h2),(6,h3),(7,h4),(8,h5),(9,s),(10,"")]:
        c2=ws7.cell(row=r,column=col,value=val)
        c2.font=fnt(sz=9,bold=(col==3)); c2.fill=fill(bg); c2.border=bdr()
        c2.alignment=al(h="left" if col in [3,4,5,6,7,8,10] else "center")
    rh(ws7,r,18)

# ── Save ─────────────────────────────────────────────────────────────────────
out = "D:/Content/CaffinedFounder/analytics/content-distribution-tracker.xlsx"
wb.save(out)
print(f"Saved: {out}")
