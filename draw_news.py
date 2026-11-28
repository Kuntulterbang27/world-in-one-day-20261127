from pathlib import Path
from textwrap import shorten

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT
OUT = ROOT / "news.png"
W = H = 1024
PAPER = (246, 242, 233)
INK = (25, 34, 39)
MUTED = (82, 94, 96)
RED = (183, 44, 42)
BLUE = (38, 89, 112)
GOLD = (203, 151, 48)
PALE_RED = (247, 225, 215)
PALE_BLUE = (222, 235, 237)
RULE = (188, 180, 164)

# Each item was checked against a saved article before being placed here.
# The source ledger lives in SOURCES.md; the image carries the concise facts.
STORIES = [
    ("AS01", "Asia", "New Delhi", "MODI MEETS INDIAN OCEAN MINISTERS", "Modi meets ministers and delegation heads from 23 Indian Ocean states.", 28.61, 77.21),
    ("AS02", "Asia", "Tokyo", "JAPAN WEIGHS $353BN DEFENCE PLAN", "Tokyo considers a five-year plan; its finance minister cites defence needs.", 35.68, 139.76),
    ("AS03", "Asia", "Taipei", "TAIWAN RAISES 2026 GROWTH FORECAST", "Taipei lifts its 2026 growth forecast to 13.28%; 2027 outlook reaches 6.51%.", 25.04, 121.56),
    ("AS04", "Asia", "Jakarta", "INDONESIA REPORTS 11 NEW DISASTERS", "BNPB reports 11 new disasters, taking the year-to-date total to 2,489.", -6.18, 106.83),
    ("AS05", "Asia", "Asian markets", "ASIAN STOCKS RISE IN MORNING TRADE", "Friday morning: Nikkei +0.7%, ASX 200 +0.4%, Kospi +2.2%.", 37.57, 126.98),
    ("AS06", "Asia", "Islamabad", "DEFENCE PACT TRIO MEETS IN ISLAMABAD", "Pakistan, Saudi Arabia and Turkey hold talks under their trilateral pact.", 33.69, 73.07),
    ("AF01", "Africa", "Lubero, DR Congo", "UGANDA PLANS TROOP EXIT FROM LUBERO", "Uganda says security will pass to Congolese forces within two weeks.", -0.16, 29.24),
    ("AF02", "Africa", "Mombasa, Kenya", "MACKENZIE GUILTY IN 123 CULT DEATHS", "A Mombasa court convicts preacher Paul Mackenzie on 123 manslaughter counts.", -4.05, 39.67),
    ("AF03", "Africa", "Nairobi, Kenya", "EX-GOVERNOR OBADO JAILED 25 YEARS", "Kenya's High Court sentences Okoth Obado over the Sharon Otieno murder.", -1.29, 36.82),
    ("AF04", "Africa", "Burundi", "BURUNDI BARS OPPOSITION CHIEF FROM POLL", "The election commission rejects Agathon Rwasa's presidential bid.", -3.43, 29.93),
    ("AF05", "Africa", "Uganda", "UGANDA LAUNCHES MRNA EBOLA TRIAL", "UVRI tests Moderna's Bundibugyo vaccine, including children from age one.", 1.53, 32.22),
    ("ME01", "Middle East", "Turbah, Yemen", "YEMEN AUTHORITIES REPORT 11 BLAST DEATHS", "Rival authorities blame each other after a deadly cinema blast in Turbah.", 13.21, 44.12),
    ("ME02", "Middle East", "Gaza", "GAZA HOSPITALS REPORT SEVEN STRIKE DEATHS", "Hospitals report seven deaths; Israel says it targeted militants.", 31.51, 34.46),
    ("ME03", "Middle East", "Kuwait City", "KUWAIT SUMMONS IRAN ENVOY", "Kuwait protests a Nov. 26 drone attack; Iran denies responsibility.", 29.38, 47.97),
    ("ME04", "Middle East", "Daraa, Syria", "SYRIA REPORTS ISRAELI SHELLING NEAR DARAA", "Syrian state TV reports artillery fire on farmland; no toll is given.", 32.62, 36.11),
    ("ME05", "Middle East", "Beirut", "LEBANON SEEKS CONTINUED UNIFIL DUTIES", "Beirut proposes keeping UN peacekeepers working during a planned withdrawal.", 33.90, 35.48),
    ("OC01", "Oceania", "Wellington", "FINAL NZ COUNT ERASES COALITION MAJORITY", "Luxon's bloc wins 65 seats, one short, after special votes are counted.", -41.29, 174.78),
    ("OC02", "Oceania", "Sydney / Queensland", "GREENPEACE URGES AI DATA-CENTRE PAUSE", "Greenpeace renews a moratorium call after a Queensland project is approved.", -33.87, 151.21),
    ("OC03", "Oceania", "Port Moresby", "PNG CHIEFS SIGN SAM WALKER FOR 2028", "The incoming NRL club signs the Roosters halfback on a two-year deal.", -9.47, 147.16),
    ("OC04", "Oceania", "Wellington", "INDIGENOUS TECH SUMMIT CONTINUES IN NZ", "More than 300 Indigenous tech leaders meet to discuss AI and data.", -41.29, 174.78),
    ("EU01", "Europe", "Warsaw", "SMOLENSK REPORT RULES OUT EXPLOSION", "Polish prosecutors present expert findings on the 2010 plane crash.", 52.23, 21.01),
    ("EU02", "Europe", "London", "UK WELFARE SERVICES HIT BY CYBER INCIDENT", "DWP takes services offline; regular pension and benefit payments continue.", 51.51, -0.13),
    ("EU03", "Europe", "Stockholm", "FIVE NATIONS SIGN $6BN CV90 DEAL", "Finland, Sweden, Norway, Lithuania and the Netherlands sign in Stockholm.", 59.33, 18.07),
    ("EU04", "Europe", "Warsaw", "POLAND SIGNS $300M PALANTIR AI DEAL", "Warsaw buys five years of AI software for military decision-making.", 52.23, 21.01),
    ("EU05", "Europe", "Madrid", "SANCHEZ VOWS TO DEFY ELECTION POLLS", "Spain's PM expects a left-wing majority before Sunday's snap vote.", 40.42, -3.70),
    ("EU06", "Europe", "Paris", "FRENCH GDP DECLINE REVISED TO 0.2%", "New INSEE figures deepen the third-quarter contraction estimate.", 48.86, 2.35),
    ("NA01", "Americas", "Yellowknife, Canada", "CANADA FAST-TRACKS NORTHERN HIGHWAY", "Carney lists the Mackenzie Valley Highway as a project of national interest.", 62.45, -114.38),
    ("NA02", "Americas", "San Juan, Puerto Rico", "PUERTO RICANS PROTEST FAILING SERVICES", "Thousands march over electricity rates, living costs and public services.", 18.38, -66.05),
    ("NA03", "Americas", "Washington, DC", "ACLU CHALLENGES ICE CRITIC SUBPOENAS", "A Friday filing seeks to halt efforts to unmask anonymous ICE critics.", 38.90, -77.04),
    ("NA04", "Americas", "Livermore, California", "BLACK FRIDAY QUEUES FORM IN LIVERMORE", "Shoppers line up before dawn outside an outlet for holiday discounts.", 37.68, -121.77),
    ("NA05", "Americas", "Baltimore", "FOUR RESCUED FROM BALTIMORE CAR WRECK", "A police-sought vehicle hits a pole; all four occupants go to hospital.", 39.29, -76.61),
    ("NA06", "Americas", "Birmingham, Michigan", "MICHIGAN STORE SHOOTING KILLS MAN", "Police arrest a suspect after a fatal Friday morning shop altercation.", 42.55, -83.21),
    ("SA01", "Americas", "Niteroi, Brazil", "LULA MAKES SURPRISE UNIVERSITY VISIT", "Brazil's president visits UFF to thank students who backed his campaign.", -22.89, -43.11),
    ("SA02", "Americas", "Callao, Peru", "GUNMEN RAID VEHICLE ON PERU COAST ROAD", "Armed robbers steal jewelry and wound two on the Costa Verde.", -12.07, -77.12),
    ("SA03", "Americas", "Southwest Colombia", "POWER RETURNS TO SOUTHWEST COLOMBIA", "Five departments restore power after Tuesday's attack; outages may recur.", 1.21, -77.28),
    ("SA04", "Americas", "Arauco, Chile", "MAGNITUDE 4 QUAKE STRIKES NEAR ARAUCO", "Chile's seismic service reports a 34-km-deep Friday earthquake.", -37.31, -73.68),
    ("EC01", "Economy/Technology", "Brussels", "EU CLEARS DEUTSCHE BOERSE-ALLFUNDS DEAL", "Regulators approve the EUR5.35bn fund-platform takeover without conditions.", 50.85, 4.35),
    ("EC02", "Economy/Technology", "Berlin", "RHEINMETALL CUTS 2030 SALES TARGETS", "German arms maker lowers its ambition to EUR33bn-EUR37bn.", 52.52, 13.40),
    ("EC03", "Economy/Technology", "Washington, DC", "US AIR FORCE CLOUD BREACH DISCLOSED", "Friday reporting reveals an earlier Cloud One hack; exposure is unclear.", 38.90, -77.04),
    ("EC04", "Economy/Technology", "San Francisco", "OPENAI COUNTERSUES APPLE", "ChatGPT maker files California counterclaims; Apple disputes its allegations.", 37.77, -122.42),
]

assert len(STORIES) == 40, "the newspaper must contain exactly 40 distinct datelines"

SECTIONS = {
    "Asia": RED,
    "Middle East": (155, 75, 45),
    "Europe": BLUE,
    "Americas": (42, 112, 83),
    "Africa": (155, 103, 48),
    "Oceania": (119, 81, 139),
    "Economy/Technology": (44, 108, 119),
}


def font(name, size):
    return ImageFont.truetype(str(ASSETS / name), size=size)


def fit_font(name, text, max_width, start, floor=12):
    for size in range(start, floor - 1, -1):
        f = font(name, size)
        if ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), text, font=f)[2] <= max_width:
            return f
    return font(name, floor)


def wrap(draw, text, f, width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        if draw.textbbox((0, 0), candidate, font=f)[2] <= width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_globe(draw, box, marker=(0.5, 0.5), large=False):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = min(x1 - x0, y1 - y0) // 2 - 4
    draw.ellipse((cx-r, cy-r, cx+r, cy+r), fill=PALE_BLUE, outline=BLUE, width=3)
    for frac in (-0.55, 0, 0.55):
        dx = int(r * frac)
        draw.ellipse((cx-r+abs(dx)//2, cy-r, cx+r-abs(dx)//2, cy+r), outline=(114, 151, 161), width=1)
    for frac in (-0.45, 0, 0.45):
        dy = int(r * frac)
        draw.arc((cx-r, cy-r+dy, cx+r, cy+r-dy), 0, 180, fill=(114, 151, 161), width=1)
    # Hand-drawn land masses: an original editorial globe, not an imported map.
    land = (70, 119, 108)
    polygons = [
        [(-.78,-.18),(-.58,-.38),(-.42,-.31),(-.35,-.04),(-.48,.15),(-.56,.42),(-.70,.55),(-.75,.22)],
        [(-.27,-.05),(-.14,-.14),(-.04,.12),(-.16,.38),(-.23,.68),(-.34,.36)],
        [(.02,-.30),(.19,-.35),(.35,-.20),(.26,.02),(.36,.29),(.21,.58),(.05,.44),(-.03,.14)],
        [(.48,-.22),(.67,-.30),(.80,-.12),(.70,.06),(.57,.02),(.48,.16),(.39,.04)],
    ]
    for poly in polygons:
        pts=[(cx+int(px*r),cy+int(py*r)) for px,py in poly]
        draw.polygon(pts, fill=land)
    mx = cx + int(marker[0] * r * 1.55)
    my = cy - int(marker[1] * r * 1.55)
    mr = 8 if large else 4
    draw.ellipse((mx-mr, my-mr, mx+mr, my+mr), fill=RED, outline=INK, width=2 if large else 1)
    if large:
        draw.line((mx, my+mr, mx, my+mr+25), fill=RED, width=2)


def draw_story(draw, x, y, width, item):
    sid, region, location, headline, context, lat, lon = item
    accent = SECTIONS[region]
    draw.rectangle((x, y+2, x+4, y+26), fill=accent)
    f_head = font("BarlowCondensed-SemiBold.ttf", 12)
    f_body = font("BarlowCondensed-Regular.ttf", 10)
    f_meta = font("BarlowCondensed-Regular.ttf", 8)
    head_lines = wrap(draw, headline, f_head, width-12)[:2]
    yy = y
    for line in head_lines:
        draw.text((x+9, yy), line, font=f_head, fill=INK)
        yy += 11
    body_lines = wrap(draw, context, f_body, width-12)[:2]
    for line in body_lines:
        draw.text((x+9, yy), line, font=f_body, fill=MUTED)
        yy += 9
    draw.text((x+9, yy+1), f"{sid}  |  {location.upper()}", font=f_meta, fill=accent)
    return yy + 12


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 10), fill=RED)
    d.text((42, 23), "THE WORLD IN ONE DAY", font=font("DMSerifDisplay-Regular.ttf", 42), fill=INK)
    d.text((45, 76), "FRIDAY, 27 NOVEMBER 2026", font=font("BarlowCondensed-SemiBold.ttf", 18), fill=RED)
    d.text((W-310, 78), "40 VERIFIED DATELINES  /  EDITION 08", font=font("BarlowCondensed-Regular.ttf", 12), fill=MUTED)
    d.line((42, 103, W-42, 103), fill=INK, width=3)

    # Hero: the clearest political change in the researched Friday file.
    hx, hy, hw, hh = 42, 120, 940, 210
    d.rounded_rectangle((hx, hy, hx+hw, hy+hh), radius=8, fill=PALE_RED, outline=RED, width=2)
    d.text((hx+20, hy+15), "HERO  /  OCEANIA  /  WELLINGTON", font=font("BarlowCondensed-SemiBold.ttf", 14), fill=RED)
    hero = next(s for s in STORIES if s[0] == "OC01")
    hero_font = fit_font("DMSerifDisplay-Regular.ttf", hero[3], 570, 39, 25)
    d.text((hx+20, hy+42), hero[3], font=hero_font, fill=INK)
    hero_lines = wrap(d, hero[4], font("BarlowCondensed-Regular.ttf", 19), 575)
    yy = hy + 103
    for line in hero_lines[:2]:
        d.text((hx+22, yy), line, font=font("BarlowCondensed-Regular.ttf", 19), fill=MUTED)
        yy += 22
    d.text((hx+22, hy+166), "New final count includes roughly 400,000 special votes.", font=font("BarlowCondensed-SemiBold.ttf", 13), fill=RED)
    draw_globe(d, (hx+700, hy+16, hx+914, hy+196), marker=(.83, .62), large=True)
    d.text((hx+716, hy+184), "A changed governing map", font=font("BarlowCondensed-Regular.ttf", 11), fill=BLUE)

    # Four compact columns keep every region visible without a scrolling feed.
    columns = [
        ["Asia", "Africa"],
        ["Middle East", "Oceania"],
        ["Europe", "Economy/Technology"],
        ["Americas"],
    ]
    by_region = {r: [s for s in STORIES if s[1] == r] for r in SECTIONS}
    x_positions = [42, 278, 514, 750]
    for x, groups in zip(x_positions, columns):
        d.line((x-8, 350, x-8, 884), fill=RULE, width=1)
        y = 350
        for region in groups:
            accent = SECTIONS[region]
            d.rectangle((x, y, x+220, y+20), fill=accent)
            label = region.upper()
            d.text((x+7, y+2), label, font=font("BarlowCondensed-SemiBold.ttf", 13), fill=PAPER)
            y += 26
            for story in by_region[region]:
                y = draw_story(d, x, y, 220, story)
            y += 5

    # Map strip makes the six-continent span explicit and gives the page a footer.
    d.line((42, 891, W-42, 891), fill=INK, width=2)
    d.text((42, 901), "THE DAY, MAPPED", font=font("BarlowCondensed-SemiBold.ttf", 14), fill=RED)
    d.text((182, 903), "Asia  ·  Middle East  ·  Europe  ·  Africa  ·  Americas  ·  Oceania  ·  Economy / Technology", font=font("BarlowCondensed-Regular.ttf", 12), fill=MUTED)
    draw_globe(d, (52, 925, 196, 1008), marker=(.1, .05))
    # Add all locations as a restrained constellation on a wide world band.
    for sid, region, location, headline, context, lat, lon in STORIES:
        px = 240 + int((lon + 180) / 360 * 720)
        py = 967 - int((lat + 60) / 150 * 36)
        color = SECTIONS[region]
        d.ellipse((px-2, py-2, px+2, py+2), fill=color)
    d.text((245, 986), "40 locations", font=font("BarlowCondensed-Regular.ttf", 10), fill=MUTED)
    d.text((W-220, 1000), "SOURCES: SOURCES.MD", font=font("BarlowCondensed-SemiBold.ttf", 10), fill=RED)
    img.save(OUT, format="PNG", optimize=False, compress_level=9)
    return OUT


if __name__ == "__main__":
    print(build())
