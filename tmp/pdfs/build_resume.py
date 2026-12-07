from pathlib import Path
import re
from html import escape
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT
from pypdf import PdfReader
import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/pdf/최지광_이력서_넷마블네오_AI인턴십.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
src = Path(r'C:\Users\user\.codex\attachments\f13ee3b1-b921-425f-bb8c-61aa3bf055d5\붙여넣은 텍스트.txt').read_text(encoding='utf-8-sig')
pdfmetrics.registerFont(TTFont('Malgun', r'C:\Windows\Fonts\malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunBold', r'C:\Windows\Fonts\malgunbd.ttf'))
pdfmetrics.registerFontFamily('Malgun',normal='Malgun',bold='MalgunBold')
navy = colors.HexColor('#182C43')
muted = colors.HexColor('#596675')
teal = colors.HexColor('#117B89')
styles = {
 'body': ParagraphStyle('body',fontName='Malgun',fontSize=9.5,leading=15,wordWrap='CJK',textColor=navy,spaceAfter=8),
 'small': ParagraphStyle('small',fontName='Malgun',fontSize=8.6,leading=13,wordWrap='CJK',textColor=navy),
 'label': ParagraphStyle('label',fontName='Malgun',fontSize=8.5,leading=13,wordWrap='CJK',textColor=muted),
 'section': ParagraphStyle('section',fontName='MalgunBold',fontSize=12,leading=18,textColor=teal,spaceBefore=13,spaceAfter=7),
 'question': ParagraphStyle('question',fontName='Malgun',fontSize=8.5,leading=13,wordWrap='CJK',textColor=muted,spaceAfter=12),
 'essay': ParagraphStyle('essay',fontName='Malgun',fontSize=10,leading=16.5,wordWrap='CJK',textColor=navy,spaceAfter=10),
}
def p(t, sty='body'):
 return Paragraph(escape(t).replace('\n','<br/>'),styles[sty])
story=[]
story.append(Paragraph('최지광',ParagraphStyle('name',fontName='MalgunBold',fontSize=27,leading=35,textColor=navy)))
story.append(p('Choi Ji Gwang  |  게임 클라이언트 개발','label'))
story.append(Spacer(1,10))
story.append(p('2026 넷마블네오 AI 인턴십 지원 이력서'))
story.append(p('채용 공고 마감: 11/24','label'))
def section(t): story.append(p(t,'section'))
section('기본정보')
rows=[('생년월일','1999-03-28','성별','남'),('이메일','luca032882@gmail.com','휴대폰','010-8567-0328'),('입사가능일','2027.03.01','병역','필 (2019.06.03 ~ 2020.12.29)'),('보훈대상','해당없음','장애여부','없음'),('주소','울산광역시 중구 성안7길 18-3 201호','',''),('지원경로','취업포털 게임잡','','')]
t=Table([[p(a,'label'),p(b,'small'),p(c,'label'),p(d,'small')] for a,b,c,d in rows],colWidths=[58,192,48,201])
t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('SPAN',(1,4),(3,4)),('SPAN',(1,5),(3,5))]))
story.append(t)
section('학력')
story.append(p('<부산대학교>'.replace('<','').replace('>','')+' · 정보컴퓨터공학 학사 | 2018.03 ~ 2025.08','small'))
story.append(p('부산 · 본교 · 주간 · 졸업 | 학점 2.81 / 4.5','label'))
story.append(Spacer(1,5))
story.append(p('울산중앙고등학교 | 2015.03 ~ 2018.02 · 울산 · 졸업','small'))
section('프로젝트')
projects=[('Tiny RTS','2026.07 ~ 2026.07','초기개발 · 미출시'),("사’냥’식당",'2026.09 ~ 2026.09','초기개발 · 미출시'),('Pixel Tactics','2026.10 ~ 2026.11','초기개발 · 출시')]
descs=re.findall(r'초기개발 (?:미출시|출시)\n([^\n]+)',src)
for (name,period,state),desc in zip(projects,descs):
 story.append(Paragraph(escape(f'{name}  |  {period}'),ParagraphStyle('project',fontName='MalgunBold',fontSize=9.5,leading=15,textColor=navy,spaceBefore=5)))
 story.append(p('넥스트러너스 오즈 코딩스쿨 · 게임개발 · '+state,'label'))
 story.append(p(desc,'small'))
section('교육 · 기술 · 자격')
story.append(p('넥스트러너스 OZ코딩스쿨 | 2026.05 ~ 2026.11\nUnity C#, AI활용 게임 프로그래밍 교육','small'))
story.append(Spacer(1,5))
story.append(p('C# · 보통 · 1년 미만  /  C++ · 보통 · 3년 이상  /  Python · 기초 · 1년 이상','small'))
story.append(p('영어 TOEIC 765 | 2026.06.15 ~ 2027.06.15\n운전면허증 2종 보통 | 울산지방경찰청 · 2018.04','small'))
section('포트폴리오')
url=re.search(r'https://[^\s]+',src).group()
story.append(Paragraph(f'<link href="{escape(url,quote=True)}" color="#117B89"><u>Google Drive 포트폴리오 열기</u></link>',styles['small']))

essays=re.split(r'(?m)^(?=[1-6]\. \[)',src.split('자기소개\n',1)[1])
essays=[s.strip() for s in essays if s.strip()]
for i,entry in enumerate(essays):
 if i%2==0:
  story.append(PageBreak())
  story.append(p('자기소개','section'))
 question,answer=entry.split('\n\n',1)
 m=re.match(r'(\d+)\. \[([^\]]+)\]\s*(.*)',question,re.S)
 story.append(p(f'{m[1]}. {m[2]}','section'))
 question=m[3].replace('<br>','\n').strip()
 story.append(p(question,'question'))
 for para in answer.strip().split('\n\n'):
  story.append(p(para,'essay'))

def footer(c,doc):
 w,h=doc.pagesize
 c.setStrokeColor(colors.HexColor('#D7DFE6')); c.setLineWidth(.5)
 c.line(48,40,w-48,40)
 c.setFont('Malgun',8); c.setFillColor(muted)
 c.drawString(48,27,'최지광 | 2026 넷마블네오 AI 인턴십')
 c.drawRightString(w-48,27,str(doc.page))
doc=SimpleDocTemplate(str(OUT),pagesize=(595.276,841.89),rightMargin=48,leftMargin=48,topMargin=38,bottomMargin=54,title='최지광 이력서 | 넷마블네오 AI 인턴십',author='최지광')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(str(OUT))
print('PDF:',OUT,'Pages:',len(reader.pages))
for n,page in enumerate(reader.pages):
 text=page.extract_text()
 print(n+1,len(text),text[:65].replace('\n',' / '))
pdf=pdfium.PdfDocument(str(OUT))
from PIL import Image,ImageOps,ImageDraw
thumbs=[]
for n in range(len(pdf)):
 im=pdf[n].render(scale=1.4).to_pil()
 im.save(ROOT/f'tmp/pdfs/page-{n+1}.png')
 im.thumbnail((420,594))
 thumbs.append(im)
sheet=Image.new('RGB',(840,594*((len(thumbs)+1)//2)), '#cbd0d5')
for n,im in enumerate(thumbs): sheet.paste(im,((n%2)*420,(n//2)*594))
sheet.save(ROOT/'tmp/pdfs/overview.png')
