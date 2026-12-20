"""Style-A SVG sources for the twenty chapter-2 application/client figures."""
from pathlib import Path
import runpy,sys,json
from html import escape
ROOT=Path(__file__).resolve().parent
base=runpy.run_path(str(ROOT/'generate-chapter02-rest.py'))
D,C,lanes=base['D'],base['C'],base['lanes']

def box(d,x,y,w,h,title,lines=(),fam='base'):
 d.rect(x,y,w,h,fam);d.text(x+22,y+39,title,23,bold=True)
 d.lines(x+22,y+77,lines,19,color='#657185')

def f39():
 d=D(1650,960)
 box(d,35,40,375,210,'GVL_SETTINGS',['SET_UR_ALPHA','SET_GRIPPER','SET_PICK'],'app')
 box(d,650,40,350,180,'MAIN',['Bind · call · observe'],'app')
 box(d,1240,40,375,210,'GVL_RUNTIME',['Grouped device inputs','Runtime status / diagnostics'],'app')
 for x,t,f in [(200,'UR_ALPHA','device'),(675,'GRIPPER','feature'),(1150,'PICK','skill')]:
  d.card(x,445,300,180,t,None,f,icon='grip' if t=='GRIPPER' else None)
  d.path(f'M825 220V350H{x+150}V445','app')
 d.label(825,326,'Cyclic calls',20,'app')
 d.path('M500 550H675',dash=True);d.label(587,526,'TOOL',19)
 d.path('M1150 550H975',dash=True);d.label(1060,526,'Gripper interfaces',17)
 d.path('M1150 485H1075V400H540V485H500',dash=True);d.label(805,390,'Robot command / resource / feedback interfaces',18)
 for x in [350,825,1300]:d.path(f'M{x} 625V735H110V250','app',dash=True)
 d.label(750,773,'Settings inputs → ADR of the matching record',19,'app')
 for x in [350,825,1300]:d.path(f'M{x} 625V830H1630V290H1430V250','comm',dash=True)
 d.label(1050,865,'Returned status',19,'comm')
 for x,f,ss,t in [(40,'app',False,'Cyclic call'),(420,'app',True,'Settings address'),(830,'base',True,'Interface reference'),(1245,'comm',True,'Status')]:
  d.path(f'M{x} 915H{x+60}',f,dash=ss);d.text(x+75,921,t,17,color=C[f][0])
 return d

def f40():
 d=D(1500,1050)
 box(d,440,35,620,115,'Bind + setup',['Settings addresses · interfaces · identity'],'app')
 box(d,440,210,620,120,'Configuration',['Requests + matching completion results'],'base');d.path('M750 150V210')
 box(d,50,400,350,120,'Communication ready',['Connection + current feedback'],'comm');d.path('M590 330V365H225V400')
 box(d,1090,400,350,120,'Gripper ready',['Configured + active service'],'feature');d.path('M910 330V365H1265V400')
 for x,t in [(55,'MOTION'),(420,'PM'),(785,'JOG'),(1150,'SAFETY')]:
  d.rect(x,585,290,75,'feature');d.label(x+145,632,t,23,'feature')
 d.path('M225 520V550M200 550H1295',arrow=False)
 for x in [200,565,930,1295]:d.path(f'M{x} 550V585','feature')
 box(d,480,725,540,120,'SelectTool',['Already confirmed mounting + controller TCP'],'device');d.path('M1265 520H1465V785H1020','feature')
 box(d,55,900,380,115,'Robot Start',['Features + tool prerequisites'],'device')
 for x in [200,565,930,1295]:d.path(f'M{x} 660V700','feature',arrow=False)
 d.path('M200 700H1295','feature',arrow=False);d.path('M200 700V900','feature')
 d.path('M750 845V875H330V900')
 box(d,1050,900,390,115,'PICK service Start',['May accept checked pickup requests'],'skill');d.path('M435 958H1050');d.label(745,940,'Matched robot start result',19)
 return d

def f41():
 d=D(1580,1060)
 rows=[[(1,'Cycle context',['Stop evidence + latch']),(2,'ApplyInputs',['First input mapping']),(3,'CycleDevices',['Alpha + gripper'])],[(6,'ApplyInputs again',['Fresh equipment state']),(5,'Lifecycle tracking',['Monitor + rearm']),(4,'Refresh stop / profiles',['Updated evidence + registration'])],[(7,'Startup',['ServiceLifecycle']),(8,'Permit loss',['Stop / interruption handling']),(9,'Local requests',['Abort / pause / resume / execute'])],[(12,'Next PLC cycle',[]),(11,'Publish status',['Runtime + diagnostics']),(10,'CycleSkills',['PICK.Cyclic'])]]
 for row,items in enumerate(rows):
  y=45+row*215
  for col,(n,t,ss) in enumerate(items):
   x=35+col*520;box(d,x,y,470,145,f'{n:02}  {t}',ss,'device' if n==3 else 'skill' if n==10 else 'app')
  if row%2==0:
   d.path(f'M505 {y+72}H555');d.path(f'M1025 {y+72}H1075')
  else:d.path(f'M1075 {y+72}H1025');d.path(f'M555 {y+72}H505')
  if row<3:
   x=1310 if row%2==0 else 270;d.path(f'M{x} {y+145}V{y+215}')
 d.rect(35,945,1490,75,'device');d.label(780,991,'Command in cycle n → device / controller confirmation on later updates',21,'device')
 return d

def f42():
 d=D(1550,1020)
 groups=[('Machine inputs',['Hardware enable + activation','Valid safety inputs · stop latch clear','Door closed + cell ready'],'app'),('Robot authority',['Remote authority + motion permission','Selected / synchronized TCP','Robot service active'],'device'),('Tool facts',['Physical mounting confirmed','Expected active tool','Gripper service active'],'feature'),('Task + startup',['Skill permit + parameters confirmed','Startup tracking healthy'],'skill')]
 for i,(t,ss,f) in enumerate(groups):
  y=35+i*205;box(d,35,y,620,165,t,ss,f);d.path(f'M655 {y+83}H780V400H865',f)
 d.rect(865,320,260,165,'base');d.label(995,382,'ALL',29);d.label(995,435,'Current facts agree',19)
 box(d,1210,320,305,165,'PICK permit',['bApplicationPermit'],'skill');d.path('M1125 402H1210')
 box(d,865,610,650,140,'Local Execute',['Application permit + PICK component active'],'app');d.path('M1362 485V610','skill')
 d.rect(35,885,1480,85,'warn');d.label(775,938,'Connected + TCP unconfirmed → pickup not permitted',23,'warn')
 return d

def f43():
 d=D(1600,1100);xs=[145,460,780,1100,1435];lanes(d,['Local input','MAIN','PICK','Robot','Gripper'],xs,bottom=850,fams=['app','app','skill','device','feature'])
 events=[(145,460,145,'Execute rising edge','base'),(460,780,220,'New request 42','base'),(780,460,295,'Receipt · execution 7','comm'),(780,1100,410,'Approach / target · child 91','base'),(1100,780,485,'Matching movement result','comm'),(780,1435,560,'Grip · child 92','base'),(1435,780,635,'Grip + object evidence','comm'),(780,1100,710,'Withdraw · child 93','base'),(1100,780,775,'Matching result','comm'),(780,460,845,'Final result · execution 7','comm')]
 for a,b,y,t,f in events:d.path(f'M{a} {y}H{b}',f,dash=f=='comm');d.label((a+b)/2,y-17,t,18,f)
 d.label(780,365,'Resource + start checks',19,'skill')
 for x,t,ss,f in [(30,'Receipt','Request 42 → run 7','app'),(425,'Active execution','Execution 7','skill'),(820,'Sequence step','Current step','skill'),(1215,'Latest result','Execution 7 · outcome','base')]:box(d,x,930,355,120,t,[ss],f)
 d.label(800,1090,'Illustrative IDs',16)
 return d

def f44():
 d=D(1500,920);d.card(40,50,410,150,'Runtime message',['Trace / Info / Warning / Error'],'base');d.card(1000,50,450,150,'EventLogger',['Event publication'],'base');d.path('M450 125H1000');d.label(740,105,'Publish message',19)
 d.card(40,350,410,150,'Diagnostic',['Identified condition'],'warn');d.path('M450 425H700','warn')
 d.rect(700,300,750,470,'warn');d.text(730,345,'Component registry',27,bold=True)
 for i,(k,v) in enumerate([('Identity','Component / occurrence'),('Severity','Info / Warning / Error / Critical'),('Condition','Active or resolved'),('Operator acknowledgement','Acknowledged or unacknowledged')]):
  y=400+i*77;d.text(730,y,k,17,color='#657185');d.text(730,y+31,v,21,bold=True)
 d.path('M1250 300V200','warn');d.label(1345,264,'Publish event',18,'warn')
 d.rect(40,620,550,125,'base');d.label(315,665,'16 retained entries',24);d.label(315,709,'Overflow reported · bounded history',19)
 d.rect(40,800,1410,75,'base');d.label(745,846,'Recurrence → new occurrence identity',23)
 return d

def f45():
 d=D(1550,850)
 entries=[('Adapter / device',['Dynamics rejected','Native command 18'],'comm'),('Robot execution',['Execution 91','Original reason retained'],'device'),('PICK',['Execution 7','Originating cause linked'],'skill'),('Application',['Request 42 → execution 7','Specific reason available'],'app')]
 for i,(t,ss,f) in enumerate(entries):
  x=35+i*385;box(d,x,80,340,180,t,ss,f)
  if i<3:d.path(f'M{x+340} 170H{x+380}',f)
 d.rect(75,390,635,175,'warn');d.label(392,442,'Parent diagnostic',25,'warn');d.label(392,489,'Cause: originating component',21,'warn');d.label(392,531,'+ originating diagnostic instance',21,'warn')
 d.path('M985 260V320H392V390','warn',dash=True);d.path('M75 475H35V260','warn',dash=True)
 d.rect(850,390,650,175,'error');d.label(1175,442,'Additional consequence',25,'error');d.label(1175,489,'Later stop / release also fails',21,'error');d.label(1175,531,'Original dynamics rejection stays visible',20,'error')
 d.path('M985 260V390','error',dash=True)
 d.label(775,740,'Illustrative identities · no diagnostic code assumed',18)
 return d

def f46():
 d=D(1550,1000);box(d,40,35,520,115,'Stop submitted',['Request + new stop transaction'],'base')
 checks=[('Matching request result','New matching stop sequence'),('Valid stop feedback','Standstill verified'),('Stop progress finalized','Stopped motion status'),('Current motion evidence','Feedback validity confirmed')]
 for i,ss in enumerate(checks):
  y=210+i*155;box(d,40,y,610,120,ss[0],[ss[1]],'comm');d.path(f'M650 {y+60}H800V495H920','comm')
 d.path('M300 150V180H665V270H650')
 d.rect(920,420,270,150,'base');d.label(1055,481,'ALL',31);d.label(1055,530,'Requirements met',20)
 box(d,1250,420,260,150,'Confirmed',['Standstill'],'ok');d.path('M1190 495H1250','ok')
 d.rect(40,870,1470,80,'error');d.label(775,919,'Feedback lost / 30 s confirmation timeout → unconfirmed; failure reported',22,'error')
 d.path('M1055 570V870','error');return d

def f47():
 d=D(1500,950)
 box(d,45,50,370,150,'Address cause',['Condition / equipment issue'],'base');box(d,560,50,370,150,'Confirm standstill',['Current equipment evidence'],'device');d.path('M415 125H560')
 box(d,1080,50,370,150,'Acknowledgement',['Occurrence seen'],'feature');d.path('M1265 200V270','feature',dash=True,arrow=False);d.label(1265,302,'Condition state unchanged',19,'feature')
 box(d,350,360,650,150,'Equipment recovery',['Controller / communication / component','Only the actions required by the condition'],'device');d.path('M745 200V360')
 box(d,350,590,650,130,'Application rearm',['Eligibility + startup-tracking checks'],'app');d.path('M675 510V590')
 box(d,65,795,530,120,'Resume',['Retained run + explicit continuation approval'],'skill');box(d,870,795,560,120,'New checked task',['Fresh request + validated parameters'],'skill')
 d.path('M675 720V760H330V795');d.path('M675 760H1150V795')
 return d

def f48():
 d=D(1500,650);xs=[(140,'0 mm'),(480,'40 mm'),(990,'100 mm'),(1330,'140 mm')]
 d.path('M90 360H1410',width=2)
 for x,t in xs:d.path(f'M{x} 340V380',arrow=False);d.dot(x,360,'device' if x<1000 else 'error',7);d.label(x,416,t,26)
 d.path('M140 150H990','device',width=3);d.label(565,126,'Original relative request: +100 mm',25,'device')
 d.path('M140 285H480','warn',width=4);d.label(310,260,'Interrupted',23,'warn')
 d.path('M480 510H1330','error',width=3);d.label(905,552,'New relative +100 mm from 40 mm',25,'error')
 d.label(990,315,'Original endpoint',20,'device');d.label(1315,315,'New endpoint',20,'error');d.label(750,620,'Geometric illustration',18)
 return d

def f49():
 d=D(1500,900);d.rect(35,40,900,800,'app',fill='#FCFAFE');d.text(65,85,'HMI / client',27,bold=True)
 box(d,75,135,550,145,'Status · _S',['Read-only observations'],'device');d.path('M1090 205H625','comm',dash=True);d.label(845,185,'Read status',19,'comm')
 box(d,75,355,550,180,'Parameter draft',['Target: Pick','Approach: editable value'],'app')
 d.rect(710,385,170,90,'skill');d.label(795,440,'Execute',24,'skill')
 box(d,1090,135,365,145,'PLC status',['Current snapshots'],'device')
 box(d,1090,385,365,150,'PLC validation',['Identity · permission','Parameters · resources'],'base');d.path('M880 430H1090');d.label(985,408,'Control · _C',19)
 box(d,1090,680,365,145,'Accepted run',['Saved parameter snapshot'],'skill');d.path('M1272 535V680','skill')
 d.path('M625 490H795V475','app');d.label(710,570,'Draft included in request',19,'app')
 d.label(470,755,'Conceptual parameter editor',20)
 return d

def f50():
 d=D(1500,1120);xs=[270,1180];lanes(d,['Client','PLC'],xs,bottom=1055,fams=['app','base'])
 events=[(1180,270,150,'Read target identity + next-request bounds','comm'),(270,1180,355,'Request 101 · payload + Execute trigger','base'),(1180,270,510,'Matching receipt: request 101 → execution 37','comm'),(270,1180,645,'Read execution 37 progress / result','base'),(1180,270,770,'Final matching result · execution 37','comm')]
 for a,b,y,t,f in events:d.path(f'M{a} {y}H{b}',f,dash=f=='comm');d.label((a+b)/2,y-18,t,21,f)
 box(d,55,210,450,100,'Prepare payload',['Flags clear · preserve ULINT IDs'],'app')
 box(d,955,395,480,90,'Copy payload · clear flags',[],'base')
 box(d,580,875,850,155,'Connection lost after submit',['Outcome unknown → reconnect and read outstanding result','Decide before issuing another request'],'warn');d.path('M1180 815V875','warn',dash=True)
 return d

def f51():
 d=D(1550,1130)
 for y,t in [(95,'Held direction'),(195,'Heartbeat'),(295,'Freshness'),(395,'Jog / stopping')]:d.text(35,y,t,21,bold=True)
 d.rect(300,60,720,65,'feature');d.label(660,102,'+X held',22,'feature');d.rect(1020,60,450,65);d.label(1245,102,'Released',22)
 for x in range(360,1020,95):d.path(f'M{x} 210V175','comm',arrow=False)
 d.path('M300 310H360V265H1020V310H1470','comm',arrow=False,width=2.5)
 d.rect(360,360,660,75,'device');d.label(690,408,'Jog requests',23,'device');d.rect(1020,360,450,75,'warn');d.label(1245,408,'Stop progress + confirmation',21,'warn')
 d.rule(490)
 for y,t in [(555,'Held direction'),(665,'Heartbeat age'),(775,'Freshness'),(885,'Jog / stopping')]:d.text(35,y,t,21,bold=True)
 d.path('M300 580H360V535H1100V580H1310V535H1470','feature',arrow=False,width=2.5)
 for x in [360,450,540,630,1310]:d.path(f'M{x} 680V645','comm',arrow=False)
 d.path('M630 680L940 625','warn',arrow=False);d.path('M940 520V950','error',dash=True,arrow=False);d.label(940,514,'Age reaches 500 ms',19,'error')
 d.path('M360 745H940V790H1310V745H1470','comm',arrow=False,width=2.5)
 for x,w,t,f in [(360,580,'Jog requests','device'),(940,230,'Stop checks','warn'),(1170,140,'Release','base'),(1310,160,'New press','feature')]:d.rect(x,850,w,75,f);d.label(x+w/2,898,t,19,f)
 d.label(1400,980,'Checks + rearm',18,'feature')
 d.rect(300,1035,1170,65,'base');d.label(885,1078,'Parameter / custom-frame / explicit Stop request IDs remain separate',20)
 return d

def f52():
 d=D(1500,1080);xs=[240,1220];lanes(d,['Client','PLC / messenger'],xs,bottom=1000,fams=['app','base'])
 d.path('M1220 150H240','comm',dash=True);d.label(730,130,'Read diagnostic list + select occurrence',21,'comm')
 box(d,440,210,590,215,'Exact occurrence payload',['Component ID · diagnostic instance ID','List revision · session pair','Fresh acknowledgement request ID'],'app')
 d.path('M240 470H1220');d.label(730,450,'Write payload, then trigger acknowledgement',21)
 d.path('M1220 565H240','ok',dash=True);d.label(730,545,'Matching response: accepted',22,'ok')
 box(d,870,655,560,120,'Resolution / recurrence',['List revision or occurrence changed'],'warn')
 d.path('M1220 825H240','error',dash=True);d.label(730,805,'Stale payload: rejected',22,'error')
 box(d,55,895,590,115,'Refresh + reselect',['Do not identify an occurrence by row index'],'app')
 d.path('M240 825V895','app');d.label(1130,1045,'Acknowledgement does not clear the condition',18)
 return d

def f53():
 d=D(1500,1030)
 for x,title,current in [(35,'Current source',True),(785,'Source unavailable',False)]:
  d.rect(x,40,680,920,'app',fill='#FCFAFE');d.text(x+25,88,title,27,bold=True)
  cards=[('Readiness','Ready' if current else 'Unknown'),('Active execution','Idle' if current else 'Unknown'),('Request feedback','Matching receipt available' if current else 'Outstanding result unknown'),('Diagnostics','No active errors · valid' if current else 'Unknown · read failed')]
  for i,(t,value) in enumerate(cards):box(d,x+25,140+i*165,630,125,t,[value],'ok' if current and i==3 else 'device' if current else 'base')
  d.text(x+25,865,'Last update: current' if current else 'Last update: stale / unavailable',20,color='#657185')
  d.rect(x+25,895,630,45,'skill' if current else 'base');d.label(x+340,925,'Execute: permitted' if current else 'Execute denied: status unavailable',20,'skill' if current else 'base')
 d.label(750,1010,'Conceptual overview',18)
 return d

def f54():
 d=D(1550,1070)
 for x,t,f in [(35,'PLC / controller contracts','device'),(580,'Python simulation','comm'),(1135,'RoboDK station','base')]:box(d,x,35,380,120,t,[],f)
 box(d,35,245,380,135,'UR path',['Dashboard / URScript / RTDE'],'comm');box(d,580,245,380,135,'UR endpoint',['Commands + sampled feedback'],'comm');box(d,1135,245,380,135,'Robot model',['Station item / route config'],'device')
 d.path('M415 280H580');d.path('M960 280H1135');d.path('M1135 350H960','comm',dash=True);d.path('M580 350H415','comm',dash=True)
 box(d,35,475,380,135,'Mecademic symbols',['Transport / feedback fields'],'device');box(d,580,475,380,135,'ADS bridge',['Configured symbol routing'],'comm');box(d,1135,475,380,135,'Robot model',['Station item / route config'],'device')
 d.path('M415 510H580');d.path('M960 510H1135');d.path('M1135 580H960','comm',dash=True);d.path('M580 580H415','comm',dash=True)
 box(d,35,790,490,165,'Grouped device inputs',['Simulated grip / release / object state','Mapping adaptation required'],'app');box(d,730,790,700,165,'Optional runtime ADS helper',['Separate from native controller commands','Does not grant movement permission'],'feature');d.path('M730 865H525','warn',dash=True);d.label(625,835,'Adapt mapping',18,'warn')
 return d

def f55():
 d=D(1600,1030)
 top=[('RoboDK edit',['Station target'],'base'),('Preview',['Inspect proposed change'],'app'),('Validated export',['Source-change check + backup'],'comm'),('Saved file',['Separate data store'],'base')]
 for i,(t,ss,f) in enumerate(top):
  x=35+i*395;box(d,x,65,345,150,t,ss,f)
  if i<3:d.path(f'M{x+345} 140H{x+390}')
 box(d,1220,415,345,165,'PointManager load',['Explicit request','Successful validation'],'feature');d.path('M1392 215V415')
 box(d,825,415,345,165,'Live PLC points',['Loaded collection'],'feature');d.path('M1220 497H1170','comm')
 box(d,430,415,345,165,'Later pickup',['New accepted request'],'skill');d.path('M825 497H775')
 box(d,35,415,345,165,'Geometry alignment',['BRF / WRF / CRF','Pose units: mm / rad'],'device')
 box(d,35,740,735,155,'Format compatibility',['Optional joint fields: retain or explicitly reject','Unsupported data must not silently disappear'],'warn')
 box(d,850,740,715,155,'Tool / frame display',['Separate from native controller TCP confirmation'],'feature')
 return d

def f56():
 d=D(1500,1000)
 for x,t,ss,f in [(35,'Adapter',['Controller translation','Native feedback / stop contract'],'comm'),(535,'Feature',['Shared reusable service','Lifecycle + independent status'],'feature'),(1035,'Skill',['Task steps + child operations','Concrete workflow implementation'],'skill')]:box(d,x,40,430,190,t,ss,f)
 box(d,1035,305,430,340,'Task contract',['Parameter validation','Accepted snapshot','Resources','Registered child actions','Interruption policy'],'skill')
 box(d,35,335,430,165,'Alternative I/O gripper',['Same gripper capability interfaces'],'feature');box(d,535,335,430,165,'PickAt',['Existing gripper interfaces'],'skill');d.path('M535 417H465',dash=True)
 for i,(t,f) in enumerate([('Device','device'),('Adapter','comm'),('Transport','comm')]):
  x=35+i*325;d.rect(x,755,285,100,f);d.label(x+142,813,t,24,f)
  if i<2:d.path(f'M{x+285} 805H{x+325}')
 d.label(490,710,'Supported-command checks',22);d.label(1180,935,'Each extension supplies its behavior',19)
 return d

def f57():
 d=D(1550,1070)
 for x,t,ss in [(35,'Source projects',['COMMON + dependencies']),(575,'Ordered build / export',['Compatible types + versions']),(1115,'Installed libraries',['Versioned .library files'])]:box(d,x,50,400,155,t,ss,'base')
 d.path('M435 127H575');d.path('M975 127H1115')
 box(d,575,305,400,115,'PlanOnly',['Inspect plan · no export / install'],'app');d.path('M775 205V305','app',dash=True)
 box(d,1115,555,400,155,'Application references',['Resolve installed versions'],'app');d.path('M1315 205V555')
 box(d,575,555,400,155,'Compatible consumer',['Matching interfaces + DUTs'],'device');d.path('M1115 632H975')
 box(d,35,555,400,155,'Client symbols',['Regenerate matching bindings'],'comm');d.path('M575 632H435')
 box(d,575,870,940,145,'Application activation / download',['Separate later operation'],'base');d.path('M775 710V870',dash=True)
 d.label(270,420,'COMMON changes propagate to dependents',18)
 return d

def f58():
 d=D(1580,850);cols=['Target / tool','Request ID','Resource access','Grip / object','Stop / continue','Final result'];left=340;cw=195
 for i,t in enumerate(cols):d.rect(left+i*cw,70,cw-10,85,'base');d.label(left+i*cw+(cw-10)/2,121,t,19)
 rows=[('Parameters / sequence',['Frame?','Matching IDs?','Owner?','Evidence needed?','Policy?','Outcome?'],'skill'),('Simulation',['Transforms?','Correlation?','Conflict?','Modeled signals?','Fresh feedback?','Matched result?'],'comm'),('Equipment commissioning',['Physical TCP?','Current run?','Released?','Real part sensor?','Stop confirmed?','Task verified?'],'device')]
 for r,(title,questions,f) in enumerate(rows):
  y=225+r*165;d.rect(35,y,275,125,f);d.lines(58,y+47,['Parameters /','sequence'] if r==0 else ['Equipment','commissioning'] if r==2 else [title],23,bold=True)
  for i,q in enumerate(questions):
   x=left+i*cw;d.rect(x,y,cw-10,125,f,fill='white');d.rect(x+76,y+18,24,24,'base',r=2,fill='white');d.label(x+92,y+88,q,17)
 d.label(790,785,'Open checks · include failure and interruption cases',21)
 return d

NAMES={39:'application-connections',40:'application-startup',41:'application-cycle',42:'application-permission',43:'application-pick-trace',44:'diagnostic-paths',45:'diagnostic-cause',46:'stop-confirmation',47:'recovery-decisions',48:'relative-replay',49:'hmi-data',50:'hmi-request',51:'hmi-jog-hold',52:'hmi-acknowledgement',53:'hmi-overview',54:'simulation-paths',55:'simulation-point-exchange',56:'extension-points',57:'library-delivery',58:'capability-checks'}

def generate(numbers):
 for n in numbers:
  d=globals()[f'f{n}']();name=f'chapter02-{n:02}-{NAMES[n]}.svg';d.save(name);print(f'{n} {d.w}x{d.h} {name}')

if __name__=='__main__':generate([int(x) for x in sys.argv[1:]] or sorted(NAMES))
