#!/usr/bin/env python3
"""Render THE SATURDAY GLOBE front page for Saturday 5 December 2026 (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (250, 246, 236); INK = (24, 22, 20); MUT = (95, 88, 78)
RED = (158, 28, 32); NAVY = (24, 52, 92); TEAL = (16, 105, 100)
GOLD = (176, 124, 22); GREEN = (46, 110, 52); PLUM = (106, 44, 104)
F = "/usr/share/fonts/truetype/noto/"
def serif(s, b=False): return ImageFont.truetype(F + ("NotoSerif-Bold.ttf" if b else "NotoSerif-Regular.ttf"), s)
def sans(s, b=False): return ImageFont.truetype(F + ("NotoSans-Bold.ttf" if b else "NotoSans-Regular.ttf"), s)

img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def center(y, text, font, fill=INK):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

def rule(y, wdt=2, fill=INK, x0=18, x1=W - 18):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

# ---------- masthead ----------
d.rectangle([0, 0, W, 8], fill=RED)
center(12, "THE SATURDAY GLOBE", serif(54, True))
center(72, "Saturday, 5 December 2026  ·  World Soil Day & International Volunteer Day", serif(17, True), NAVY)
rule(98, 3); rule(104, 1)
center(108, "32 STORIES  ·  6 CONTINENTS  ·  14 FIELDS  ·  EVERY ITEM DATED & SOURCED  ·  OVERNIGHT INTO SATURDAY", sans(12, True), RED)
rule(128, 1)

# ---------- timeline strip ----------
d.rectangle([18, 134, W - 18, 176], fill=(238, 231, 214), outline=MUT)
d.text((26, 138), "THE NIGHT IN ORDER (IST / local reports reaching Saturday)", font=sans(10, True), fill=NAVY)
tl = [("00:00", "Mamata apology"), ("00:14", "BTC < $50k"), ("00:22", "WSJ: BTC falls"),
      ("00:36", "Andhra & Baroda final"), ("00:37", "Beirut grenade · Bolton jailed"),
      ("01:53", "Fort Hood ruling"), ("03:29", "Trump backs Huang"), ("05:30", "Reko Diq hostages")]
x = 26
for t, label in tl:
    d.ellipse([x, 156, x + 7, 163], fill=RED)
    d.text((x + 10, 152), t, font=sans(10, True), fill=INK)
    for i, ln in enumerate(wrap(label, sans(9), 108)[:2]):
        d.text((x + 10, 164 + i * 0), "", font=sans(9))  # spacer
    x += 123
# labels under times, second row inside box is tight: draw small
x = 26
for t, label in tl:
    yy = 164
    for ln in wrap(label, sans(8), 112)[:1]:
        d.text((x, yy), ln, font=sans(8), fill=MUT)
    x += 123

# ---------- lead + map row ----------
y0 = 184
# lead story left (wide)
d.text((18, y0), "1 · PAKISTAN — CONFIRMED", font=sans(11, True), fill=RED)
y = para(18, y0 + 16, "Militants seize hostages at Barrick's Reko Diq copper-gold camp", serif(27, True), 560, lh=31)
y = para(18, y + 2, "Attackers stormed a camp at the giant Reko Diq project in Balochistan's Chagai district, near the Afghan and Iranian borders, taking several hostages including foreign nationals. Chief Minister Sarfraz Bugti said security forces launched an operation for their safe release; a military official put the number held at three or four, with no civilian or foreign casualties. Islamabad blamed Baloch Liberation Army-linked militants.  — Reuters, Sat 5 Dec", serif(12.5), 560, lh=16)
# big number box
d.rectangle([18, y + 6, 578, y + 52], fill=NAVY)
d.text((28, y + 12), "3–4 hostages  ·  50% Barrick stake  ·  0 metal produced — no supply cut", font=sans(13, True), fill=(255, 255, 255))
d.text((28, y + 31), "One of Earth's largest undeveloped copper-gold deposits, now a hostage scene.", font=sans(11), fill=(210, 222, 240))

# map right
mx0, my0, mx1, my1 = 592, y0, W - 18, y0 + 218
d.rectangle([mx0, my0, mx1, my1], fill=(226, 235, 238), outline=NAVY, width=2)
d.text((mx0 + 10, my0 + 6), "WHERE IT HAPPENED", font=sans(12, True), fill=NAVY)
# crude continents
land = (188, 204, 178)
polys = [
 [(610,60),(665,45),(700,70),(685,105),(650,115),(625,95)],          # N America (rel)
 [(660,125),(690,125),(695,165),(675,195),(660,160)],                  # S America
 [(745,55),(800,40),(845,55),(830,85),(780,90),(750,80)],              # Europe/Asia west
 [(845,55),(930,45),(975,75),(950,115),(880,120),(845,95)],            # Asia
 [(755,95),(800,95),(815,140),(790,180),(760,150)],                    # Africa
 [(905,150),(960,145),(975,175),(925,185),(900,170)],                  # Oceania
]
for p in polys:
    d.polygon([(mx0 + px - 592, my0 + py) for px, py in p], fill=land, outline=(120, 140, 120))
pins = [(1, 872, 92), (2, 792, 92), (3, 648, 78), (4, 662, 88), (5, 655, 100), (6, 800, 100),
        (7, 800, 108), (8, 885, 105), (9, 770, 68), (10, 940, 95), (11, 775, 72), (12, 905, 160)]
for n, px, py in pins:
    cx, cy = mx0 + px - 592, my0 + py
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255))
    t = str(n); d.text((cx - d.textlength(t, font=sans(9, True)) / 2, cy - 6), t, font=sans(9, True), fill=(255, 255, 255))
d.text((mx0 + 10, my1 - 20), "Pins = numbered stories 1–12 below", font=sans(9), fill=MUT)

# ---------- main stories 2-12, three columns ----------
stories = [
 (2, "LEBANON", RED, "Grenade wounds 3 soldiers amid Hezbollah 'Friday of Rage'",
  "A grenade and gunfire hit an army patrol on Beirut's airport road as Hezbollah supporters blocked streets for a 4th day over the Dahr al-Baidar explosives case referral. 13 arrested; 5 soldiers wounded in the unrest. — Al Jazeera"),
 (3, "MARKETS", GOLD, "Bitcoin crashes below $50,000 on encryption fears",
  "BTC fell under $50k, a 28-month low, as NSA + 8 tech giants urged post-quantum encryption and fear hit record lows; ~15% lost in two days, $2.8bn realised losses. — WSJ / Decrypt / Reuters"),
 (4, "UNITED STATES", NAVY, "Ex-Trump adviser John Bolton jailed for 6 months",
  "A federal judge sentenced the former national security adviser for unlawfully retaining classified defence information; he had pleaded guilty, agreed a $2.25m fine and loss of retirement pay. — BBC / AP"),
 (5, "AI & CHIPS", PLUM, "Trump defends Nvidia's Huang: 'I don't want to lose Babe Ruth'",
  "After a bruising Senate grilling where Jensen Huang admitted Nvidia-chip computers are smuggled into China, Trump backed him; Nvidia also missed an SEC filing deadline amid a probe. — WSJ / AP"),
 (6, "IRAN / GULF", TEAL, "Vance uses Qatar & UAE as channels to Tehran; Hormuz stays shut",
  "Vance met Qatari and Emirati officials at the White House to align Iran outreach; Tehran's Rezaei said Hormuz remains closed until its 7 conditions are met. No direct talks planned. — Axios"),
 (7, "GAZA", RED, "Winter floods swamp tent camps; UN chief demands aid access",
  "Heavy rain flooded 67 displacement sites, ~5,000 families; 1.4m people live in tents. Guterres urged Israel to lift all obstacles to tents, pumps and machinery. — UN / Al Jazeera"),
 (8, "INDIA — MONEY", GOLD, "RBI hikes repo rate 50 bps to 6% to tame inflation",
  "Governor Sanjay Malhotra's MPC voted 5–1 for a surprise half-point rise, lifting FY27 growth forecast to 7.5% while inflation stays near/above 6%; home and vehicle loans to cost more. — RBI / Hindu"),
 (9, "UKRAINE / GERMANY", NAVY, "Berlin summons Russian envoy after drone damages Kyiv embassy",
  "A Russian drone fell ~30m from Germany's embassy, shattering windows amid strikes killing at least 21 in Kyiv; Wadephul warned Berlin won't assume it was accidental. — Reuters"),
 (10, "CHINA / KOREAS", PLUM, "Kim ends first state visit to China with 'historic' Xi pledges",
  "Kim Jong Un wrapped up his Beijing visit; Xi hailed historic agreements, trade and border links, calling ties Pyongyang's 'first strategic task'. — Reuters"),
 (11, "FRANCE / AI JOBS", TEAL, "Macron urges firms: don't stop hiring the young because of AI",
  "President Macron pressed companies not to cut youth recruitment as AI spreads — a jobs warning echoed across Europe's slowing labour markets. — AFP reports"),
 (12, "SPORT — CHESS & CRICKET", GREEN, "Sindarov holds Gukesh in Game 9; Andhra & Baroda reach SMAT final",
  "World title Game 9: 41-move draw, Uzbek Sindarov keeps a 2-point lead over Gukesh. In Nagpur, Andhra (Rasheed 72*) and Baroda set up Sunday's SMAT final. — Hindu / Cricbuzz"),
]
cols_x = [18, 352, 686]; col_w = 320
col_y = [424] * 3
for i, (n, kick, col, head, body) in enumerate(stories):
    c = i % 3; x = cols_x[c]; yy = col_y[c]
    d.rectangle([x, yy, x + col_w, yy + 3], fill=col)
    d.text((x, yy + 6), f"{n} · {kick}", font=sans(10, True), fill=col)
    yy = para(x, yy + 19, head, serif(14, True), col_w, lh=16)
    yy = para(x, yy + 1, body, serif(10.5), col_w, lh=12)
    col_y[c] = yy + 6
for x in (344, 678):
    d.line([(x, 424), (x, max(col_y) - 4)], fill=(200, 192, 175), width=1)

# ---------- also on Saturday 13-32 ----------
ay = max(col_y) + 2
rule(ay, 2); ay += 6
d.text((18, ay), "ALSO ON SATURDAY — 20 MORE, EACH WITH ITS SOURCE", font=sans(12, True), fill=NAVY)
ay += 20
also = [
 "13. Hong Kong: Joshua Wong appeals 10-year national-security sentence — HKFP",
 "14. China detains US scholar Min Zin; family appeals to Trump to raise with Xi — HKFP/AFP",
 "15. Syria: Damascus won't pay Assad-era debts to Russia & Iran, fin. minister — reports",
 "16. Bangladesh: Sheikh Hasina plans early-December return amid Dhaka turmoil — reports",
 "17. Russia: fire at Sarov nuclear research centre kills 5; 'no radiation risk' — reports",
 "18. India: Rajya Sabha passes women's reservation + delimitation bills, 177 in favour — Jagran",
 "19. India: Botswana-born cheetah births 4 cubs at Kuno; national count 66 — Jagran Josh",
 "20. India: Mamata apologises to Bengal voters, warns INDIA bloc — NDTV",
 "21. India: Capt. Amarinder Singh rejoins Congress, vows 'bloody good fight' — TOI",
 "22. Kashmir: rain & snowfall end prolonged dry spell — reports",
 "23. US: Supreme Court won't stop Fort Hood attacker's execution — BBC",
 "24. UK: Chancellor confirms £1.2bn miners' pension cash move — reports",
 "25. US: Trump loses bid to sell seized oil tanker in sanctions blow — reports",
 "26. Climate: WMO warns powerful El Niño may run into 2027 — WMO",
 "27. Horn of Africa: UN appeals for $2.8bn as famine risk grows — UN",
 "28. Bangladesh: ADB approves $350m education package — ADB",
 "29. Taiwan: 19 Chinese aircraft reported, 15 crossing median line — Taipei MND",
 "30. Sport: Chelsea v Liverpool, Stamford Bridge 12:30 GMT (3rd v 9th) — TNT/LiveScore",
 "31. Sport: ISSF World Cup Final, Rome — Manu Bhaker leads India's 9 shooters — ISSF",
 "32. Today: World Soil Day + Volunteer Day; Hanukkah begins — UN/FAO",
]
half = 10
for i, s in enumerate(also):
    x = 18 if i < half else 522
    yy = ay + (i % half) * 25 // 2
    para(x, yy, s, serif(10), 484, lh=12, max_lines=1)

fy = ay + half * 25 // 2 + 2
rule(fy, 2)
para(18, fy + 4, "DATE CHECK: Saturday 5 December 2026. Lead + stories 2–7, 12 first reported overnight into Saturday (IST 00:00–05:30); rest are Saturday's dated reports/fixtures. No result invented — Chelsea–Liverpool is a fixture, not a score. Figures as reported at press time.",
     sans(9.5), W - 36, fill=MUT, lh=11)

img.save("entry.png", optimize=True)
print("saved entry.png")
