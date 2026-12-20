"""Editable SVG drawings for the chapter-2 production brief; Python stdlib only."""
from pathlib import Path
from html import escape
import json, sys

OUT=Path(__file__).resolve().parent
C={'app':('#7855AB','#F1EBF9'),'skill':('#A66B00','#FFF4D8'),'device':('#2463AA','#EAF2FC'),'feature':('#7855AB','#F1EBF9'),'comm':('#008477','#E6F5F1'),'base':('#536174','#EEF1F5'),'ok':('#22806A','#E8F5EF'),'warn':('#A66B00','#FFF4D8'),'error':('#B94B59','#FBECEF')}
I={
'app':'M2 2H34V34H2Z M2 11H34 M13 16L26 23L13 30Z',
'skill':'M5 1H31V35H5Z M10 11L15 16L26 6 M10 25H26',
'device':'M1 35H34 M8 35V27L18 17L10 9L18 1L28 12L23 20L33 26 M5 5L11 0L18 4 M33 26L38 21L42 25 M33 26L32 33',
'feature':'M4 2H14V12H4Z M22 2H32V12H22Z M4 22H14V32H4Z M22 22H32V32H22Z',
'comm':'M1 9H33 M25 1L33 9L25 17 M34 27H2 M10 19L2 27L10 35',
'base':'M2 8L18 1L34 8L18 15Z M2 18L18 25L34 18 M2 28L18 35L34 28',
'grip':'M18 0V16 M3 9H33 M3 9V27L11 35 M33 9V27L25 35',
'lock':'M5 15H31V35H5Z M10 15V8C10 -3 26 -3 26 8V15 M18 23V29',
'file':'M5 1H24L32 9V35H5Z M24 1V10H32 M11 17H26 M11 25H26',
'check':'M4 18L14 28L33 6',
'cross':'M7 7L29 29 M29 7L7 29',
'eye':'M1 18Q18 -3 35 18Q18 39 1 18Z M24 18A6 6 0 1 1 12 18A6 6 0 1 1 24 18',
'play':'M9 1L33 18L9 35Z',
'screen':'M1 1H35V26H1Z M18 26V35 M9 35H27 M8 9H15 M8 17H27',
}
class D:
 def __init__(self,w=1400,h=700):
  self.w=w;self.h=h;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>']
  for k,(col,_) in C.items():self.s.append(f'<marker id="{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1L8 5L1 9" fill="none" stroke="{col}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker>')
  self.s+=['</defs>',f'<rect width="{w}" height="{h}" fill="white"/>','<g font-family="Arial,Helvetica,sans-serif">']
 def add(self,s):self.s.append(s)
 def text(self,x,y,t,size=21,color='#243145',bold=False,anchor='start'):
  self.add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{600 if bold else 400}" text-anchor="{anchor}">{escape(str(t))}</text>')
 def lines(self,x,y,ts,size=21,**kw):
  for i,t in enumerate(ts):self.text(x,y+i*(size+7),t,size,**kw)
 def rect(self,x,y,w,h,fam='base',r=11,fill=None,stroke=None,dash=False):
  col,pale=C[fam];self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or pale}" stroke="{stroke or col}" stroke-width="1.5"'+(' stroke-dasharray="6 5"' if dash else '')+'/>')
 def icon(self,x,y,k='base',fam=None,scale=1):
  col=C[fam or (k if k in C else 'base')][0];self.add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{col}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="{I[k]}"/></g>')
 def card(self,x,y,w,h,title,sub=None,fam='base',icon=None):
  self.rect(x,y,w,h,fam);self.icon(x+20,y+18,icon or (fam if fam in I else 'base'),fam)
  self.text(x+72,y+45,title,23,bold=True)
  if sub:self.lines(x+22,y+88,[sub] if isinstance(sub,str) else sub,19,color='#657185')
 def path(self,p,fam='base',dash=False,arrow=True,both=False,width=1.8):
  col=C[fam][0];self.add(f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'+(' stroke-dasharray="6 5"' if dash else '')+(f' marker-end="url(#{fam})"' if arrow else '')+(f' marker-start="url(#{fam})"' if both else '')+'/>')
 def label(self,x,y,t,size=17,fam='base'):
  self.text(x,y,t,size,color=C[fam][0],anchor='middle')
 def dot(self,x,y,fam='base',r=5):self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C[fam][0]}"/>')
 def rule(self,y):self.path(f'M35 {y}H{self.w-35}',arrow=False,width=.7)
 def robot(self,x,y,s=1):
  self.add(f'<g transform="translate({x} {y}) scale({s})" stroke="#2463AA" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M-43 130H43M-25 130V90L25 22L-15 -45L35 -87L88 -26L64 11L108 55"/><circle cx="25" cy="22" r="12" fill="#EAF2FC"/><circle cx="64" cy="11" r="10" fill="#EAF2FC"/><path d="M108 55L126 45M108 55L110 74" stroke-width="6"/></g>')
 def grip(self,x,y,part=False,closed=True,scale=1):
  gap=20 if closed else 42
  self.add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="#7855AB" stroke-width="5" stroke-linejoin="round"><path d="M-45 -45H45V-15H-45Z M{-gap} -15V40L{-gap+9} 50 M{gap} -15V40L{gap-9} 50"/>'+(f'<rect x="-13" y="20" width="26" height="32" rx="5" fill="#EAF2FC" stroke="#2463AA"/>' if part else '')+'</g>')
 def axis(self,x,y,length=75,rot=0,prefix='',three=False):
  import math
  a=math.radians(rot);vx=(length*math.cos(a),-length*math.sin(a));vy=(-length*math.sin(a),-length*math.cos(a))
  for (dx,dy),lab,col in [(vx,'X','#BD515B'),(vy,'Y','#22806A')]:
   self.add(f'<path d="M{x} {y}l{dx} {dy}" stroke="{col}" stroke-width="2.8" fill="none"/>');self.dot(x+dx,y+dy,r=3);self.text(x+dx+7,y+dy-6,prefix+lab,16,color=col)
  if three:self.path(f'M{x} {y}v{-length}',fam='device');self.text(x-20,y-length-10,prefix+'Z',16,color=C['device'][0])
 def save(self,name):
  (OUT/name).write_text(''.join(self.s)+ '</g></svg>',encoding='utf-8');return name

def f03():
 d=D(1400,570);d.card(45,150,280,280,'PICK','PickAt skill','skill');d.card(1045,150,300,280,'UR_ALPHA',None,'device');d.robot(1155,332,.5)
 for y,key,desc,ic in [(215,'ROBOT','Request movement','play'),(305,'ROBOT_RESOURCE','Reserve robot','lock'),(395,'ROBOT_FEEDBACK','Read feedback','eye')]:
  d.icon(350,y-22,ic,'base',.7);d.text(400,y-2,key,21,bold=True);d.text(400,y+24,desc,18,color='#657185');d.path(f'M690 {y}H1045',dash=True)
 return d

def f04():
 d=D(1450,850)
 xs=[35,270,505,740,975,1210];names=['UNAVAILABLE','INITIALIZING','NOT_READY','READY','STARTING','EXECUTING']
 for x,n in zip(xs,names):d.rect(x,110,200,84,'base',r=15);d.text(x+100,160,n,18,bold=True,anchor='middle')
 for a,b in zip(xs,xs[1:]):d.path(f'M{a+200} 152H{b}')
 for x,t in [(135,'Setup valid'),(370,'Initialized'),(605,'Config + ready'),(840,'Start'),(1075,'Guards allow')]:d.label(x,85,t,16)
 d.path('M840 194V267H605V194',dash=True);d.label(720,295,'Readiness lost',17)
 d.rect(1200,360,210,84,'warn');d.label(1305,411,'STOPPING',20)
 d.rect(920,360,210,84);d.label(1025,411,'STOPPED',20)
 d.path('M1310 194V360','warn');d.label(1348,285,'Stop',17,'warn')
 d.path('M1200 402H1130');d.label(1164,335,'Stopped confirmed',16)
 d.rect(1200,610,210,84,'error');d.label(1305,662,'FAULTED',20,'error')
 d.path('M1410 152H1430V652H1410','error');d.text(1430,500,'',16)
 d.label(1305,575,'Fault from any state',17,'error')
 d.rect(650,610,285,84,'warn');d.label(792,662,'RECOVERY_REQUIRED',19,'warn')
 d.path('M1025 444V652H935');d.label(1058,535,'Reset',18)
 d.path('M1200 652H935','error');d.label(1070,633,'Reset',18,'error')
 d.rect(270,610,240,84,'base');d.label(390,662,'RECOVERING',20)
 d.path('M650 652H510');d.label(580,629,'Recover',18)
 d.path('M270 652H115V320H605V194','comm');d.label(350,353,'Recovered + stopped confirmed',17,'comm')
 d.label(720,790,'Base component path',18)
 return d

def f05():
 d=D(1450,540);d.text(35,95,'PICK component',23,bold=True);d.text(35,295,'Pickup tasks',23,bold=True)
 d.rect(270,60,140,100);d.label(340,118,'Startup',21)
 d.rect(410,60,870,100,'skill');d.label(845,105,'EXECUTING',23,'skill');d.label(845,135,'Component active',18,'skill')
 d.rect(1280,60,130,100);d.label(1345,118,'Stop',21)
 spans=[(410,160,'Waiting','base'),(570,235,'Pickup A','skill'),(805,120,'Waiting','base'),(925,225,'Pickup B','skill'),(1150,130,'Waiting','base')]
 for x,w,t,f in spans:d.rect(x,300,w,100,f);d.label(x+w/2,358,t,20,f)
 for x,w in [(570,235),(925,225)]:
  d.label(x+w/2,252,'One requested task',18,'skill')
  for p,t in [(x,'Accepted'),(x+w,'Finished')]:d.path(f'M{p} 278V425',dash=True,arrow=False);d.dot(p,300,'skill');d.label(p,458,t,17)
 d.path('M280 493H1375');d.label(1340,520,'Time',17)
 return d

def f06():
 d=D(1500,740)
 items=[('Read inputs','app',['Application inputs']),('Update Alpha','device',['UR_ALPHA']),('Update gripper','feature',['GRIPPER']),('Check pickup','app',['Permission + requests']),('Update PICK','skill',['Publish status'])]
 for i,(t,f,ss) in enumerate(items):
  x=30+i*295;d.card(x,80,260,145,t,ss,f)
  if i<4:d.path(f'M{x+260} 152H{x+290}')
 d.path('M1340 225V280H160V225');d.label(750,310,'Repeat every PLC cycle',19)
 d.rect(285,355,600,125,'device',fill='#F8FAFE',stroke='#C3D4EC')
 for i,t in enumerate(['Transport','Communication','Device / features']):
  x=310+i*190;d.rect(x,385,170,65,'comm' if i<2 else 'device');d.label(x+85,425,t,16)
  if i<2:d.path(f'M{x+170} 417H{x+190}')
 d.path('M455 225V355',dash=True,arrow=False);d.label(1110,405,'Lifecycle / diagnostic helpers',18)
 d.text(40,556,'PLC cycles',20,bold=True)
 for i in range(8):
  x=245+i*145;d.rect(x,525,130,66,'base');d.label(x+65,566,f'n + {i}' if i else 'n',18)
 d.rect(280,625,1045,65,'device');d.label(802,666,'Movement spans several cycles',20,'device')
 d.path('M310 591V625','skill');d.label(335,615,'Send',16,'skill');d.path('M1260 625V591','comm');d.label(1225,615,'Confirm',16,'comm')
 return d

def f07():
 d=D(1500,1060);d.rect(35,35,580,970,'app',fill='#FCFAFE');d.text(65,85,'GVL_SETTINGS',27,bold=True)
 d.rect(70,130,505,590,'app');d.text(95,175,'SET_UR_ALPHA',24,bold=True)
 d.rect(965,35,490,690,'device',fill='#F8FAFE');d.text(995,85,'UR_ALPHA',27,bold=True)
 for i,(rec,target) in enumerate([('COMM','UR_COMM.SET_UR'),('','UR_TRANSPORT.SET_UR'),('MOTION','MOTION.SET'),('PM','PM.SET'),('JOG','JOG.SET'),('SAFETY','SAFETY.SET_B')]):
  y=220+i*75
  if rec:d.rect(110,y,420,52,'comm' if rec=='COMM' else 'feature');d.text(130,y+34,rec,21)
  d.rect(995,y,425,52,'comm' if i<2 else 'feature');d.text(1015,y+34,target,20)
  if i==1:d.path(f'M995 {y+26}H840V246H530',fam='comm',dash=True)
  else:d.path(f'M995 {y+26}H530',fam='comm' if i==0 else 'feature',dash=True)
 d.path('M1090 130H575','app');d.label(810,115,'SET_UR = ADR(SET_UR_ALPHA)',19,'app')
 d.label(775,700,'BindSettings',18)
 for y,rec,block,port,fam in [(785,'SET_GRIPPER','GRIPPER','SET_GR','feature'),(905,'SET_PICK','PICK','SET_E','skill')]:
  d.rect(70,y,505,75,'app');d.text(95,y+46,rec,22,bold=True)
  d.rect(965,y,490,75,fam);d.text(995,y+32,block,23,bold=True);d.text(995,y+58,port,18,color='#657185')
  d.path(f'M965 {y+39}H575','app');d.label(770,y+22,f'{port} = ADR({rec})',18,'app')
 d.label(780,1030,'ADR: address of the settings variable',18)
 return d

def f08():
 d=D(1500,780);d.text(35,95,'Editable parameters',22,bold=True);d.text(35,290,'Active task',22,bold=True);d.text(35,500,'Live inputs',22,bold=True)
 d.rect(300,55,470,90,'app');d.label(535,111,'Approach = 50 mm',22,'app');d.rect(770,55,650,90,'app');d.label(1095,111,'Approach = 30 mm',22,'app');d.label(770,30,'Edit',18,'app')
 d.rect(430,245,570,110,'skill');d.label(715,289,'Pickup A',24,'skill');d.label(715,326,'50 mm retained',21,'skill')
 d.rect(1110,245,310,110,'skill');d.label(1265,289,'Pickup B',24,'skill');d.label(1265,326,'30 mm',21,'skill')
 for x in [430,1110]:d.path(f'M{x} 145V245','app');d.label(x+95,202,'Snapshot at acceptance',17,'app')
 d.rect(300,455,1120,86,'comm');d.label(860,506,'Permission and sensor feedback checked continuously',21,'comm')
 for x in range(450,1420,120):d.path(f'M{x} 455V365','comm',dash=True)
 d.path('M300 590H1420');d.label(1380,620,'Time',17)
 d.path('M490 655V735','device');d.dot(490,735,'device');d.label(600,700,'Approach distance',18,'device');d.path('M440 735H540',arrow=False);d.label(1160,716,'Illustrative distances',17)
 return d

def f09():
 d=D(1450,750);d.card(40,70,290,140,'Application',None,'app');d.card(580,70,290,140,'PICK',None,'skill');d.card(1100,70,290,140,'Robot',None,'device')
 d.path('M330 105H580');d.label(455,79,'New request · 42',19)
 d.path('M580 175H330','comm',dash=True);d.label(455,202,'Accepted task · 7',19,'comm')
 d.path('M870 140H1100');d.label(985,110,'Movement request',18)
 d.rect(1100,290,290,140,'device');d.label(1245,335,'Robot execution 91',23,'device');d.label(1245,374,'Native command 18',19,'device');d.path('M1245 210V290','device')
 d.rect(580,495,290,140,'ok');d.label(725,540,'Matching result',24,'ok');d.label(725,582,'Execution 7 · success',20,'ok')
 d.path('M1100 360H990V565H870','comm',dash=True)
 d.path('M580 565H185V210','comm',dash=True);d.label(385,543,'Continue after matching result',18,'comm')
 d.rect(40,300,290,140,'base');d.label(185,345,'Old result',22);d.label(185,382,'Execution 6 · success',19)
 d.path('M330 370H475V495H580',dash=True,arrow=False);d.icon(455,455,'cross','error');d.label(450,420,'Different execution',17,'error')
 d.label(1170,700,'Illustrative IDs',17)
 return d

def lanes(d,names,xs,top=110,bottom=700,fams=None):
 for i,(name,x) in enumerate(zip(names,xs)):
  fam=(fams or ['app','skill','device'])[i];d.rect(x-135,30,270,65,fam);d.label(x,71,name,22,fam);d.path(f'M{x} {top}V{bottom}',dash=True,arrow=False,width=1)

def f10():
 d=D(1400,830);xs=[210,680,1180];lanes(d,['Application','PickAt','Robot / gripper'],xs,bottom=765)
 for a,b,y,t,f in [(210,680,145,'Request','base'),(680,210,215,'Accepted receipt','comm'),(680,1180,290,'Equipment checks + actions','base'),(1180,680,590,'Matching equipment result','comm'),(680,210,650,'Final result · success','comm')]:
  d.path(f'M{a} {y}H{b}',f,dash=f=='comm');d.label((a+b)/2,y-16,t,19,f)
 d.rect(1157,300,46,260,'device');d.label(1040,425,'Movement + grip',18,'device')
 d.rect(90,250,240,330,'app');d.label(210,410,'Wait for result',20,'app')
 d.path('M1180 450H940V735H680','error',dash=True);d.label(1005,708,'Object signal missing',18,'error');d.path('M680 735H210','error',dash=True);d.label(445,717,'Alternative: failure',19,'error')
 return d

def f11():
 d=D(1550,820);xs=[150,450,750,1050,1380];lanes(d,['PICK','Robot / device','Communication','Adapter / transport','Controller'],xs,bottom=735,fams=['skill','device','comm','comm','base'])
 for a,b,y,t in [(150,450,160,'Target'),(450,750,220,'Command 18'),(750,1050,280,'Native request'),(1050,1380,340,'Publish command 18')]:d.path(f'M{a} {y}H{b}');d.label((a+b)/2,y-16,t,18)
 d.rect(1358,355,44,240,'device');d.label(1300,438,'Running',18,'device')
 d.path('M1380 395H1050','comm',dash=True);d.label(1215,378,'Accepted · 18',18,'comm')
 for a,b,y,t in [(1380,1050,610,'Completed · 18'),(1050,750,650,'Matching feedback'),(750,450,690,'Command result · 18'),(450,150,730,'Child execution result')]:d.path(f'M{a} {y}H{b}','comm',dash=True);d.label((a+b)/2,y-15,t,17,'comm')
 d.rect(610,405,280,105);d.label(750,444,'Old result · command 17',18);d.icon(726,458,'cross','error',.6);d.path('M750 510V580',fam='error',dash=True,arrow=False);d.label(750,575,'Does not complete 18',17,'error')
 d.label(380,790,'Several PLC cycles',18);d.label(1250,790,'Illustrative IDs',17)
 return d

def f12():
 d=D(1450,650);d.card(35,190,340,260,'UR communication',None,'comm');d.icon(160,325,'comm','comm',1.8)
 d.card(1080,190,330,260,'UR controller',None,'base');d.icon(1195,320,'screen','base',1.8)
 for y,t,ss,fam,rev in [(140,'Dashboard','Power / brake requests','base',False),(320,'URScript','MoveL / supported outputs','skill',False),(510,'RTDE','Joint / TCP / status data','comm',True)]:
  d.rect(475,y-70,505,125,fam);d.label(727,y-23,t,25,fam);d.label(727,y+15,ss,19,fam)
  if rev:d.path(f'M1080 {y}H980',fam);d.path(f'M475 {y}H375',fam)
  else:d.path(f'M375 {y}H475',fam);d.path(f'M980 {y}H1080',fam)
 # The sloped outer paths connect each channel to the same two endpoints.
 d.path('M375 140V260',arrow=False);d.path('M375 450V510',arrow=False);d.path('M1080 140V260',arrow=False);d.path('M1080 450V510',arrow=False)
 d.label(725,620,'Primary data directions',17)
 return d

def f13():
 d=D(1450,680)
 panels=[(35,'Waiting for permission','base',[('Connection','Connected'),('Ready for work','No'),('Motion','Stopped · valid'),('Feedback','Current')]),(510,'Command running','device',[('Connection','Connected'),('Ready for work','Yes'),('Motion','Moving'),('Feedback','Current')]),(985,'Feedback stale','warn',[('Connection','Connected'),('Ready for work','Not established'),('Motion','Unknown'),('Feedback','Invalid / stale')])]
 for x,t,f,rows in panels:
  d.rect(x,55,430,480,f);d.text(x+25,100,t,24,bold=True)
  for i,(k,v) in enumerate(rows):
   y=165+i*85;d.text(x+25,y,k,17,color='#657185');d.text(x+25,y+33,v,21,bold=True)
 d.text(1010,590,'Previous: stopped',19,color='#798597');d.path('M1005 581H1205','error',arrow=False);d.text(1010,625,'Current motion: unknown',21,color=C['warn'][0],bold=True)
 return d

def isoaxis(d,x,y,label):
 for dx,dy,t,c in [(75,30,'X','#BD515B'),(-56,32,'Y','#22806A'),(0,-78,'Z','#2463AA')]:
  d.add(f'<path d="M{x} {y}l{dx} {dy}" fill="none" stroke="{c}" stroke-width="2.8"/>');d.text(x+dx+6,y+dy-5,t,17,color=c)
 d.dot(x,y,'base',4);d.text(x+10,y+55,label,21,bold=True)

def f14():
 d=D(1450,800)
 d.add('<path d="M110 585L860 710L1280 490L560 365Z" fill="#F8FAFE" stroke="#D8E1EC" stroke-width="1.3"/>')
 # Articulated arm and one fixture, schematic projection.
 d.add('<g fill="none" stroke="#2463AA" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"><path d="M350 540V445L475 245L650 325L730 265"/></g>')
 for x,y in [(350,445),(475,245),(650,325)]:d.add(f'<circle cx="{x}" cy="{y}" r="24" fill="#EAF2FC" stroke="#2463AA" stroke-width="3"/>')
 d.add('<path d="M290 555L390 575L440 545L340 525Z" fill="#EAF2FC" stroke="#2463AA" stroke-width="2"/>')
 d.add('<path d="M730 265L788 316" stroke="#7855AB" stroke-width="22"/><path d="M780 305L803 295M780 305L775 332" fill="none" stroke="#7855AB" stroke-width="5"/>')
 d.add('<path d="M785 520L1000 560L1125 495L915 455Z M785 520V590L1000 630V560M1000 630L1125 565V495" fill="#F1EBF9" stroke="#A89ABB" stroke-width="1.5"/>')
 isoaxis(d,140,610,'WRF');isoaxis(d,350,550,'BRF');isoaxis(d,900,500,'CRF');isoaxis(d,730,265,'Flange');isoaxis(d,795,325,'TCP / TRF')
 d.path('M190 595Q250 565 320 554','base',dash=True);d.label(245,535,'Installation',17)
 d.path('M440 555Q650 660 850 540','feature',dash=True);d.label(655,642,'Fixture transform',17,'feature')
 d.dot(986,518,'skill',8);d.text(1000,545,'Target',20,bold=True)
 d.rect(1000,80,390,200,'base');d.text(1025,120,'One physical target',23,bold=True);d.text(1025,171,'CRF: (x_c, y_c, z_c)',21);d.text(1025,217,'BRF: (x_b, y_b, z_b)',21)
 d.path('M986 510Q1190 400 1190 280','skill',dash=True,arrow=False)
 d.label(1180,745,'Schematic · configured transforms',17)
 return d

def f15():
 d=D(1450,850)
 for x,title,vertical in [(45,'BRF X · 10 mm',False),(755,'TRF X · 10 mm',True)]:
  d.rect(x,45,650,460,'device',fill='#FAFCFF');d.text(x+30,92,title,25,bold=True)
  ox=x+230;oy=350;d.axis(ox,oy,135,prefix='B');d.axis(ox,oy,90,rot=90,prefix='T');d.dot(ox,oy,'device',7)
  d.add(f'<rect x="{ox-20}" y="{oy-82}" width="40" height="70" rx="5" fill="#F1EBF9" stroke="#7855AB" stroke-width="2"/>')
  if vertical:d.path(f'M{ox} {oy}V{oy-175}','skill',width=4);d.dot(ox,oy-175,'skill',7)
  else:d.path(f'M{ox} {oy}H{ox+175}','skill',width=4);d.dot(ox+175,oy,'skill',7)
  d.text(x+380,440,'TCP start',18);d.path(f'M{x+375} 427L{ox+8} {oy+8}',dash=True,arrow=False)
 d.rect(45,560,1360,235,'base',fill='#FAFBFD');d.text(75,605,'Orientation change',23,bold=True)
 d.dot(515,680,'device',8);d.path('M515 680L610 680','device',arrow=False);d.path('M515 680L558 595','feature',arrow=False);d.path('M590 680A75 75 0 0 0 550 613','skill');d.text(650,665,'Pivot: current TCP',23,bold=True);d.text(650,704,'Reference-frame origin stays fixed',20,color='#657185');d.label(1160,765,'Illustrative displacement',17)
 return d

def f16():
 d=D(1500,820)
 for x,t in [(30,'MoveL'),(530,'MoveJ'),(1030,'Explicit joints')]:d.rect(x,40,440,440,'device',fill='#FAFCFF');d.text(x+25,85,t,26,bold=True)
 for x in [30,530]:
  d.dot(x+80,360,'device',8);d.dot(x+350,180,'skill',8);d.text(x+45,403,'Start',18);d.text(x+310,151,'Target',18)
 d.path('M110 360L380 180','device',width=3)
 d.path('M610 360C675 100 825 420 880 180','device',width=3)
 d.robot(1120,270,.7);d.lines(1250,160,['q1 = …','q2 = …','q3 = …','q4 = …','q5 = …','q6 = …'],19)
 d.label(750,520,'Paths are schematic; no predicted controller trajectory',18)
 d.rect(130,575,1240,195,'base',fill='#FAFBFD');d.text(160,615,'Same TCP pose · different arm postures',22,bold=True)
 d.path('M470 730L500 660L620 670L710 710','device',arrow=False,width=8);d.path('M470 730L590 750L650 630L710 710','feature',dash=True,arrow=False,width=5);d.dot(710,710,'skill',7);d.text(760,715,'TCP',21,bold=True)
 return d

def f17():
 d=D(1500,760)
 for x,t,sub,f in [(30,'Request / defaults',['0 → configured default'],'app'),(410,'Device checks',['Target + dynamics'],'device'),(790,'Unit conversion',['mm/s → m/s'],'comm'),(1170,'Native limits',['Velocity + acceleration'],'base')]:
  d.card(x,50,300,155,t,sub,f)
  if x<1170:d.path(f'M{x+300} 126H{x+375}')
 d.rect(40,280,1400,160,'ok');d.text(70,325,'Linear speed',22,bold=True);d.text(350,325,'25 mm/s',25,bold=True);d.path('M530 317H670','ok');d.text(710,325,'0.025 m/s',25,bold=True);d.icon(1120,292,'check','ok');d.text(1180,325,'Within limit',21)
 d.text(350,401,'50 mm/s',25,bold=True);d.path('M530 393H670','error');d.text(710,401,'0.050 m/s > 0.025 m/s',23,color=C['error'][0],bold=True);d.icon(1120,369,'cross','error');d.text(1180,401,'Rejected',21,color=C['error'][0])
 d.rect(40,480,1400,85,'warn');d.text(70,532,'Acceleration',22,bold=True);d.text(350,532,'Checked independently · mm/s² → m/s²',22)
 d.rect(40,610,660,85,'device');d.label(370,662,'Software position / joint bounds',21,'device');d.rect(780,610,660,85,'base');d.label(1110,662,'Transport speed / acceleration limits',20)
 d.label(1100,735,'Illustrative configured limit · software checks',17)
 return d

def f18():
 d=D(1500,720)
 for x,t in [(30,'PICK holds access'),(530,'Release pending'),(1030,'Next eligible owner')]:d.rect(x,45,440,590,'base',fill='#FAFBFD');d.text(x+25,89,t,24,bold=True)
 for x in [30,530,1030]:
  d.rect(x+25,135,390,95,'skill');d.label(x+220,174,'Task reservation',21,'skill');d.label(x+220,207,'Execution / resource identity',16,'skill')
  d.rect(x+25,275,390,95,'feature');d.label(x+220,315,'Motion access',21,'feature');d.label(x+220,349,'Owner + token + valid evidence',16,'feature')
 d.label(250,452,'PICK: granted',23,'ok');d.icon(80,485,'cross','error');d.text(133,513,'JOG: refused',23,color=C['error'][0],bold=True)
 d.label(750,452,'PICK ending',23,'warn');d.label(750,510,'Wait for confirmed standstill',20,'warn');d.icon(730,555,'lock','feature')
 d.label(1250,452,'Stopped + released',23,'ok');d.label(1250,510,'JOG may acquire',23,'feature');d.label(1250,550,'Other checks still apply',18)
 d.path('M470 340H530');d.path('M970 340H1030')
 return d

def f19():
 d=D(1500,1010)
 for x,length,fy in [(200,95,120),(650,155,60)]:
  start=fy+35
  d.add(f'<rect x="{x-45}" y="{fy}" width="90" height="35" rx="5" fill="#EAF2FC" stroke="#2463AA" stroke-width="2"/><path d="M{x} {start}V{start+length}" stroke="#7855AB" stroke-width="20"/>')
  d.grip(x,start+length,part=False,scale=.7);d.dot(x,start+length+35,'skill',6);d.label(x,start+length+72,'TCP',21,'skill')
  d.path(f'M{x+80} {start}V{start+length+35}','feature',both=True);d.text(x+100,180,'Offset',18,color=C['feature'][0])
 d.path('M140 285H750',dash=True,arrow=False);d.label(425,355,'Same physical target',20)
 d.label(205,36,'Flange + gripper',21,'device');d.label(650,36,'Longer tool',21,'device')
 d.rect(1070,55,370,265,'base');d.label(1255,97,'Bare flange · TOOL = 0',21);d.add('<rect x="1205" y="130" width="100" height="35" rx="5" fill="#EAF2FC" stroke="#2463AA"/>');d.dot(1255,165,'skill',6);d.label(1255,211,'Explicit zero TCP',20);d.label(1255,254,'Physical confirmation',19)
 # Two deliberately separate acknowledgement/configuration paths.
 for x,w,t,ss,f in [(40,400,'Commissioned mounting',['Controller TCP already confirmed'],'base'),(510,360,'SelectTool',['Acknowledge selection'],'device'),(940,500,'Acknowledged TCP',['READY + stopped + valid tool'],'ok')]:d.card(x,410,w,145,t,ss,f)
 d.path('M440 482H510');d.path('M870 482H940')
 for x,w,t,ss,f in [(40,300,'Mounted tool',['Physical confirmation'],'feature'),(390,300,'Native TCP request',['Correlated command'],'comm'),(740,300,'Matching success',['Controller response'],'comm'),(1090,350,'Synchronized TCP',['Motion checks apply'],'ok')]:d.card(x,660,w,150,t,ss,f)
 for x in [340,690,1040]:d.path(f'M{x} 735H{x+50}')
 d.label(740,910,'Acknowledgement and native TCP transmission are separate paths',20)
 return d

def f20():
 d=D(1500,800)
 panels=[(30,'Command completed',False,False,[('Command','Success'),('Grip','Unknown'),('Object','Unknown')]),(530,'Closed without a part',False,True,[('Command','Success'),('Grip','Closed · valid'),('Object','Absent · valid')]),(1030,'Part confirmed',True,True,[('Command','Success'),('Grip','Closed · valid'),('Object','Present · valid')])]
 for x,t,part,closed,rows in panels:
  d.rect(x,45,440,650,'feature',fill='#FBF9FD');d.text(x+25,92,t,24,bold=True);d.grip(x+220,240,part,closed,1.4)
  for i,(a,b) in enumerate(rows):
   y=405+i*75;d.text(x+25,y,a,17,color='#657185');d.text(x+25,y+30,b,22,bold=True)
 d.icon(1170,635,'check','ok',.7);d.text(1210,658,'Evidence satisfied',20,color=C['ok'][0],bold=True)
 d.label(750,755,'Pickup configured to require independent object evidence',20)
 return d

def f21():
 d=D(1500,900)
 chain=[(30,260,'Measured pose',['Valid + stopped feedback'],'device'),(345,240,'Touchup',['Convert to point frame'],'feature'),(640,245,'Edit record',['Name / ID · frame','Cartesian pose'],'feature'),(940,240,'SaveEditedPoint',['Accept edit'],'feature'),(1235,235,'Active points',['Live collection'],'feature')]
 for x,w,t,ss,f in chain:d.card(x,65,w,175,t,ss,f)
 for a,b in [(290,345),(585,640),(885,940),(1180,1235)]:d.path(f'M{a} 150H{b}')
 d.rect(950,390,500,150,'base');d.icon(980,420,'file','base',1.5);d.text(1050,445,'Saved file',25,bold=True);d.text(980,505,'Busy / done / error',21,color='#657185')
 d.path('M1350 240V390');d.label(1390,330,'File save',18)
 d.rect(470,610,430,145,'base');d.label(685,660,'Load + validation',24);d.label(685,709,'Candidate collection',20)
 d.path('M1050 540V680H900');d.label(1060,620,'Explicit file load',19)
 d.path('M685 610V305H1350V240','comm');d.label(1070,288,'Replace live data after validation',18,'comm')
 d.label(750,835,'Accepting an edit and completing a file write are separate operations',20)
 return d

def f22():
 d=D(1500,1040)
 d.text(35,45,'Normal release',23,bold=True)
 for y,t in [(120,'Direction'),(220,'Held'),(320,'Heartbeat'),(420,'Motion / stop')]:d.text(35,y,t,20,bold=True)
 d.rect(280,85,630,55,'feature');d.label(595,121,'+X',20,'feature');d.rect(910,85,500,55);d.label(1160,121,'None',20)
 d.path('M280 225H360V180H910V225H1410','feature',arrow=False,width=2.5)
 for x in range(360,910,80):d.path(f'M{x} 330V295','comm',arrow=False);d.dot(x,295,'comm',3)
 d.rect(360,385,550,65,'device');d.label(635,427,'Jog commands',21,'device');d.rect(910,385,330,65,'warn');d.label(1075,427,'Stop → confirm',20,'warn');d.rect(1240,385,170,65,'ok');d.label(1325,427,'Rearm',20,'ok')
 d.rule(500);d.text(35,550,'Heartbeat lost',23,bold=True)
 for y,t in [(625,'Held'),(725,'Heartbeat age'),(825,'Motion / stop')]:d.text(35,y,t,20,bold=True)
 d.path('M280 630H360V585H1410','feature',arrow=False,width=2.5)
 for x in [360,440,520,600]:d.path(f'M{x} 710V680','comm',arrow=False)
 d.path('M600 710L1050 650','warn',arrow=False,width=2.5);d.path('M1050 585V880','error',dash=True,arrow=False);d.label(1050,575,'500 ms freshness threshold',18,'error')
 d.rect(360,785,690,65,'device');d.label(705,827,'Jog commands',21,'device');d.rect(1050,785,360,65,'warn');d.label(1230,827,'Stop handling + checks',20,'warn')
 d.rect(280,920,1130,65,'base');d.label(845,961,'Mailbox IDs: parameter apply / explicit Stop · separate from hold heartbeat',19)
 return d

def f23():
 d=D(1500,900)
 for r in range(3):
  for c in range(4):
   x=70+c*90;y=70+r*85;d.rect(x,y,70,65,'skill' if (r,c)==(1,2) else 'base',r=6);d.label(x+35,y+42,str(r*4+c+1),22,'skill' if (r,c)==(1,2) else 'base')
 d.text(510,115,'Next position: 7',27,bold=True);d.text(510,163,'Owner 1 · placement 42',23);d.text(510,211,'Configured start + spacing',20,color='#657185')
 d.card(1010,70,420,200,'Count = 6',['Target reserved','No count change yet'],'feature')
 for x,w,t,ss,f in [(40,290,'Reserve',['Owner 1 · placement 42'],'feature'),(390,290,'Move / place',['Application / skill'],'skill'),(740,330,'Confirm placement',['Verified placement'],'feature'),(1130,300,'Count = 7',['Matching confirmation'],'ok')]:d.card(x,400,w,160,t,ss,f)
 for a,b in [(330,390),(680,740),(1070,1130)]:d.path(f'M{a} 480H{b}')
 d.path('M535 560V690H740','error');d.rect(740,635,330,130,'error');d.label(905,680,'Placement failed',23,'error');d.label(905,724,'Count stays 6',21,'error')
 d.path('M1280 560V810H1110V590H905V560','comm',dash=True);d.label(1120,846,'Repeat matching confirmation: count stays 7',18,'comm')
 return d

def f24():
 d=D(1800,630)
 entries=[('Check request',['Validate + snapshot'],'app'),('Accepted',['ACCEPTED'],'skill'),('Reserve / start',['Resources + OnStart'],'feature'),('Run task',['EXECUTING'],'skill'),('Finish / release',['Actions + reservations'],'feature'),('Final result',['Matching execution'],'base')]
 for i,(t,ss,f) in enumerate(entries):
  x=25+i*295;d.card(x,100,265,165,t,ss,f)
  if i<5:d.path(f'M{x+265} 180H{x+290}')
 d.rect(610,400,565,135,'error');d.label(892,449,'Reservation / startup failure',25,'error');d.label(892,492,'Accepted request → failure handling',21,'error')
 d.path('M747 265V400','error');d.path('M1175 467H1665V265','error');d.label(1410,444,'Cleanup + failed result',20,'error')
 return d

def f25():
 d=D(1500,850)
 for y,t in [(100,'PickAt step'),(260,'Outgoing request'),(420,'Robot movement'),(580,'Returning result')]:d.text(35,y,t,21,bold=True)
 for x in [330,530,730,930,1130,1330]:d.path(f'M{x} 35V720',dash=True,arrow=False,width=.8)
 d.rect(280,60,850,75,'skill');d.label(705,108,'Step 0 · approach',24,'skill');d.rect(1130,60,300,75,'skill');d.label(1280,108,'Step 10 · target',22,'skill')
 d.card(285,200,250,110,'Send once',None,'device',icon='play');d.label(410,335,'Robot execution 91',18,'device')
 d.rect(330,380,800,80,'device');d.label(730,431,'One movement · repeated status checks',22,'device')
 for x in [530,730,930]:d.path(f'M{x} 380V150','comm',dash=True);d.label(x,180,'Check 91',16,'comm')
 d.rect(530,540,260,85,'base');d.label(660,576,'Old execution 90',19);d.label(660,603,'No advance',18,'error');d.icon(812,557,'cross','error',.7)
 d.rect(990,540,440,85,'ok');d.label(1210,592,'91 · matching success',22,'ok');d.path('M1130 540V135','ok')
 d.rect(280,735,1150,65,'error');d.label(855,778,'Refusal / failure → handle problem; no normal step advance',21,'error')
 d.label(1280,685,'Later PLC cycles →',18);d.label(1270,830,'Illustrative IDs',16)
 return d

def f26():
 d=D(1500,780);d.text(35,105,'Task phases',21,bold=True)
 phases=[(290,260,'Approach'),(550,200,'Target'),(750,220,'Grip'),(970,280,'Withdraw'),(1250,180,'Finish checks')]
 for x,w,t in phases:d.rect(x,65,w,80,'skill');d.label(x+w/2,115,t,21,'skill')
 for y,t,f in [(235,'Robot reserved','device'),(365,'Gripper reserved','feature')]:
  d.text(35,y+45,t,22,bold=True);d.rect(290,y,1140,90,f);d.label(860,y+55,'PICK owns the reservation',23,f)
 d.path('M790 235V145','base',dash=True,arrow=False);d.label(825,198,'Robot may be stationary',18)
 d.card(360,540,380,135,'Competing request',['Unrelated caller'],'base');d.path('M550 540V455','error');d.icon(533,480,'cross','error',.8);d.text(775,613,'Refused while reserved',23,color=C['error'][0],bold=True)
 d.path('M1430 235V675H1280','ok');d.label(1300,710,'Release after checks succeed',20,'ok')
 d.label(680,750,'Task reservations do not bypass movement permission',20)
 return d

def f27():
 d=D(1500,900);d.rect(30,40,1440,280,'base',fill='#FAFBFD');d.text(60,85,'Sequential',25,bold=True)
 d.card(80,135,355,130,'Handling task',['Matching child result'],'skill');d.card(575,135,320,130,'Success',['Current execution'],'ok');d.card(1030,135,355,130,'Move to WAIT',['Same robot'],'device')
 d.path('M435 200H575');d.path('M895 200H1030')
 d.rect(30,365,1440,440,'base',fill='#FAFBFD');d.text(60,410,'Concurrent',25,bold=True)
 d.card(140,460,380,130,'Device action A',['Equipment A'],'device');d.card(140,630,380,130,'Device action B',['Equipment B'],'device')
 d.path('M90 610V525H140');d.path('M90 610V695H140')
 d.rect(680,520,310,150,'ok');d.label(835,574,'Join',25,'ok');d.label(835,623,'Both succeed',22,'ok');d.path('M520 525H600V570H680');d.path('M520 695H600V620H680')
 d.card(1110,520,300,150,'Continue',None,'skill');d.path('M990 595H1110')
 d.path('M520 720H1020','error');d.label(810,750,'Failed branch blocks success',20,'error');d.icon(1035,698,'cross','error',.8)
 d.label(750,860,'Application-defined patterns · participating instances are called by the application',19)
 return d

def f28():
 d=D(1500,930)
 d.dot(120,315,'device',8);d.text(65,350,'Start',21);d.path('M120 315C80 80 260 90 375 170','device',width=3);d.label(210,130,'0 · MoveJ',21,'device')
 d.dot(375,170,'device',7);d.text(420,173,'Approach',23,bold=True)
 d.path('M375 180V500','device',width=3);d.label(255,310,'10 · MoveL',21,'device');d.dot(375,510,'skill',8);d.text(425,550,'Target',23,bold=True)
 d.grip(375,475,True,True,.9);d.path('M455 510V180','device',width=3);d.label(565,355,'30 · MoveL',21,'device')
 d.path('M300 215V440','feature');d.text(50,430,'Towards target',20,color=C['feature'][0])
 steps=[('0','Joint approach'),('10','Linear target move'),('20','Grip'),('25','Verify grip / object'),('30','Linear withdrawal'),('40','Completion checks')]
 for i,(n,t) in enumerate(steps):
  y=45+i*112;d.rect(800,y,625,86,'skill');d.text(825,y+52,n,24,bold=True);d.text(915,y+52,t,24)
  if i<5:d.path(f'M1112 {y+86}V{y+112}')
 d.rect(40,740,1385,115,'comm');d.label(732,785,'Match movement / gripper results before advancing',22,'comm');d.label(732,825,'Object evidence before lifting when required',20,'comm')
 d.label(460,895,'Schematic path · no unconditional home move',18)
 return d

def f29():
 d=D(1500,850)
 for x,t in [(250,'Pick'),(1180,'Place')]:
  d.dot(x,210,'device',8);d.text(x-65,170,t+' approach',22,bold=True);d.dot(x,490,'skill',8);d.label(x,535,t+' target',23,'skill');d.grip(x,455,x==250,True,.75)
 d.path('M250 220V470','device',width=3);d.label(150,355,'MoveL',22,'device')
 d.path('M320 490V210','device',width=3);d.label(385,355,'MoveJ',22,'device')
 d.path('M330 210H1100','device',width=3);d.label(725,242,'MoveJ transfer',21,'device')
 d.dot(720,75,'skill',7);d.path('M320 210L720 75L1180 210','skill',dash=True,width=2.5);d.label(740,40,'Optional application-defined middle target',20,'skill')
 d.path('M1180 220V470','device',width=3);d.label(1070,355,'MoveL',22,'device');d.path('M1250 490V210','device',width=3);d.label(1320,355,'MoveJ',22,'device')
 d.label(250,590,'Grip + part checks',21,'feature');d.label(1180,590,'Release + part checks',21,'feature')
 d.rect(70,660,1360,95,'feature');d.label(750,718,'Robot + gripper reserved throughout the transfer',24,'feature')
 d.label(750,813,'Own PickPlace sequence · paths are schematic',19)
 return d

def f30():
 d=D(1500,850)
 rows=[(120,'Robot pose','device'),(280,'Pressed signal','feature'),(405,'Signal validity','feature'),(530,'Hold permission','app'),(655,'Retract permission','app')]
 for y,t,f in rows:d.text(35,y,t,21,bold=True)
 d.path('M320 140H420L575 195H1090L1300 100','device',arrow=False,width=3);d.label(420,90,'Approach',19,'device');d.label(655,230,'Target / press',19,'device');d.label(1230,70,'Withdraw',19,'device')
 for y,rise,t in [(280,690,'Pressed'),(405,320,'Valid'),(530,320,'Permitted'),(655,1090,'Retract allowed')]:
  d.path(f'M300 {y+20}H{rise}V{y-25}H1390','feature' if y<500 else 'app',arrow=False,width=2.5);d.label(1250,y-43,t,18,'feature' if y<500 else 'app')
 for x,t in [(690,'Press confirmed'),(1090,'Retract authorized')]:d.path(f'M{x} 245V700',dash=True,arrow=False);d.label(x,745,t,20)
 d.label(820,810,'External process inputs',20,'app')
 return d

def f31():
 d=D(1500,960);d.dot(300,100,'device',8);d.label(300,65,'Search start',23,'device');d.path('M300 110V610','device',dash=True,width=3);d.dot(300,610,'base',7);d.label(300,650,'Maximum end',22)
 d.path('M300 110V360','device',width=4);d.dot(300,360,'skill',9);d.label(155,348,'Sensor transition',20,'skill');d.label(175,391,'Capture position',20,'skill')
 d.rect(570,295,380,130,'device');d.label(760,342,'Interrupt movement',23,'device');d.label(760,386,'Confirm stop',22,'device');d.path('M310 360H570','skill')
 d.rect(1070,295,365,130,'feature');d.label(1252,342,'Retraction permitted',23,'feature');d.label(1252,386,'Then withdraw',22,'feature');d.path('M950 360H1070')
 d.path('M420 590V130','device',width=3);d.label(495,520,'Retract',21,'device')
 d.rect(570,55,865,120,'error');d.label(1002,99,'Sensor already active before search',23,'error');d.label(1002,143,'Reject / fail initial check',21,'error')
 d.rect(570,520,865,120,'warn');d.label(1002,564,'End reached without detection',23,'warn');d.label(1002,607,'No successful detection result',21,'warn');d.path('M308 610H570','warn')
 d.rect(70,740,620,140,'skill');d.label(380,791,'FindObjectZ',24,'skill');d.label(380,837,'Calculated search result',21,'skill')
 d.rect(780,740,650,140,'skill');d.label(1105,791,'Unstack',24,'skill');d.label(1105,837,'Store measured target before retracting',21,'skill')
 d.label(750,930,'Software-supervised search and stop checks',18)
 return d

def f32():
 d=D(1500,850);xs=[190,750,1280];lanes(d,['DetectColor','Camera','Application classifier'],xs,bottom=765,fams=['skill','device','app'])
 for a,b,y,t,f in [(190,750,145,'Select scene','base'),(190,750,240,'Request measurement','base'),(750,190,345,'Measurement execution 91','comm'),(750,1280,425,'Measurement data · 91','comm'),(1280,190,660,'Classification valid · ID 91 · Light / Dark','comm')]:
  d.path(f'M{a} {y}H{b}',f,dash=f=='comm');d.label((a+b)/2,y-18,t,20,f)
 d.rect(1060,490,400,100,'base');d.label(1260,530,'Old classification · ID 90',21);d.label(1260,563,'Not accepted for 91',19,'error');d.icon(1010,515,'cross','error',.8)
 d.rect(55,700,460,90,'skill');d.label(285,755,'Matched Light / Dark result',23,'skill');d.label(1270,818,'Illustrative IDs',17)
 return d

def f33():
 d=D(1600,1100);xs=[190,590,990,1400];lanes(d,['Robot','Changer axis','Tool','External exchange'],xs,bottom=1020,fams=['device','device','feature','app'])
 d.path('M190 145H1400','app');d.label(795,127,'Request movement-zone permission',21,'app');d.path('M1400 205H190','comm',dash=True);d.label(795,188,'External permission',20,'comm')
 d.rect(70,250,240,90,'device');d.label(190,305,'Move to changer',21,'device');d.rect(470,250,240,90,'device');d.label(590,305,'Position changer',21,'device');d.path('M310 295H470','device');d.path('M590 355H190','comm',dash=True);d.label(390,342,'Changer ready',17,'comm');d.path('M190 390H990');d.label(590,373,'Stop old tool',21)
 d.path('M190 470H1400');d.label(795,452,'Exchange request · target tool ID',21)
 d.path('M1400 550H190','comm',dash=True);d.label(795,532,'Mounted-tool evidence · matching ID',20,'comm')
 d.rect(65,615,260,95,'comm');d.label(195,655,'Native TCP request',21,'comm');d.label(195,688,'Matching confirmation',18,'comm')
 d.path('M190 755H990');d.label(590,737,'Reset / recover / start new tool as needed',20)
 d.path('M990 825H190','comm',dash=True);d.label(590,807,'New tool confirmed + ready',20,'comm')
 d.rect(60,925,270,85,'device');d.label(195,976,'Withdraw',23,'device')
 d.rect(1080,640,460,150,'error');d.label(1310,685,'Mounting / TCP not confirmed',23,'error');d.label(1310,733,'Progress blocked',22,'error')
 return d

def f34():
 d=D(1500,900);d.card(520,35,460,125,'Application',['Owns + cycles the instances'],'app')
 d.card(45,330,360,160,'CELL',['Coordination'],'base');d.card(565,330,380,160,'Devices',['Required / optional'],'device');d.card(1090,330,360,160,'Processes',['Registered instances'],'skill')
 for x in [225,755,1270]:d.path(f'M750 160V245H{x}V330','app');d.label(x,290,'Cyclic call',19,'app')
 d.path('M405 430H565','comm',dash=True,both=True);d.label(485,528,'Status / requests',17,'comm')
 d.path('M225 490V615H1270V490','comm',dash=True,both=True);d.label(750,647,'Status / requests',19,'comm')
 d.rect(520,720,450,85,'device');d.label(745,773,'Global-stop participation: separate flag',20,'device')
 d.label(750,860,'Illustrative integration · CELL does not cycle registered FB bodies',20)
 return d

def f35():
 d=D(1500,780)
 d.card(35,65,390,145,'Mode',None,'base');d.card(555,65,390,145,'Selected process',None,'skill');d.card(1075,65,390,145,'Start request',None,'app');d.path('M425 137H555');d.path('M945 137H1075')
 for i,(t,f) in enumerate([('None','base'),('Manual','base'),('Automatic','ok')]):d.rect(65,270+i*105,330,75,f);d.label(230,317+i*105,t,23,f)
 d.path('M395 517H490V270H750V210','ok');d.label(605,307,'Automatic required',19,'ok')
 d.rect(550,365,900,245,'skill');d.text(580,410,'One active process',26,bold=True)
 d.rect(590,460,325,85,'device');d.label(752,511,'Child action A',22,'device');d.rect(1030,460,325,85,'device');d.label(1192,511,'Child action B',22,'device')
 d.path('M1270 210V365');d.label(1330,278,'Dispatch',19)
 d.rect(550,660,900,75,'app');d.label(1000,706,'Device manual permissions: separate application connections',20,'app')
 return d

def f36():
 d=D(1500,980)
 for x,y,w,t,ss,f in [(45,50,420,'Start checks',['Ready · Automatic · selected','Current standstill evidence'],'base'),(565,50,420,'Component active?',None,'skill'),(565,300,420,'Component Start',['Wait for matching completion'],'skill'),(565,560,420,'StartExecution',['Retain process execution ID'],'skill'),(1050,560,400,'Start operation done',['Dispatch result only'],'ok')]:d.card(x,y,w,160,t,ss,f)
 d.path('M465 130H565');d.path('M775 210V300');d.label(825,270,'No',19)
 d.path('M985 130H1030V500H775V560');d.label(1160,330,'Already active',20)
 d.path('M775 460V560');d.label(775,515,'Matched success',18)
 d.path('M985 640H1050','ok');d.rect(1050,795,400,120,'base');d.label(1250,839,'Process final result',23);d.label(1250,882,'Observed separately',21);d.path('M1250 720V795',dash=True)
 d.rect(45,560,420,160,'error');d.label(255,610,'Prerequisites lost / failure',23,'error');d.label(255,658,'No process run launched',21,'error');d.path('M255 210V560','error')
 return d

def f37():
 d=D(1600,950)
 for i,(t,ss,f) in enumerate([('Mode requested',['Manual recorded'],'app'),('Stop handling',['Cancel pending launch'],'warn'),('Work settled',['Valid stationary evidence'],'device'),('Mode applied',['Manual'],'base')]):
  x=35+i*395;d.card(x,80,345,160,t,ss,f)
  if i<3:d.path(f'M{x+345} 160H{x+390}')
 d.rect(35,310,1135,95,'warn');d.label(602,368,'Stop latch remains active',25,'warn')
 d.rect(430,490,740,135,'error');d.label(800,537,'Feedback unknown',25,'error');d.label(800,583,'Standstill cannot be confirmed',22,'error');d.path('M997 240V490','error')
 d.rect(35,720,520,140,'base');d.label(295,768,'Control-request timeout',23);d.label(295,817,'Diagnostic result may end',21)
 d.rect(650,720,520,140,'warn');d.label(910,768,'Physical stop supervision',23,'warn');d.label(910,817,'Continues until evidence resolves',20,'warn');d.path('M555 790H650','warn')
 d.rect(1230,420,335,190,'feature');d.label(1397,466,'Reset / recovery',23,'feature');d.label(1397,510,'Separate decision',21,'feature');d.label(1397,555,'before next Start',21,'feature');d.path('M1392 240V420','feature')
 d.label(800,920,'Motion evidence supplied by the application',20,'app')
 return d

def f38():
 d=D(1450,800)
 for y,t,v,f in [(60,'Cell','80%','base'),(265,'Device','100%','device'),(470,'Task','60%','skill')]:
  d.card(45,y,325,145,t,None,f);d.text(220,y+100,v,36,bold=True,anchor='middle');d.path(f'M370 {y+72}H515V337H620',f)
 d.rect(620,245,300,185,'base');d.label(770,305,'Minimum',27);d.label(770,375,'60%',43)
 d.card(1045,245,360,185,'Movement path',['Application propagates','the calculated override'],'device');d.path('M920 337H1045','app');d.label(982,214,'Application',19,'app')
 d.rect(620,535,785,110,'warn');d.label(1012,577,'Position, speed and acceleration limits',23,'warn');d.label(1012,617,'Additional checks outside the percentage calculation',19,'warn')
 d.label(725,740,'Illustrative percentages · standard-control calculation',19)
 return d

NAMES={3:'robot-connections',4:'component-states',5:'active-skill-and-pickups',6:'plc-cycle',7:'settings-connections',8:'parameter-editing',9:'request-ids',10:'request-to-result',11:'command-feedback',12:'ur-channels',13:'feedback-states',14:'reference-frames',15:'relative-frames',16:'movement-forms',17:'motion-limits',18:'motion-access',19:'tool-tcp',20:'gripper-object',21:'point-workflow',22:'jog-timing',23:'pallet-positions',24:'task-execution',25:'sequence-wait',26:'task-resources',27:'sequence-patterns',28:'pickat-path',29:'pickplace-path',30:'pressbutton-signals',31:'search-sequence',32:'camera-result',33:'tool-change',34:'cell-connections',35:'cell-selection',36:'cell-start',37:'cell-stop-mode',38:'cell-speed'}

def generate(numbers):
 for n in numbers:
  fn=globals()[f'f{n:02}'];d=fn();name=f'chapter02-{n:02}-{NAMES[n]}.svg';d.save(name);print(f'{n:02} {d.w} {d.h} {name}')

def gallery():
 files=sorted(OUT.glob('chapter02-*.svg'))
 style='body{margin:0;padding:20px;background:#eef1f5;font-family:Arial}main{display:grid;grid-template-columns:1fr 1fr;gap:20px}article{background:white;padding:12px}img{display:block;width:100%;height:420px;object-fit:contain}a{color:#536174;font-size:16px;text-decoration:none}p{margin:4px 0 0}@media(max-width:950px){main{grid-template-columns:1fr}}'
 body=''
 for f in files:
  n=int(f.name[10:12]);body+=f'<article id="c2-{n:02}"><a href="{f.name}"><img src="{f.name}" alt="C2-{n:02}" loading="lazy"/></a><p>C2-{n:02} · <a href="{f.stem}.png">PNG</a> · <a href="{f.name}">SVG</a></p></article>'
 (OUT/'chapter02-gallery.html').write_text(f'<!doctype html><html><head><meta charset="utf-8"><title>Chapter 2 figures</title><style>{style}</style></head><body><main>{body}</main></body></html>',encoding='utf8')
 manifest={
  'brief':'../thesis-chapter-02-image-placeholders.md',
  'scope':f'C2-01 through C2-{max(int(f.name[10:12]) for f in files):02}; the source files and thesis contain the versioned figure assets',
  'style':'A: light fills, family colors, outline icons, short English labels; no added figure titles',
  'editable_sources':'SVG; regenerate C2-03 through C2-38 with generate-chapter02-rest.py and C2-39 through C2-58 with generate-chapter02-39-58.py',
  'previews':'PNG at 2x SVG dimensions, rendered with render-chapter02.ps1',
  'evidence':'Conceptual and explanatory drawings based on source inspection; no build, runtime capture, hardware measurement or commissioned geometry',
  'insertion':'C2-01 through C2-58 are embedded in thesis chapter 2 as normal figures; captions and labels retained; portable PNG/SVG copies are in thesis/figures/chapter02',
  'source_checks':[
   'DOCUMENTATION chapters 01 through 09 and 11 through 13',
   'RUNTIME MAIN: bindings of PICK to robot/gripper, cyclic order and live permission',
   'FB_0_Component.Cyclic and FB_U_StateMachine.IsLegal: base lifecycle, reset/recovery, readiness and stop checks',
   'FB_A4_Robot_UR.BindSettings/ServiceCycle and FB_D2_MotionDevice.BindSettings: contained instances, settings addresses and service order',
   'ST_StoredPoint and ST_Point: Cartesian fields; no taught-joint fields in stored points',
   'FB_F2_Jog.ServiceCycle: 500 ms HMI heartbeat freshness',
   'FB_D4_Manipulator.SelectTool: physical/TCP acknowledgement distinct from native SetTCP',
   'FB_E4_PickAt.OnExecute: steps 0, 10, 20, 25, 30 and 40',
   'FB_E4_PickPlace.OnExecute: joint approach/retract/transfer, linear target moves, optional middle point',
   'FB_E4_ChangeTool.OnExecute: external permissions/mounting evidence, native TCP confirmation, new-tool lifecycle',
   'FB_1_Cell.CanStart/DriveStart/GetEffectiveSpeedOverride: application cycle ownership, conditional service start, run dispatch, minimum override'
  ],
  'assets':[{'id':f'C2-{int(f.name[10:12]):02}','svg':f.name,'png':f.stem+'.png'} for f in files]
 }
 (OUT/'chapter02-authoring.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf8')

if __name__=='__main__':
 generate([int(x) for x in sys.argv[1:]] or sorted(NAMES))
 gallery()
