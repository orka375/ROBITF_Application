"""Faithful redraws of the five existing chapter 3–5 figures."""
from pathlib import Path
import runpy,sys
P=Path(__file__).resolve().parent
b=runpy.run_path(str(P/'generate-chapter02-rest.py'));D,C=b['D'],b['C']

def actor(d,x,y,label,fam):
 col,pale=C[fam];d.add(f'<circle cx="{x}" cy="{y}" r="38" fill="{pale}" stroke="{col}" stroke-width="1.5"/><g transform="translate({x} {y})" fill="none" stroke="{col}" stroke-width="2.2" stroke-linecap="round"><circle cy="-12" r="8"/><path d="M-16 22V15C-16 0 16 0 16 15V22"/></g>');d.label(x,y+69,label,22,fam)

def atlas(d,x,y,label,sub,fam,icon=None,r=55):
 col,pale=C[fam];d.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{pale}" stroke="{col}" stroke-width="1.5"/>');d.icon(x-18,y-18,icon or (fam if fam in b['I'] else 'base'),fam);d.text(x,y+r+37,label,23,bold=True,anchor='middle')
 for i,t in enumerate(sub):d.text(x,y+r+69+i*26,t,18,color='#657185',anchor='middle')

def workflow():
 d=D(1800,1220)
 # Original actors and artifacts, with original relationships retained.
 for path in ['M555 315H410','M595 277V125H785','M1145 277V125H915','M1185 315H1360','M785 125H690V480H585V505','M915 125H1050V480H1175V505','M850 190V202H1010V720H850V745','M350 375V460H280V505','M390 365L545 515','M530 560H335','M280 615V830','M585 615V810H795','M340 890H690V810H795','M925 810H1030V560H1120','M1230 560H1355','M1300 560V680H1355','M1470 560H1585V315H1475','M1470 680H1585V560','M915 810H1190','M1070 810V1000H1190','M1300 810H1470','M1300 1000H1470','M1680 905H1615V810H1580','M1615 905V1000H1580','M118 890H220']:
  d.path(path)
 d.path('M280 830V615',both=True);d.label(380,740,'Read / write',17)
 d.label(480,478,'Create',17);d.label(245,459,'Create',17);d.label(432,540,'Use',17);d.label(677,782,'Use',17);d.label(925,703,'Instance',17);d.label(1050,680,'Use',17);d.label(1650,774,'Setup',17)
 atlas(d,850,125,'PLC Robot Library',['Maintain code · skills · robots','Maintain sim.py'],'base',r=65)
 atlas(d,350,315,'PLC',['Skills · process · recipe'],'app')
 atlas(d,1420,315,'Simulator / RoboDK',['Cycle · points / frames','Skills · mechanical setup'],'comm',icon='screen')
 actor(d,595,315,'SOD','app');actor(d,1145,315,'VNR','comm')
 atlas(d,280,560,'Recipe parameters',[],'app',icon='file');atlas(d,585,560,'PLC code',[],'app',icon='file');atlas(d,1175,560,'sim.py',[],'comm',icon='file')
 for y,lab in [(560,'Sim controller B'),(680,'Sim controller A')]:
  d.rect(1355,y-30,120,60,'comm');d.label(1415,y+6,lab,13,'comm')
 atlas(d,280,890,'HMI / web',['Teaching · jog','State control · recipe'],'feature',icon='screen')
 atlas(d,850,810,'RobotInterface',[],'base',r=65)
 for y,letter in [(810,'B'),(1000,'A')]:
  atlas(d,1245,y,'Controller '+letter,[],'base',icon='screen',r=48)
  atlas(d,1525,y,'Robot '+letter,[],'device',r=48)
 actor(d,80,890,'Operator','warn');actor(d,1715,905,'VNR','comm')
 return d

def simulation():
 d=D(1700,1320)
 d.card(655,35,390,115,'MAIN',None,'app')
 for x,t,ss in [(40,'UR_ALPHA',['UR robot','192.168.250.40']),(455,'UR_SIM',['UR robot','127.0.0.1']),(870,'MECA_SIM',['Mecademic robot','Transport symbols']),(1285,'MECA_CHARLIE',['Mecademic robot','I/O / fieldbus'])]:
  d.card(x,215,375,155,t,ss,'device');d.path(f'M850 150V185H{x+187}V215','app')
 d.rect(440,535,805,410,'comm',fill='#F7FCFA');d.text(835,922,'sim.py · external PC',24,bold=True,anchor='middle')
 # Three UR channels on each physical/simulation path.
 for x in [40,455]:
  for offset,t,port in [(55,'Dashboard','29999'),(185,'URScript','30002'),(315,'RTDE','30004')]:
   xx=x+offset;d.path(f'M{xx} 370V650',both=True);d.rect(xx-61,414,122,66,'base',r=0,fill='white',stroke='white');d.label(xx,438,t,17);d.label(xx,467,port,17)
 d.card(40,650,375,135,'Robot controller',None,'base',icon='screen')
 d.card(455,650,345,135,'Simulated UR',['Controller endpoint'],'comm',icon='screen')
 d.card(870,650,345,135,'Simulated Meca',['Controller bridge'],'comm',icon='screen')
 d.rect(890,540,305,65,'comm');d.label(1042,581,'Library: pyads',23,'comm');d.path('M1057 370V540',both=True);d.label(1142,470,'ADS access',19);d.path('M1042 605V650','comm')
 d.card(1285,650,375,135,'Robot controller',None,'base',icon='screen');d.path('M1472 370V650',both=True);d.label(1535,478,'EtherCAT',20);d.label(1527,509,'I/O',18)
 for x,lab in [(150,'Robot ALPHA'),(1405,'Robot CHARLIE')]:
  d.robot(x,930,.65);d.label(x+35,1062,lab,22,'device')
 d.path('M227 785V830H185V850','device');d.path('M1472 785V830H1440V850','device')
 d.card(40,1110,340,130,'config.yaml',None,'app',icon='file');d.path('M380 1175H410V875H455','app',dash=True);d.path('M410 875H1042V785','app',dash=True)
 d.rect(455,1080,760,175,'base');d.icon(490,1120,'screen','base',1.7);d.text(590,1135,'RoboDK · external PC',28,bold=True);d.text(590,1180,'UR and Mecademic robot models',22,color='#657185')
 d.path('M627 785V990H835V1080','comm');d.path('M1042 785V990H835','comm',arrow=False);d.label(930,1034,'RoboDK API',21,'comm')
 return d

def staubli():
 d=D(1500,440)
 for x,title,sub,f in [(35,'Stäubli adapter',['FB_2_COMM_STAUBLI'],'comm'),(575,'TwinCAT',['TF5130 library'],'base'),(1115,'Stäubli CS9',['uniVAL PLC server'],'base')]:d.card(x,105,350,210,title,sub,f,icon='comm' if f=='comm' else 'screen')
 for a,z in [(385,575),(925,1115)]:
  d.path(f'M{a} 170H{z}');d.path(f'M{z} 250H{a}','comm',dash=True)
 d.label(480,150,'Commands',20);d.label(480,284,'Feedback',20,'comm');d.label(1020,75,'EtherCAT',23);d.label(1020,150,'Commands',20);d.label(1020,284,'Feedback',20,'comm')
 return d

def slowpull():
 d=D(1550,550)
 for x,title,sub,f in [(30,'Pick up',['PickAt'],'skill'),(420,'Move to',['Pull start'],'device'),(810,'Pull linearly',['Straight-line movement'],'device'),(1200,'Return home',['Home position'],'device')]:
  d.card(x,50,320,410,title,sub,f)
  if x<1200:d.path(f'M{x+320} 245H{x+385}')
 d.grip(190,285,True,True,1.1)
 d.dot(485,350,'device',7);d.dot(675,280,'skill',7);d.path('M485 350Q550 225 675 280','device',width=2.5);d.label(585,403,'PULL_START',20)
 d.dot(865,325,'device',7);d.path('M865 325H1080','device',width=3);d.label(970,292,'40 mm',24,'device');d.label(970,403,'+X · BRF',20)
 d.path('M1255 350Q1320 225 1450 290','device',width=2.5);d.add('<path d="M1410 295L1445 265L1480 295M1420 288V330H1470V288M1438 330V306H1453V330" fill="none" stroke="#2463AA" stroke-width="2.3" stroke-linejoin="round"/>');d.label(1360,403,'HOME',20)
 return d

def slowpull_ui():
 d=D(1500,820);d.rect(35,35,1430,750,'app',fill='#FCFAFE')
 d.rect(35,35,1430,95,'base',r=12);d.icon(65,66,'skill','skill',1.1);d.text(125,95,'Stäubli / Skills / SlowPull',28,bold=True);d.text(1425,95,'Status: Inactive',23,anchor='end')
 fields=[('Pull start','PULL_START'),('Home','HOME'),('Frame','BRF'),('Direction','+X'),('Pull distance (mm)','40'),('Pull speed (mm/s)','10'),('Approach speed (mm/s)','20'),('Return speed (mm/s)','20'),('Phase timeout (s)','60')]
 for i,(label,value) in enumerate(fields):
  col=i%3;row=i//3;x=75+col*465;y=205+row*160
  d.text(x,y-20,label,21,color='#657185');d.rect(x,y,420,75,'app',r=7,fill='white');d.text(x+20,y+48,value,26,bold=True)
 d.path('M75 680H1420',arrow=False,width=.7)
 d.rect(75,712,205,55,'skill',r=8);d.label(177,748,'Execute',23,'skill');d.rect(310,712,205,55,'base',r=8);d.label(412,748,'Stop',23);d.text(1420,748,'Execution result: ---',22,anchor='end')
 return d

FILES={'workflow':('chapter03-01-engineering-workflow',workflow),'simulation':('chapter04-01-simulation-architecture',simulation),'staubli':('chapter05-01-staubli-communication',staubli),'slowpull':('chapter05-02-slowpull-sequence',slowpull),'ui':('chapter05-03-slowpull-operator-view',slowpull_ui)}
if __name__=='__main__':
 for key in (sys.argv[1:] or FILES):
  name,fn=FILES[key];d=fn();d.save(name+'.svg');print(name)
