import sys
sys.path.insert(0, '.tools/pylibs')
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

pdfmetrics.registerFont(TTFont('Naskh', '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf'))

NAVY=HexColor('#1d2b53'); TEAL=HexColor('#0e7c7b'); GOLD=HexColor('#e8a33d'); LIGHT=HexColor('#c9d4e8'); CREAM=HexColor('#fdf8ef')
letters=[('ا','Alif'),('ب','Baa'),('ت','Taa'),('ث','Thaa'),('ج','Jeem'),('ح','Haa'),('خ','Khaa'),('د','Daal'),('ذ','Dhaal'),('ر','Raa'),('ز','Zaay'),('س','Seen'),('ش','Sheen'),('ص','Saad'),('ض','Daad'),('ط','Taa (heavy)'),('ظ','Zaa (heavy)'),('ع','Ayn'),('غ','Ghayn'),('ف','Faa'),('ق','Qaaf'),('ك','Kaaf'),('ل','Laam'),('م','Meem'),('ن','Noon'),('ه','Haa'),('و','Waaw'),('ي','Yaa')]
W,H=A4
c=canvas.Canvas('public/downloads/arabic-alphabet-tracing-coloring.pdf', pagesize=A4)
# cover
c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(NAVY); c.setFont('Helvetica-Bold',30); c.drawCentredString(W/2,H-140,'Arabic Alphabet')
c.setFillColor(TEAL); c.drawCentredString(W/2,H-180,'Tracing & Coloring Pages')
c.setFillColor(NAVY); c.setFont('Helvetica',14)
c.drawCentredString(W/2,H-230,'28 letters · trace, color, and say each sound out loud')
c.setFont('Naskh',90); c.setFillColor(GOLD); c.drawCentredString(W/2,H-380,'ا ب ت ث')
c.setFillColor(NAVY); c.setFont('Helvetica',12)
c.drawCentredString(W/2,180,'Free printable from Shelflume · shelflume-5d1.pages.dev')
c.drawCentredString(W/2,158,'For home and classroom use. Please do not resell.')
c.showPage()
# 4 letters per page
for i in range(0,28,4):
    c.setFillColor(CREAM); c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold',13)
    c.drawString(40,H-40,'Trace the letters, then color the big letter')
    c.setFont('Helvetica',10); c.setFillColor(TEAL); c.drawRightString(W-40,H-40,'Shelflume free printable')
    y=H-70
    for letter,name in letters[i:i+4]:
        box_h=175
        c.setStrokeColor(LIGHT); c.setLineWidth(1.2); c.roundRect(40,y-box_h,W-80,box_h,12,stroke=1,fill=0)
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold',16); c.drawString(60,y-35,f'{name}')
        c.setFont('Helvetica',10); c.setFillColor(TEAL); c.drawString(60,y-52,'Say it, trace it, color it')
        # tracing row: light letters
        c.setFont('Naskh',64); c.setFillColor(LIGHT)
        for k in range(4):
            c.drawCentredString(110+k*85, y-140, letter)
        # baseline dots
        c.setStrokeColor(GOLD); c.setLineWidth(1); c.setDash(2,4); c.line(60,y-148,W-230,y-148); c.setDash()
        c.setFillColor(HexColor('#ffffff')); c.setStrokeColor(NAVY); c.setLineWidth(1.6)
        tt=c.beginText(W-190,y-box_h+35); tt.setTextRenderMode(2); tt.setFont('Naskh',110); tt.textOut(letter); c.drawText(tt); c._code.append('0 Tr')
        y-=box_h+18
    c.showPage()
c.save(); print('pdf done')
