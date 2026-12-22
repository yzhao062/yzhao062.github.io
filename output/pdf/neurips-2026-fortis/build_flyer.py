from pathlib import Path
import json
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.utils import ImageReader, simpleSplit
import pymupdf

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent
OUT.mkdir(parents=True, exist_ok=True)
PEOPLE = [
    dict(name='Chenxiao Yu', email='cyu96374@usc.edu', photo='Chenxiao.webp',
         paper='Tracing Moral Foundations in Large Language Models', venue='NeurIPS 2026 · Main Track',
         paper_source='https://aihemaotai.github.io/',
         topics=['Human-Centered AI · NLP', 'Interpretable and Controllable Foundation Models', 'AI Safety and Robustness'],
         source='https://aihemaotai.github.io/'),
    dict(name='Li Li (Shawn Li)', email='li.li02@usc.edu', photo='lili.jpg',
         paper='Geometry over Density: Few-Shot Cross-Domain OOD Detection', venue='NeurIPS 2026 · Main Track',
         paper_source='https://lili0415.github.io/',
         topics=['Trustworthy and Robust Multimodal Foundation Models', 'Secure and Reliable Large Language Models', 'Agentic, Interactive & Structure-Aware AI Systems'],
         source='https://lili0415.github.io/'),
    dict(name='Tiankai Yang', email='tiankaiy@usc.edu', photo='tiankai.webp',
         paper='Cat-DPO: Category-Adaptive Safety Alignment', venue='NeurIPS 2026 · Main Track',
         paper_source='https://raymondy.github.io/publications/',
         topics=['Post-training Alignment for Trustworthy LLMs', 'Robust and Reliable LLM Inference', 'Trustworthy LLM Agents and Agentic Systems'],
         source='https://raymondy.github.io/'),
    dict(name='Wei Yang', email='wyang930@usc.edu', photo='wei.webp',
         paper='SynCo: Data Synthesis Co-Training for Self-Evolving LLMs via Multi-Agent Reinforcement Learning', venue='NeurIPS 2026 · TTCL Workshop',
         paper_source='https://yqin43.github.io/publication/',
         presentation_note='Accepted paper and first authorship verified; personal presentation assignment awaiting confirmation.',
         topics=['Multi-Agent LLM Systems · Multi-Agent RL', 'Agentic Data Synthesis · Self-Evolving LLMs', 'Generative & Multimodal Ranking'],
         source='https://weiyang930.github.io/'),
    dict(name='Yuehan Qin', email='yuehanqi@usc.edu', photo='qin.webp',
         paper='Memory Retrieval for Changing Preferences', venue='NeurIPS 2026 · Main Track',
         paper_source='https://yqin43.github.io/publication/',
         topics=['Trustworthy and reliable AI systems under distribution shift', 'Machine learning', 'Large language and multimodal models', 'Agentic AI'],
         source='https://yqin43.github.io/'),
    dict(name='Zixiang Xu', email='zixiangx@usc.edu', photo='zixiang.webp',
         paper='Natural-Context Redirection in Decision Models', venue='NeurIPS 2026 · Agenthon Workshop',
         paper_source='https://www.agenthon.net/',
         topics=['Frontier Model Evaluation and Post-Training', 'AI, Science, and Society'],
         source='https://xzx34.github.io/'),
]
metadata = dict(checked='2026-11-24', people=PEOPLE,
    emails_source='https://yzhao062.github.io/lab.html',
    zixiang_email_source='https://xzx34.github.io/',
    dates_source='https://neurips.cc/Conferences/2026/Dates',
    attendance_source='neurips-2026-travel-plan.md')
(OUT/'sources.json').write_text(json.dumps(metadata, indent=2)+'\n')
pdfmetrics.registerFont(TTFont('Arial', '/System/Library/Fonts/Supplemental/Arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'))
W, H = 720, 1120
INK, RED, GOLD = '#232326', '#990000', '#FFCC00'
pdf = OUT/'fortis-neurips-2026.pdf'
c = canvas.Canvas(str(pdf), pagesize=(W,H))
c.setTitle('Meet FORTIS at NeurIPS 2026')
c.setAuthor('FORTIS Lab, University of Southern California')

def rect(x,y,w,h,color,r=0):
    c.setFillColor(HexColor(color))
    if r:
        c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
    else:
        c.rect(x,H-y-h,w,h,fill=1,stroke=0)

def text(s,x,y,size=14,color=INK,bold=False):
    c.setFillColor(HexColor(color))
    c.setFont('Arial-Bold' if bold else 'Arial',size)
    c.drawString(x,H-y-size*.82,s)

rect(0,0,W,H,'#F6F3ED')
rect(0,0,W,165,RED)
rect(36,30,24,4,GOLD)
text('FORTIS LAB',70,23,13,'#FFFFFF',True)
text('UNIVERSITY OF SOUTHERN CALIFORNIA',36,45,10,'#F3DEDB')
text('Meet FORTIS at',33,66,35,'#FFFFFF',True)
text('NeurIPS 2026',33,103,41,'#FFFFFF',True)
text('ATLANTA  /  DECEMBER 9-13',38,148,10,GOLD,True)

M, GAP, CW, CH = 36, 18, 315, 270
for i,p in enumerate(PEOPLE):
    x=M+(i%2)*(CW+GAP)
    y=181+(i//2)*(CH+12)
    rect(x,y,CW,CH,'#FFFFFF',9)
    im=Image.open(ROOT/'images/others'/p['photo']).convert('RGB')
    c.saveState()
    path=c.beginPath()
    path.roundRect(x+16,H-y-86,70,70,6)
    c.clipPath(path,stroke=0,fill=0)
    c.drawImage(ImageReader(im),x+16,H-y-86,70,70,mask='auto')
    c.restoreState()
    text(p['name'],x+98,y+24,19,INK,True)
    text(p['email'],x+98,y+54,12.7,RED)
    c.linkURL('mailto:'+p['email'],(x+98,H-y-74,x+CW-12,H-y-50),relative=0,thickness=0)
    c.linkURL(p['source'],(x+16,H-y-86,x+86,H-y-16),relative=0,thickness=0)
    rect(x+16,y+96,26,2,RED)
    cursor=y+106
    for topic in p['topics']:
        for line in simpleSplit(topic,'Arial',12.5,CW-32):
            text(line,x+16,cursor,12.5)
            cursor+=14
        cursor+=3
    assert cursor-3<=y+195, (p['name'],cursor-y)
    rect(x+16,y+198,CW-32,1,'#E6DFD6')
    text(p['venue'],x+16,y+208,10,RED,True)
    cursor=y+225
    for line in simpleSplit(p['paper'],'Arial-Bold',11.8,CW-32):
        text(line,x+16,cursor,11.8,INK,True)
        cursor+=13.5
    assert cursor<=y+CH-3, (p['name'],cursor-y)
    c.linkURL(p['paper_source'],(x+16,H-cursor,x+CW-16,H-y-225),relative=0,thickness=0)

rect(36,1040,648,1,'#D9D0C6')
text('CONNECT WITH OUR PH.D. STUDENTS',36,1057,11,RED,True)
text('Research conversations & collaborations',36,1077,15,INK)
text('yzhao062.github.io/lab.html',478,1080,12,INK)
c.linkURL('https://yzhao062.github.io/lab.html',(478,H-1097,684,H-1076),relative=0,thickness=0)
c.showPage()
c.save()
doc=pymupdf.open(pdf)
assert len(doc)==1
page=doc[0]
extracted=page.get_text()
for p in PEOPLE:
    assert p['name'] in extracted
    assert p['email'] in extracted
    assert p['paper'] in ' '.join(extracted.split())
page.get_pixmap(matrix=pymupdf.Matrix(3,3),alpha=False).save(str(OUT/'fortis-neurips-2026.png'))
page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False).save(str(OUT/'preview.png'))
print(f'Created one-page PDF and {W*3} x {H*3} PNG in {OUT}')
