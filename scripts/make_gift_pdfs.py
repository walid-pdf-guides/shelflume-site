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

def ai_voice_checklist():
    c = canvas.Canvas(str(OUT / "ai-lesson-planning-voice-checklist.pdf"), pagesize=A4)
    y = header(c, "Voice-First Lesson Planning Checklist", "Let the tool draft the middle. Keep the objective, hook and voice yours.")
    y = section(c, y, "Mine to write first")
    y = lines(c, y, ["Objective: by the end, students will be able to ____________________", "Exit question that proves it: ____________________", "My hook / example from our class: ____________________"], gap=10*mm)
    y = section(c, y - 2*mm, "Five-step workflow (about 20 minutes)")
    y = lines(c, y, ["1. Objective + ending written by me (3 min)", "2. Generate the middle, with grade, time and class context (5 min)", "3. Replace the hook and one example with my own (5 min)", "4. Check every fact, answer and leveled text myself (5 min)", "5. Cut one thing - protect discussion time (2 min)"], checkbox=True)
    y = section(c, y - 2*mm, "Before it reaches my class")
    lines(c, y, ["No identifiable student data pasted into an unapproved tool", "School / district / board AI policy followed", "I could defend every line with my name on it"], checkbox=True)
    c.showPage(); c.save()

def discussion_cards():
    c = canvas.Canvas(str(OUT / "picture-book-discussion-question-cards.pdf"), pagesize=A4)
    y = header(c, "Picture Book Discussion Questions", "Pick two or three per reading. A conversation, never a quiz.")
    y = section(c, y, "Before reading")
    y = lines(c, y, ["What do you notice on the cover?", "What words in the title make you curious?", "Have you ever felt like the person on this cover looks?"], checkbox=True)
    y = section(c, y - 2*mm, "During reading")
    y = lines(c, y, ["What does the character want? What is in the way?", "What just changed? How can you tell?", "What do you think will happen? What makes you think so?", "The words say one thing - what does the picture say?"], checkbox=True)
    y = section(c, y - 2*mm, "After reading")
    lines(c, y, ["When did the feeling change? What happened right before?", "What choice did they make? What else could they have tried?", "Which page would you step into? What would you do there?", "What question would you ask the author or illustrator?"], checkbox=True)
    c.showPage(); c.save()

def small_town_paths():
    c = canvas.Canvas(str(OUT / "small-town-suspense-reading-paths.pdf"), pagesize=A4)
    y = header(c, "Small-Town Suspense Reading Paths", "Three fictional towns, never blurred together.")
    y = section(c, y, "My path and where I am")
    rows=["Secret-keeping town - Cowles, Tattered & Torn - I am on book: ____",
          "Secret-keeping town - Cowles, Lost & Found - I am on book: ____",
          "Sheriff + newcomer - Perry, Jamison Valley - I am on book: ____",
          "Bookish cozy break - librarian detective - I am on book: ____",
          "Hollow Creek (ours) - I am on book: ____"]
    y = lines(c, y, rows, gap=11*mm, size=10)
    y = section(c, y - 2*mm, "Before I start a new series")
    lines(c, y, ["Register checked: heat level and danger level suit me", "Read in order - town arcs accumulate", "Alternate heavy and light to finish long series"], checkbox=True)
    c.showPage(); c.save()

def christmas_eve_planner():
    c = canvas.Canvas(str(OUT / "christmas-eve-read-alouds-picture-books-december-24.pdf"), pagesize=A4)
    y = header(c, "Christmas Eve Read-Aloud Planner", "December 24: one funny favorite, one story with heart, one calm classic to close.")
    y = section(c, y, "Tonight's three-book arc")
    y = lines(c, y, ["1. Funny or familiar:  ________________________________", "2. Story with heart:  ________________________________", "3. Final classic:  ________________________________"], gap=10*mm)
    y = section(c, y - 2*mm, "Who reads what?")
    y = lines(c, y, ["Grown-up reads:  ________________________________", "Child joins in on:  ________________________________", "Older sibling reads:  ________________________________"], gap=10*mm)
    y = section(c, y - 2*mm, "Before the last book")
    y = lines(c, y, ["Pajamas on", "Teeth brushed", "Lights lowered", "One question about the story"], checkbox=True)
    y = section(c, y - 2*mm, "Remember this year")
    y = lines(c, y, ["The question my child asked:  ________________________", "The page we laughed at:  ________________________", "Next year we will read again:  ________________________"], gap=10*mm)
    c.showPage(); c.save()

def winter_activity_pack():
    c = canvas.Canvas(str(OUT / "winter-picture-books-preschoolers-snow-hibernation-cozy-nights.pdf"), pagesize=A4)
    y = header(c, "Winter Picture Book Activity Pack", "For ages 3-5: snow to notice, animals to sort, cozy nights to remember.")
    y = section(c, y, "Snow-day checklist (or a cold, bright day)")
    y = lines(c, y, ["Make three kinds of tracks", "Catch or count falling flakes for one minute", "Find something that changed outside", "Warm up with a drink and a story"], checkbox=True)
    y = section(c, y - 2*mm, "Over and under the snow: draw both worlds")
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 52*mm, W - 30*mm, 52*mm, 4*mm, stroke=1, fill=0)
    c.setFillColor(INK); c.setFont("Helvetica", 9)
    c.drawString(18*mm, y - 8*mm, "Above the snow: what can you see?")
    c.setStrokeColor(GOLD); c.line(15*mm, y - 28*mm, W - 15*mm, y - 28*mm)
    c.setFillColor(INK); c.drawString(18*mm, y - 34*mm, "Under the snow: who might be sleeping or hiding?")
    y -= 60*mm
    y = section(c, y, "Animal winter sort (say it, then draw one)")
    y = lines(c, y, ["Sleeps a lot:  ________________________________", "Stays active:  ________________________________", "Travels somewhere warmer:  ________________________________"], gap=9*mm)
    y = section(c, y - 2*mm, "Cozy-night reading log")
    lines(c, y, [f"{d}:  ________________________________________" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]], gap=8*mm)
    c.showPage(); c.save()

def bookshop_bakery_tracker():
    c = canvas.Canvas(str(OUT / "cozy-mysteries-set-in-bookshops-and-bakeries.pdf"), pagesize=A4)
    y = header(c, "Bookshop & Bakery Cozy Tracker", "Six counters, six towns, never blurred together. Read in order.")
    y = section(c, y, "Series on my shelf")
    rows=["Secret, Book & Scone (Adams) - Nora, Miracle Springs - I am on book: ____",
          "Booktown (Barrett) - Tricia, Stoneham - I am on book: ____",
          "Scottish Bookshop (Shelton) - Delaney, Edinburgh - I am on book: ____",
          "Bakeshop (Alexander) - Jules, Ashland - I am on book: ____",
          "Cupcake Bakery (McKinlay) - Mel & Angie, Scottsdale - I am on book: ____",
          "Hannah Swensen (Fluke) - Hannah, Lake Eden - I am on book: ____"]
    y = lines(c, y, rows, gap=11*mm, size=10)
    y = section(c, y - 2*mm, "My cozy rules")
    y = lines(c, y, ["Give a series two books before judging it.", "Read in order - friendships and romances accumulate.", "Note the recipe or book I want to try: ____________________"], checkbox=True)
    y = section(c, y - 2*mm, "Clues I spotted before the sleuth")
    lines(c, y, [f"{i}.  ________________________________________" for i in range(1,5)], gap=9*mm)
    c.showPage(); c.save()

def feelings_pack():
    c = canvas.Canvas(str(OUT / "picture-books-about-feelings-ages-3-5-calm-down-activities.pdf"), pagesize=A4)
    y = header(c, "Feelings & Calm-Down Pack", "For ages 3-5: name it, choose a calm-down, repair after the roar.")
    y = section(c, y, "Which color is my heart right now? (circle or color)")
    y = lines(c, y, ["Yellow = happy      Blue = sad      Red = angry", "Black = scared      Green = calm      Two colors at once is okay"], gap=9*mm, size=11)
    y = section(c, y - 2*mm, "Draw my feeling here")
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 48*mm, W - 30*mm, 48*mm, 4*mm, stroke=1, fill=0)
    y -= 56*mm
    y = section(c, y, "My three calm-down choices (practice when calm)")
    y = lines(c, y, ["Sophie spot: go to my cushion corner and rest.", "Rabbit quiet: sit close to a grown-up, no talking needed.", "Bear breath: smell the flower, blow out the candles."], checkbox=True)
    y = section(c, y - 2*mm, "After the roar, I can repair")
    lines(c, y, ["Say sorry in words or with a drawing.", "Fix one small thing.", "Ask: do you want a hug, or space?"], checkbox=True)
    c.showPage(); c.save()

def arabic_games_card():
    c = canvas.Canvas(str(OUT / "arabic-alphabet-games-to-play-at-home.pdf"), pagesize=A4)
    y = header(c, "Arabic Alphabet Games Card", "Six games, no worksheets. One a day, stop while it is still fun.")
    y = section(c, y, "The six games")
    y = lines(c, y, ["Letter Hunt - capture this week's letter around the home, say name + sound.",
                     "Dot Detective - show the dots with fingers: how many, above or below?",
                     "Sound Basket - fish out objects whose Arabic name starts with the sound.",
                     "Body Letters - make the letter shape with your whole body, then air-write it.",
                     "Kitchen Labels - five sticky-note words, said every time you use the object.",
                     "Story Hunt - find every target letter hiding in a favourite picture book."], checkbox=True, gap=8*mm, size=10)
    y = section(c, y - 2*mm, "Dot detective cheat sheet")
    y = lines(c, y, ["Baa 1 dot below / Taa 2 above / Thaa 3 above - same shape!",
                     "Jeem 1 dot inside / Haa no dot / Khaa 1 dot above.",
                     "Seen no dots / Sheen 3 dots above.  Saad no dot / Daad 1 dot above."], gap=8*mm, size=10)
    y = section(c, y - 2*mm, "Our week (tick each day)")
    lines(c, y, [f"{d}:  ____________________   letter of the week:  ______" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Weekend"]], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()

def protector_tracker():
    c = canvas.Canvas(str(OUT / "romantic-suspense-protector-hero-series-in-order.pdf"), pagesize=A4)
    y = header(c, "Protector Hero Series Tracker", "Five rosters of heroes. Start at book one, mark your place.")
    y = section(c, y, "Series on my shelf (start book - heat / darkness)")
    rows=["The Protectors (Barton) - This Side of Heaven - moderate / standard. I am on book: ____",
          "Heroes for Hire (McCoy) - Running for Cover - clean / genuine danger. I am on book: ____",
          "Troubleshooters (Brockmann) - The Unsung Hero - open-door / terrorism. I am on book: ____",
          "KGI (Banks) - The Darkest Hour - high-heat / intense. I am on book: ____",
          "Reynolds Protective (Sharp) - Archer - open-door / small town. I am on book: ____"]
    y = lines(c, y, rows, gap=11*mm, size=10)
    y = section(c, y - 2*mm, "My protector rules")
    y = lines(c, y, ["Start at book one - ensembles are built early.",
                     "One chapter calibrates heat and darkness honestly.",
                     "Alternate intensity: dark binge, then a clean or gentle one."], checkbox=True)
    y = section(c, y - 2*mm, "Favourite protector so far, and why")
    lines(c, y, ["______________________________________________________________",
                 "______________________________________________________________"], gap=10*mm)
    c.showPage(); c.save()

def space_explorer_log():
    c = canvas.Canvas(str(OUT / "space-books-curious-6-8-year-olds.pdf"), pagesize=A4)
    y = header(c, "Space Explorer Log", "For curious 6-8-year-olds: watch the Moon, learn the planets, ask big questions.")
    y = section(c, y, "Moonwatch: draw the Moon three times")
    y = lines(c, y, ["Night 1  date: __________   shape I saw:  ( draw in the box below )",
                     "Night 2  date: __________   what changed? ____________________",
                     "Night 3  date: __________   what changed? ____________________"], gap=9*mm, size=10)
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 34*mm, W - 30*mm, 34*mm, 4*mm, stroke=1, fill=0)
    y -= 42*mm
    y = section(c, y, "Planet order checklist (tick when you can say it by heart)")
    y = lines(c, y, ["Mercury - Venus - Earth - Mars", "Jupiter - Saturn - Uranus - Neptune",
                     "My favourite planet is ____________ because ____________________"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y, "Question parking lot (look one up together each week)")
    y = lines(c, y, [f"{i}.  ________________________________________" for i in range(1,4)], gap=8*mm, size=10)
    y = section(c, y, "Design your own rover")
    lines(c, y, ["Its name: ____________  It explores: ____________",
                 "Its special tool: ____________  It moves by: ____________"], gap=8*mm, size=10)
    c.showPage(); c.save()

def graphic_novel_tracker():
    c = canvas.Canvas(str(OUT / "graphic-novels-reluctant-readers-ages-8-12.pdf"), pagesize=A4)
    y = header(c, "Graphic Novel Series Tracker", "For ages 8-12: match the reader, stock the next volume, finish the series.")
    y = section(c, y, "Match the reader")
    y = lines(c, y, ["Needs laughs and speed: Dog Man, Cat Kid Comic Club, InvestiGators",
                     "Wants adventure: Hilo, then Amulet",
                     "Dragon or fantasy fan: Wings of Fire graphic novels",
                     "Wants real life: Smile, then New Kid"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y, "Series I am reading (tick each finished book)")
    rows=["Dog Man (Pilkey) - I am on book: ____   finished: [ ] [ ] [ ] [ ] [ ]",
          "Amulet (Kibuishi) - I am on book: ____   finished: [ ] [ ] [ ] [ ] [ ]",
          "Wings of Fire GN (Sutherland) - I am on book: ____   finished: [ ] [ ] [ ] [ ]",
          "My next series: ____________________  first book ready? [ ]"]
    y = lines(c, y, rows, gap=10*mm, size=10)
    y = section(c, y, "Draw your own panel: what happens next?")
    c.setStrokeColor(TEAL); c.roundRect(15*mm, y - 52*mm, W - 30*mm, 52*mm, 4*mm, stroke=1, fill=0)
    y -= 60*mm
    y = section(c, y, "My verdict (one line per book)")
    lines(c, y, [f"{i}.  ________________________________________" for i in range(1,4)], gap=8*mm, size=10)
    c.showPage(); c.save()

def quiz_quality_checklist():
    c = canvas.Canvas(str(OUT / "ai-tools-for-teachers-quizzes-worksheets-in-minutes.pdf"), pagesize=A4)
    y = header(c, "Quiz & Worksheet Quality Checklist", "Five minutes of checking before any AI-made quiz reaches students.")
    y = section(c, y, "The five-minute fairness check")
    y = lines(c, y, ["Answer every question yourself, cold - hesitation means rewrite.",
                     "Check the key against its one-line justification.",
                     "Hunt for a second defensible correct answer among distractors.",
                     "Vocabulary matches what I actually taught.",
                     "Reading load fits the subject - short stems, no decoration.",
                     "Names, examples and contexts are respectful and fair."], checkbox=True, gap=8*mm, size=10)
    y = section(c, y - 2*mm, "Copy-ready prompt starter")
    y = lines(c, y, ["Grade ___ . Source text: [paste your passage/notes].",
                     "Make ___ questions: ___ multiple choice, ___ short answer.",
                     "Avoid: topics not in the source. Include an answer key with",
                     "a one-line justification for each answer."], gap=8*mm, size=10)
    y = section(c, y - 2*mm, "Which tool for which job")
    y = lines(c, y, ["All-in-one bench (quiz, worksheet, exit ticket): MagicSchool",
                     "Quiz from a Doc, Slides or video already open: Brisk Teaching",
                     "Same text at several reading levels: Diffit",
                     "Live game-paced check + item report: Wayground"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y - 2*mm, "This week's checks (lesson - tool - checked?)")
    rows = [f"{d}: ______________________________  tool: __________  [ ]" for d in ["Mon", "Tue", "Wed", "Thu", "Fri"]]
    lines(c, y, rows, gap=9*mm, size=10)
    c.showPage(); c.save()

def reading_routine_tracker():
    c = canvas.Canvas(str(OUT / "15-minute-reading-routine-busy-parents.pdf"), pagesize=A4)
    y = header(c, "Our 15-Minute Reading Routine", "Small and daily beats long and occasional. Two minutes still counts.")
    y = section(c, y, "Our anchor (the event we read right after)")
    y = lines(c, y, ["We read right after: ______________________________________",
                     "The book waits at: ________________________________________"], gap=9*mm, size=11)
    y = section(c, y - 2*mm, "The routine in three parts")
    y = lines(c, y, ["5 min - Choose: child picks from 2-3 books in the stack.",
                     "5-8 min - Read: one picture book or one chapter.",
                     "2-5 min - Talk: one question, never a quiz."], checkbox=True, gap=8*mm, size=10)
    y = section(c, y - 2*mm, "Four-week streak (tick each day we read)")
    rows = [f"Week {w}:   Mon [ ]  Tue [ ]  Wed [ ]  Thu [ ]  Fri [ ]  Sat [ ]  Sun [ ]" for w in range(1, 5)]
    y = lines(c, y, rows, gap=9*mm, size=11)
    y = section(c, y - 2*mm, "One question after the story (pick one)")
    y = lines(c, y, ["Which page would you like to live in?",
                     "What should she/he do next?",
                     "Who in this book is most like you? Why?",
                     "What surprised you most?"], gap=8*mm, size=10)
    y = section(c, y - 2*mm, "Books we loved (title - one word verdict)")
    lines(c, y, [f"{i}. __________________________________  ____________" for i in range(1, 4)], gap=9*mm, size=10)
    c.showPage(); c.save()

def ramadan_eid_tracker():
    c = canvas.Canvas(str(OUT / "bilingual-arabic-english-books-ramadan-eid-kids.pdf"), pagesize=A4)
    y = header(c, "Ramadan & Eid Reading Tracker", "One story most nights: English, Arabic, or retold from the pictures.")
    y = section(c, y, "Our moon-phase reading log (tick each night we read)")
    rows = [f"Week {w}:  Mon [ ]  Tue [ ]  Wed [ ]  Thu [ ]  Fri [ ]  Sat [ ]  Sun [ ]" for w in range(1,5)]
    y = lines(c, y, rows, gap=9*mm, size=11)
    y = section(c, y-2*mm, "Bilingual word of the day")
    y = lines(c, y, ["Arabic word: ____________________  Say it: ____________________",
                     "English meaning: ________________________________________",
                     "Where we heard it (book / table / mosque): ____________________"], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Kindness and giving checklist")
    y = lines(c, y, ["Help prepare iftar or set the table.", "Share dates or food with a neighbour.",
                     "Give a coin or toy to charity together.", "Call or visit a grandparent or elder.",
                     "Make an Eid card for someone we love."], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Eid morning: our favourite book from the month")
    lines(c, y, ["Title: ________________________________________",
                 "The page we loved most: ________________________________________"], gap=9*mm, size=10)
    c.showPage(); c.save()

def small_town_binge_tracker():
    c = canvas.Canvas(str(OUT / "small-town-romance-series-to-binge-in-order.pdf"), pagesize=A4)
    y = header(c, "Small-Town Romance Binge Tracker", "Read in order: the neighbours are the reward.")
    y = section(c, y, "Heat-level key")
    y = lines(c, y, ["Sweet / clean: Sweet Magnolias, Chesapeake Shores",
                     "Warm open-door: Virgin River, Lucky Harbor, Fool's Gold",
                     "Spicy: Knockemout, Bellinger Sisters"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Series I am bingeing (tick each finished book)")
    rows = ["Virgin River (Carr) - I am on book: ____   [ ] [ ] [ ] [ ] [ ] [ ]",
            "Sweet Magnolias (Woods) - I am on book: ____   [ ] [ ] [ ] [ ] [ ]",
            "Knockemout (Score) - [ ] Never Got Over  [ ] Hide from Light  [ ] Left Behind",
            "My next town: ____________________  first book ready? [ ]"]
    y = lines(c, y, rows, gap=10*mm, size=10)
    y = section(c, y-2*mm, "Favourite couples, town by town")
    y = lines(c, y, [f"{i}. ____________________ + ____________________  (town: ____________)" for i in range(1,5)], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Binge rhythm")
    lines(c, y, ["Alternate long and short: a 20-book town, then a trilogy.",
                 "Commit to order for the first three books of any series."], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()

def new_year_goal_tracker():
    c = canvas.Canvas(str(OUT / "new-year-goal-setting-picture-books-kids.pdf"), pagesize=A4)
    y = header(c, "New Year Goal Tracker for Kids", "One small goal, one week at a time. Shrink it, never quit it.")
    y = section(c, y, "Wish or goal? Sort them (a goal has steps you can take)")
    y = lines(c, y, ["Wish: ________________________________________",
                     "Wish: ________________________________________",
                     "Goal: ________________________________________",
                     "Goal: ________________________________________"], gap=9*mm, size=10)
    y = section(c, y-2*mm, "My one small goal this week")
    y = lines(c, y, ["I will: ________________________________________",
                     "When? (after breakfast / before bed): ____________________",
                     "Who can help me? ________________________________________"], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Tick each day I tried")
    rows = [f"Week {w}:  Mon [ ]  Tue [ ]  Wed [ ]  Thu [ ]  Fri [ ]  Sat [ ]  Sun [ ]" for w in range(1,4)]
    y = lines(c, y, rows, gap=9*mm, size=11)
    y = section(c, y-2*mm, "Sunday review (with hot chocolate, not a verdict)")
    lines(c, y, ["It worked - renew it or grow it a little: [ ]",
                 "It slipped - shrink it to: ________________________________________",
                 "Someone I helped this week: ________________________________________"], gap=9*mm, size=10)
    c.showPage(); c.save()

def winter_break_bingo():
    c = canvas.Canvas(str(OUT / "winter-break-boredom-busters-book-based-activities-families.pdf"), pagesize=A4)
    y = header(c, "Winter Break Family Activity Bingo", "One activity a day. Five in a row wins the break.")
    y = section(c, y, "Bingo card (tick each square you finish)")
    y = lines(c, y, ["[ ] Blanket-fort read-in   [ ] Recipe reading   [ ] Story chain",
                     "[ ] Book then film   [ ] Winter word walk   [ ] Acrostic poem",
                     "[ ] Write a sequel   [ ] Book flood night   [ ] Thank-you note",
                     "[ ] Read to a pet/toy   [ ] Graphic novel day   [ ] Family newspaper"], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Today's shape (not a schedule)")
    y = lines(c, y, ["Something active: ________________________________________",
                     "Something quiet: ________________________________________",
                     "Something made: ________________________________________",
                     "One family thing: ________________________________________"], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Book flood night checklist")
    lines(c, y, ["A book for everyone (new, used, or swapped).",
                 "Something warm to drink.",
                 "Screens off, blankets on, read together."], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()


def first_chapter_ladder():
    c = canvas.Canvas(str(OUT / "first-chapter-books-new-independent-readers-ages-6-8.pdf"), pagesize=A4)
    y = header(c, "First Chapter Book Ladder", "For ages 6-8: climb at your own pace. Rereading counts.")
    y = section(c, y, "Rung 1 - Bridge books (pictures carry half the story)")
    y = lines(c, y, ["Mercy Watson to the Rescue (DiCamillo)", "Frog and Toad Are Friends (Lobel)", "Henry and Mudge (Rylant)"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Rung 2 - Early chapter series (short chapters, many pictures)")
    y = lines(c, y, ["The Princess in Black (Hale & Hale) - I am on book: ____",
                     "Owl Diaries (Elliott) - I am on book: ____",
                     "Dragon Masters (West) - I am on book: ____",
                     "Zoey and Sassafras (Citro) - I am on book: ____",
                     "Meet Yasmin! (Faruqi) - I am on book: ____"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Rung 3 - First full-length chapter books")
    y = lines(c, y, ["Magic Tree House (Osborne) - I am on book: ____",
                     "Ivy + Bean (Barrows) - I am on book: ____",
                     "Junie B. Jones (Park) - I am on book: ____",
                     "Nate the Great (Sharmat) - I am on book: ____"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Before I finish this book...")
    lines(c, y, ["Is the next book in my series already on the shelf?",
                 "My favourite page so far: ____________________",
                 "One word for this book: ____________________"], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()

def cozy_winter_tracker():
    c = canvas.Canvas(str(OUT / "cozy-winter-mysteries-to-read-by-the-fire.pdf"), pagesize=A4)
    y = header(c, "Cozy Winter Mystery Tracker", "Alternate dark classics with gentle cozies. Mind the label.")
    y = section(c, y, "The fireside shelf, by warmth")
    y = lines(c, y, ["Gentlest: Rest Ye Murdered Gentlemen (Delany)",
                     "Warm village: A Fatal Grace (Penny), The Thursday Murder Club (Osman)",
                     "Puzzle-box: Magpie Murders (Horowitz), The Christmas Murder Game (Benedict)",
                     "Classic chill: Hercule Poirot's Christmas (Christie), Mystery in White (Farjeon)",
                     "Short & sharp: The Mistletoe Murder (James)"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "My winter stack (alternate the weight)")
    y = lines(c, y, [f"{i}. ______________________________  warmth: gentle / warm / dark" for i in range(1,6)], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Suspect & clue log (one line per book)")
    y = lines(c, y, [f"{i}. Book: __________________  My suspect: ______________  Right? [ ]" for i in range(1,5)], gap=9*mm, size=10)
    y = section(c, y-2*mm, "Fireside rules")
    lines(c, y, ["Keep a story collection in reserve for one-story evenings.",
                 "Choose by the evening I want, not by the cover."], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()

def january_reset_planner():
    c = canvas.Canvas(str(OUT / "january-reset-for-teachers-ai-tools-restart-term-calmly.pdf"), pagesize=A4)
    y = header(c, "January Reset Planner for Teachers", "Routines first, content second. One calm hour, not one lost weekend.")
    y = section(c, y, "The one-hour desk reset")
    y = lines(c, y, ["Adapt last term's best lesson structure to the January topic (MagicSchool).",
                     "Draft the family message from bullet points; rewrite first + last lines myself.",
                     "Choose ONE routine to reteach on day one: ____________________"], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Week one: rhythm")
    y = lines(c, y, ["Familiar reading at 2-3 levels ready (Diffit).",
                     "Three-question exit ticket each day: routine + content.",
                     "Light-touch feedback inside Docs (Brisk) - read before sending."], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Week two: gentle ramp")
    y = lines(c, y, ["Unit planned backwards from one good final assessment.",
                     "Leveled versions of core reading prepared before Monday.",
                     "Early finishers pointed to guided practice (Khanmigo)."], checkbox=True, gap=8*mm, size=10)
    y = section(c, y-2*mm, "Never automate")
    lines(c, y, ["Relationships, judgment about students, my own January energy.",
                 "No student names or identifiable work in general AI tools."], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()

def new_year_words_cards():
    c = canvas.Canvas(str(OUT / "bilingual-arabic-english-new-year-words-family-traditions.pdf"), pagesize=A4)
    y = header(c, "New Year Words & Wishes Cards", "Arabic + English: say the phrase at the moment it belongs to.")
    y = section(c, y, "Cut-out greeting cards (say it, then use it for real)")
    y = lines(c, y, ["Sana sa'ida! = Happy New Year!",
                     "Kul 'am wa antum bi-khayr = May you be well every year.",
                     "'Am jadeed = a new year    |    Bidayah jadeedah = a new beginning",
                     "Umniya = a wish    |    Shukran = thank you    |    'A'ila = family"], gap=9*mm, size=11)
    y = section(c, y-2*mm, "Our family umniya (wish) card")
    y = lines(c, y, ["My wish in Arabic: ________________________________________",
                     "My wish in English: ________________________________________",
                     "One small step this week: ________________________________________"], gap=10*mm, size=10)
    y = section(c, y-2*mm, "Year-in-review photo story")
    y = lines(c, y, ["Spring photo - what happened? ______________________________",
                     "Summer photo - what happened? ______________________________",
                     "Autumn photo - what happened? ______________________________",
                     "Winter photo - what happened? ______________________________"], gap=9*mm, size=10)
    y = section(c, y-2*mm, "This week we will")
    lines(c, y, ["Make the wish call to grandparents - greeting delivered by me!",
                 "Name one dish and its wish in both languages.",
                 "Read one book twice: once in each language."], checkbox=True, gap=8*mm, size=10)
    c.showPage(); c.save()

if __name__ == "__main__":
    bedtime(); kindness(); bilingual(); arabic_tracker(); dinosaur(); bilingual_planner(); romantic_tracker(); clean_checklist(); librarian_tracker(); ai_voice_checklist(); discussion_cards(); small_town_paths(); christmas_eve_planner(); winter_activity_pack(); bookshop_bakery_tracker(); feelings_pack(); arabic_games_card(); protector_tracker(); space_explorer_log(); graphic_novel_tracker(); quiz_quality_checklist(); reading_routine_tracker(); ramadan_eid_tracker(); small_town_binge_tracker(); new_year_goal_tracker(); winter_break_bingo(); first_chapter_ladder(); cozy_winter_tracker(); january_reset_planner(); new_year_words_cards()
    print("gift PDFs:", sorted(p.name for p in OUT.glob("*.pdf")))
