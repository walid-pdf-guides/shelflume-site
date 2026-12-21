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


def arabic_tracker():
    c = canvas.Canvas(str(OUT / "arabic-letter-quest-tracker.pdf"), pagesize=A4)
    y = header(c, "Arabic Letter Quest Tracker", "Tick each letter three times: say it, write it, find it in a word.")
    y = section(c, y, "My 15-minute routine")
    y = lines(c, y, ["Say it (2 min): name + sound + a word I know.", "Watch it (3 min): draw it big, starting from the right.", "Do the page (7 min): colour, trace, copy, hunt.", "Prove it (3 min): write it once or teach a grown-up."], checkbox=True)
    y = section(c, y - 2*mm, "Letters I have mastered (write the letter, tick the three boxes)")
    rows=[f"{i}.  ______    say [ ]   write [ ]   find in a word [ ]" for i in range(1,15)]
    y = lines(c, y, rows, gap=7*mm, size=10)
    y = section(c, y - 2*mm, "Dot families to watch")
    lines(c, y, ["Baa / Taa / Thaa - same shape, different dots.", "Jeem / Haa / Khaa - check the dot before you read."])
    c.showPage(); c.save()

def dinosaur():
    c = canvas.Canvas(str(OUT / "dinosaur-detective-sheet.pdf"), pagesize=A4)
    y = header(c, "Dinosaur Detective Sheet", "For curious 5-year-olds: evidence first, roaring second.")
    y = section(c, y, "Today's dinosaur")
    y = lines(c, y, ["Name:  ________________________________________", "How to say it:  ________________________________________", "Plant-eater or meat-eater?  ____________________", "My evidence (teeth, claws, body):  ____________________", "As big as:  ________________________________________", "One question scientists still ask:  ____________________"], gap=10*mm)
    y = section(c, y - 2*mm, "Draw your dinosaur here")
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 62*mm, W - 30*mm, 62*mm, 4*mm, stroke=1, fill=0)
    y -= 70*mm
    y = section(c, y, "Detective questions")
    lines(c, y, ["What would it need to live near our home?", "Which dinosaur would you invite to school? What rules?"], checkbox=True)
    c.showPage(); c.save()

def bilingual_planner():
    c = canvas.Canvas(str(OUT / "bilingual-read-aloud-planner.pdf"), pagesize=A4)
    y = header(c, "Bilingual Read-Aloud Planner", "Protect the home language: best slot, short and joyful, most nights.")
    y = section(c, y, "Our week")
    y = lines(c, y, ["Mon - Home-language book:  ____________________", "Tue - Home-language book:  ____________________", "Wed - Child's choice, any language:  ____________________", "Thu - Home-language book:  ____________________", "Fri - Home-language book:  ____________________", "Sat - Library / longer chapter:  ____________________", "Sun - Retell a favourite from the pictures:  ____________________"], gap=9*mm)
    y = section(c, y - 2*mm, "Two-minute follow-up (tick one each day)")
    y = lines(c, y, ["Word hunt: find one home-language word together.", "Teach a grown-up the funny word from the book.", "Ask the story question in one language, answer in the other.", "Draw the favourite scene, label one thing in each language."], checkbox=True)
    y = section(c, y - 2*mm, "Questions that invite talk, not tests")
    lines(c, y, ['"Which page would you live in?"', '"What happens after the last page?"', '"What would Grandma say about this character?"'])
    c.showPage(); c.save()


def romantic_tracker():
    c = canvas.Canvas(str(OUT / "romantic-suspense-series-tracker.pdf"), pagesize=A4)
    y = header(c, "Romantic Suspense Series Tracker", "One line per book: couple, case, verdict. Binge without the blur.")
    y = section(c, y, "Series I am reading:  ______________________________")
    rows=[f"{i}. Couple: ______________  Case: ______________  Verdict: __________" for i in range(1,11)]
    y = lines(c, y, rows, gap=9*mm, size=10)
    y = section(c, y - 2*mm, "My binge rules")
    lines(c, y, ["Commit to three books before judging a series.", "Alternate heavy and light.", "Stop at a natural seam: a wedding, a closed case, a trilogy end."], checkbox=True)
    c.showPage(); c.save()

def clean_checklist():
    c = canvas.Canvas(str(OUT / "clean-suspense-reading-checklist.pdf"), pagesize=A4)
    y = header(c, "Clean Suspense Reading Checklist", "Note the register once, recommend confidently forever.")
    y = section(c, y, "For each book, note...")
    rows=[f"{i}. Title: __________________  Romance: closed-door [ ]  Faith: none/light/central  Danger: gentle/tense/dark" for i in range(1,8)]
    y = lines(c, y, rows, gap=11*mm, size=9)
    y = section(c, y - 2*mm, "Before I start a new author")
    lines(c, y, ["Cover copy says sweet / closed door / inspirational?", "First pages match the register I want?", "Violence level checked separately from romance level?"], checkbox=True)
    c.showPage(); c.save()

def librarian_tracker():
    c = canvas.Canvas(str(OUT / "librarian-detective-series-tracker.pdf"), pagesize=A4)
    y = header(c, "Librarian Detective Series Tracker", "Five bookish towns, never blurred together.")
    y = section(c, y, "Series on my shelf")
    rows=["Library Lover's (McKinlay) - Lindsey Norris, Briar Creek - I am on book: ____",
          "Aurora Teagarden (Harris) - Roe, Lawrenceton - I am on book: ____",
          "Cat in the Stacks (James) - Charlie + Diesel, Athena - I am on book: ____",
          "Magical Cats (Kelly) - Kathleen, Minnesota - I am on book: ____",
          "Lighthouse Library (Gates) - Lucy, Outer Banks - I am on book: ____"]
    y = lines(c, y, rows, gap=11*mm, size=10)
    y = section(c, y - 2*mm, "Clues I spotted before the sleuth")
    lines(c, y, [f"{i}.  ________________________________________" for i in range(1,6)], gap=9*mm)
    c.showPage(); c.save()

if __name__ == "__main__":
    bedtime(); kindness(); bilingual(); arabic_tracker(); dinosaur(); bilingual_planner(); romantic_tracker(); clean_checklist(); librarian_tracker()
    print("gift PDFs:", sorted(p.name for p in OUT.glob("*.pdf")))
