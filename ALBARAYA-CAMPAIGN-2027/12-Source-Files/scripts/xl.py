import sys;from plan import *;from openpyxl import Workbook;from openpyxl.styles import Font,PatternFill,Alignment,Border,Side;from openpyxl.utils import get_column_letter as CL;from openpyxl.worksheet.datavalidation import DataValidation;from openpyxl.formatting.rule import FormulaRule;from openpyxl.chart import BarChart,Reference
wb=Workbook();OR_='F26419';DK='2E2E2B';WW='FAF6F0';FN='Tajawal'
hf=Font(name=FN,bold=True,color='FFFFFF',size=11);bf=Font(name=FN,size=10.5,color=DK);th=Side(style='thin',color='E4DCD0');bd=Border(bottom=th);wr=Alignment(wrap_text=True,vertical='top',horizontal='right',readingOrder=2);ce=Alignment(horizontal='center',vertical='top',wrap_text=True,readingOrder=2)
def sheet(t,cols,first=False):
    ws=wb.active if first else wb.create_sheet();ws.title=t;ws.sheet_view.rightToLeft=True;ws.sheet_view.showGridLines=False
    for i,(c,w) in enumerate(cols,1):ws.column_dimensions[CL(i)].width=w
    return ws
def head(ws,r,cols):
    for i,(c,_) in enumerate(cols,1):x=ws.cell(r,i,c);x.font=hf;x.fill=PatternFill('solid',fgColor=DK);x.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    ws.row_dimensions[r].height=30
def title(ws,t,s,n):
    ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=n);ws.cell(1,1,t).font=Font(name=FN,bold=True,size=18,color=OR_);ws.cell(1,1).alignment=Alignment(horizontal='right',vertical='center');ws.row_dimensions[1].height=34
    ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=n);ws.cell(2,1,s).font=Font(name=FN,size=10.5,color='6B665E');ws.cell(2,1).alignment=Alignment(horizontal='right',vertical='center',wrap_text=True);ws.row_dimensions[2].height=32
# --- calendar
C1=[('الرقم',8),('التاريخ',12),('اليوم',10),('الساعة (سوريا)',11),('الأسبوع',9),('النوع',9),('التصنيف',16),('الفكرة',30),('الهدف',24),('الجمهور',22),('الهوك',28),('النص على الشاشة',36),('السيناريو',48),('العناصر البصرية',34),('الكابشن',50),('CTA',24),('الملصق / القصة المرافقة',30),('مقياس النجاح',26),('جاهزية',13),('الحالة',12),('رابط النشر',22)]
ws=sheet('التقويم',C1,True);title(ws,'تقويم نشر البرايا دليفري','غيّر تاريخ البداية بالخلية اللي تحت، وكل التواريخ بتتعدّل لحالها. الأوقات فرضية بداية، عدّلها حسب إحصائيات الحساب بعد أول أسبوعين.',len(C1))
ws['A3']='البداية';ws['B3']=START;ws['B3'].number_format='yyyy-mm-dd';ws['A3'].font=ws['B3'].font=Font(name=FN,bold=True,color=OR_,size=12);ws['B3'].fill=PatternFill('solid',fgColor='FFF1E6');head(ws,4,C1)
r=5
for x in ALL:
    ready='جاهز' if (x['day']<7) else ('بدها تصوير' if 'حقيقي مطلوب' in x['visual'] or 'حقيقية مطلوبة' in x['visual'] else 'قيد الإنتاج')
    v=[x['id'],f'=$B$3+{x["day"]}',None,x['time'],x['day']//7+1,x['type'],x['kind'],x['title'],x['goal'],x['aud'],x['hook'],x['screen'],x['scenario'],x['visual'],x['caption'],x['cta'],x.get('story') or x.get('sticker',''),x['metric'],ready,'مجدول','']
    for i,q in enumerate(v,1):
        c=ws.cell(r,i,q);c.font=bf;c.border=bd;c.alignment=ce if i<=7 or i>=19 else wr
    ws.cell(r,3,f'=CHOOSE(WEEKDAY(B{r}),"الأحد","الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت")').font=bf;ws.cell(r,2).number_format='yyyy-mm-dd'
    ws.cell(r,6).fill=PatternFill('solid',fgColor={'ريل':'FFD9C2','بوست':'EADFCF','ستوري':'F6F2EC'}[x['type']]);ws.row_dimensions[r].height=78 if x['type']!='ستوري' else 32;r+=1
last=r-1;ws.freeze_panes='C5';ws.auto_filter.ref=f'A4:{CL(len(C1))}{last}'
dv=DataValidation(type='list',formula1='"مجدول,منشور,مؤجل,ملغى"');ws.add_data_validation(dv);dv.add(f'T5:T{last}');dv=DataValidation(type='list',formula1='"جاهز,قيد الإنتاج,بدها تصوير"');ws.add_data_validation(dv);dv.add(f'S5:S{last}')
for t,c in (('جاهز','D8EFD9'),('بدها تصوير','FFE3B3')):ws.conditional_formatting.add(f'S5:S{last}',FormulaRule(formula=[f'S5="{t}"'],fill=PatternFill('solid',bgColor=c,fgColor=c)))
ws.conditional_formatting.add(f'T5:T{last}',FormulaRule(formula=['T5="منشور"'],fill=PatternFill('solid',bgColor='BFE5C3',fgColor='BFE5C3')))
# --- performance
C2=[('الرقم',8),('النوع',9),('الفكرة',34),('التاريخ',12),('الوصول',11),('المشاهدات',11),('مشاهدة 3 ث',11),('متوسط المشاهدة (ث)',12),('إعجابات',10),('تعليقات',10),('مشاركات',10),('حفظ',10),('متابعات',10),('محادثات واتساب/دايركت',14),('طلبات مؤكدة',12),('نسبة التفاعل',12),('مشاركات لكل 1000 وصول',14),('محادثة لكل 1000 وصول',14),('تحويل المحادثة لطلب',13),('ملاحظة',30)]
w2=sheet('الأداء',C2);title(w2,'متابعة الأداء','عبّي الأرقام بعد 72 ساعة من النشر (من إحصائيات إنستغرام) والنسب بتنحسب لحالها. ما في أي رقم معبّا مسبقاً لأنه ما في بيانات حقيقية بعد.',len(C2));head(w2,4,C2);r=5
for x in sorted(REELS+POSTS,key=lambda x:(x['day'],x['time'])):
    row=[y for y in range(5,last+1) if ws.cell(y,1).value==x['id']][0]
    for i,q in enumerate([x['id'],x['type'],x['title'],f"='التقويم'!B{row}"],1):w2.cell(r,i,q)
    w2.cell(r,16,f'=IF(N(E{r})=0,"",(N(I{r})+N(J{r})+N(K{r})+N(L{r}))/E{r})').number_format='0.0%';w2.cell(r,17,f'=IF(N(E{r})=0,"",K{r}/E{r}*1000)').number_format='0.0';w2.cell(r,18,f'=IF(N(E{r})=0,"",N{r}/E{r}*1000)').number_format='0.0';w2.cell(r,19,f'=IF(N(N{r})=0,"",O{r}/N{r})').number_format='0%';w2.cell(r,4).number_format='yyyy-mm-dd'
    for i in range(1,21):c=w2.cell(r,i);c.font=bf;c.border=bd;c.alignment=wr if i in(3,20) else ce;(5<=i<=15) and setattr(c,'fill',PatternFill('solid',fgColor='FFF8F1'))
    w2.row_dimensions[r].height=24;r+=1
e2=r-1;w2.freeze_panes='D5'
# --- summary
w3=sheet('ملخص',[('',30),('',16),('',16),('',16),('',16)]);title(w3,'ملخص أسبوعي','بيتعبّى تلقائياً من صفحة الأداء.',5);head(w3,4,[('الأسبوع',0),('الوصول',0),('المحادثات',0),('الطلبات المؤكدة',0),('المتابعات',0)])
for w in range(4):
    a=f"'الأداء'!$D$5:$D${e2}";lo=f"'التقويم'!$B$3+{w*7}";hi=f"'التقويم'!$B$3+{w*7+7}";w3.cell(5+w,1,f'الأسبوع {w+1}')
    for i,c in enumerate('ENOM',2):w3.cell(5+w,i,f"=SUMIFS('الأداء'!${c}$5:${c}${e2},{a},\">=\"&({lo}),{a},\"<\"&({hi}))")
    for i in range(1,6):w3.cell(5+w,i).font=bf;w3.cell(5+w,i).alignment=ce;w3.cell(5+w,i).border=bd
w3.cell(9,1,'المجموع')
for i in range(2,6):w3.cell(9,i,f'=SUM({CL(i)}5:{CL(i)}8)')
for i in range(1,6):w3.cell(9,i).font=Font(name=FN,bold=True,color=OR_,size=12);w3.cell(9,i).alignment=ce
for i,(a,b) in enumerate([('ريلز','ريل'),('بوستات','بوست'),('ستوريات','ستوري')]):w3.cell(12+i,1,a).font=bf;w3.cell(12+i,2,f"=COUNTIF('التقويم'!F5:F{last},\"{b}\")").font=bf;w3.cell(12+i,3,f"=COUNTIFS('التقويم'!F5:F{last},\"{b}\",'التقويم'!T5:T{last},\"منشور\")").font=bf
for i,h in enumerate(('المحتوى','المخطط','المنشور'),1):c=w3.cell(11,i,h);c.font=hf;c.fill=PatternFill('solid',fgColor=DK);c.alignment=ce
# --- ads
C4=[('الإعلان',26),('المجموعة',24),('اليوم',9),('الميزانية (ريال)',13),('الإنفاق الفعلي',13),('الوصول',11),('مشاهدة 3 ث',12),('مشاهدة كاملة',12),('محادثات',11),('طلبات مؤكدة',12),('تكلفة الألف وصول',14),('تكلفة المحادثة',14),('قرار',28)]
w4=sheet('الإعلانات',C4);title(w4,'متابعة الإعلان المدفوع: 70 ريال / 3 أيام','مسودة فقط. ما انصرف ولا انتشر شي. عبّي الأرقام من مدير الإعلانات.',len(C4));head(w4,4,C4);r=5
for ad,g,b in (('A: التل كلها بين إيديك','التل + محيطها، 18–55',(10,8,7)),('B: جوعان ومالك خلق تطلع؟','التل + محيطها، رسائل واتساب',(15,15,15))):
    for d,q in enumerate(b,1):
        for i,v in enumerate([ad,g,d,q],1):w4.cell(r,i,v)
        w4.cell(r,11,f'=IF(N(F{r})=0,"",E{r}/F{r}*1000)').number_format='0.00';w4.cell(r,12,f'=IF(N(I{r})=0,"",E{r}/I{r})').number_format='0.00'
        for i in range(1,14):w4.cell(r,i).font=bf;w4.cell(r,i).alignment=ce;w4.cell(r,i).border=bd
        r+=1
w4.cell(r,1,'المجموع').font=Font(name=FN,bold=True,color=OR_)
for c in 'DEFGHIJ':w4[f'{c}{r}']=f'=SUM({c}5:{c}{r-1})';w4[f'{c}{r}'].font=Font(name=FN,bold=True,color=OR_);w4[f'{c}{r}'].alignment=ce
for s in wb:
    s.page_setup.orientation='landscape';s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True;s.print_title_rows='4:4'
wb.save(sys.argv[1]);print(last,e2)
