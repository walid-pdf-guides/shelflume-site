"""Generate free printable gift PDFs for Shelflume articles.
Usage: PYTHONPATH=.tools/pylibs python3 scripts/make_gift_pdfs.py
Outputs to public/downloads/. Brand: navy #17324a, teal #0f766e, gold #f4c95d, cream #fff8ec.
"""
import pathlib
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "downloads"
OUT.mkdir(parents=True, exist_ok=True)
NAVY, TEAL, GOLD, CREAM, INK = HexColor("#17324a"), HexColor("#0f766e"), HexColor("#f4c95d"), HexColor("#fff8ec"), HexColor("#34495c")
W, H = A4

def header(c, title, subtitle):
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(NAVY); c.rect(0, H - 38*mm, W, 38*mm, stroke=0, fill=1)
    c.setFillColor(GOLD); c.setFont("Helvetica-Bold", 13)
    c.drawString(15*mm, H - 14*mm, "SHELFLUME  ·  FREE PRINTABLE")
    c.setFillColor(white); c.setFont("Helvetica-Bold", 21)
    y = H - 24*mm
    for line in simpleSplit(title, "Helvetica-Bold", 21, W - 30*mm):
        c.drawString(15*mm, y, line); y -= 8*mm
    c.setFont("Helvetica", 11); c.setFillColor(HexColor("#cfe3ee"))
    c.drawString(15*mm, y - 1*mm, subtitle)
    c.setFillColor(INK); c.setFont("Helvetica", 9)
    c.drawCentredString(W/2, 12*mm, "shelflume-5d1.pages.dev  ·  Find the right book for every reader.")
    return H - 52*mm

def section(c, y, text):
    c.setFillColor(TEAL); c.setFont("Helvetica-Bold", 13)
    c.drawString(15*mm, y, text); return y - 7*mm

def lines(c, y, items, checkbox=False, gap=7.5*mm, size=11):
    c.setFillColor(INK); c.setFont("Helvetica", size)
    for it in items:
        if checkbox:
            c.setStrokeColor(TEAL); c.rect(15*mm, y - 1*mm, 4.5*mm, 4.5*mm, stroke=1, fill=0)
            x = 22*mm
        else:
            x = 15*mm
        for line in simpleSplit(it, "Helvetica", size, W - x - 15*mm):
            c.drawString(x, y, line); y -= 5.5*mm
        y -= gap - 5.5*mm
    return y

def bedtime():
    c = canvas.Canvas(str(OUT / "bedtime-routine-chart.pdf"), pagesize=A4)
    y = header(c, "Our Bedtime Routine Chart", "Tick each step together. Same order every night = calmer nights.")
    y = section(c, y, "Tonight I will...")
    y = lines(c, y, ["Put pyjamas on", "Brush my teeth", "Choose tonight's book", "Read together (lights low)", "Answer one question about the story", "Say goodnight to the room", "Lights out"], checkbox=True)
    y = section(c, y - 2*mm, "This week's bedtime books")
    y = lines(c, y, [f"{d}:  ________________________________________" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]], gap=8*mm)
    y = section(c, y - 2*mm, "One question to ask after the story")
    lines(c, y, ['"Which page would you like to live in tonight?"'], size=12)
    c.showPage(); c.save()

def kindness():
    c = canvas.Canvas(str(OUT / "kindness-activity-pack.pdf"), pagesize=A4)
    y = header(c, "Kindness Activity Pack", "For kindergarten classrooms and families. One kind act a day.")
    y = section(c, y, "5-day kindness challenge")
    y = lines(c, y, ["Day 1 - Notice: draw someone being kind.", "Day 2 - Include: invite someone new to play.", "Day 3 - Help: do one job without being asked.", "Day 4 - Thank: make a thank-you card.", "Day 5 - Repair: say sorry and fix one thing."], checkbox=True)
    y = section(c, y - 2*mm, "After the story, talk about...")
    y = lines(c, y, ["What was the kind moment in the book?", "How did the character feel before and after?", "What kind thing could happen in our class tomorrow?"])
    y = section(c, y - 2*mm, "Draw your kind moment here")
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 62*mm, W - 30*mm, 62*mm, 4*mm, stroke=1, fill=0)
    c.showPage(); c.save()

def bilingual():
    c = canvas.Canvas(str(OUT / "bilingual-word-hunt.pdf"), pagesize=A4)
    y = header(c, "Bilingual Word Hunt", "Arabic + English: find one word together after every story.")
    y = section(c, y, "How it works")
    y = lines(c, y, ["1. Read the story in the language that feels easiest tonight.", "2. Choose ONE Arabic word from the book.", "3. Hunt for it on the next pages. Say it out loud together.", "4. Draw it below and write it in both languages."])
    y = section(c, y - 2*mm, "My word of the day")
    y = lines(c, y, ["Arabic word:  ________________________________", "English meaning:  ________________________________", "I can use it in a sentence:  ________________________________"], gap=10*mm)
    y = section(c, y - 2*mm, "Draw it here")
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 58*mm, W - 30*mm, 58*mm, 4*mm, stroke=1, fill=0)
    y -= 68*mm
    y = section(c, y, "Two-minute follow-ups to rotate")
    lines(c, y, ["Teach a grown-up one Arabic sound.", "Label one object in the room in both languages.", "Ask the story's question in one language, answer in the other."], checkbox=True)
    c.showPage(); c.save()

if __name__ == "__main__":
    bedtime(); kindness(); bilingual()
    print("gift PDFs:", sorted(p.name for p in OUT.glob("*.pdf")))
