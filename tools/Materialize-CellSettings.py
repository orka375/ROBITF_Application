"""Put effective source values directly in GVL_SETTINGS, avoiding startup overrides."""
from pathlib import Path
from xml.dom import minidom as X
import re
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'Application Project1/RUNTIME'
def txt(n):return ''.join(c.data for c in n.childNodes if c.nodeType in (3,4))
def put(n,s):
    for c in list(n.childNodes):n.removeChild(c)
    n.appendChild(n.ownerDocument.createCDATASection(s.strip()+'\n'))
def split(s):
    parts=[];depth=0;quoted=False;start=0;i=0
    while i<len(s):
        c=s[i]
        if c=="'" and (i==0 or s[i-1]!='$'):quoted=not quoted
        if not quoted:
            if c=='(':depth+=1
            elif c==')':depth-=1
            elif c==',' and depth==0:parts.append(s[start:i].strip());start=i+1
        i+=1
    parts.append(s[start:].strip());return parts
def parse(s):
    s=s.strip()
    if s.startswith('(') and s.endswith(')'):
        return {k.strip():parse(v) for k,v in [p.split(':=',1) for p in split(s[1:-1]) if p]}
    return s
def render(s,depth=1):
    if isinstance(s,str):return s
    return '(\n'+',\n'.join('    '*depth+k+' := '+render(v,depth+1) for k,v in s.items())+'\n'+'    '*(depth-1)+')'
def get(root,path):
    for key in path.split('.'):
        if isinstance(root,dict):root=root[key]
        else:raise ValueError(path)
    return root
def setval(root,path,value):
    keys=path.split('.')
    for key in keys[:-1]:root=root.setdefault(key,{})
    root[keys[-1]]=value
g=X.parse(str(RT/'GVLs/GVL_SETTINGS.TcGVL'));gd=g.getElementsByTagName('Declaration')[0];code=txt(gd)
pattern=re.compile(r'(?m)^    (\w+)\s*:\s*([\w.]+(?:\([^\n]*?\))?)\s*:=\s*([^;]+);')
matches=list(pattern.finditer(code));settings={m[1]:parse(m[3]) for m in matches}
main=X.parse(str(RT/'POUs/MAIN.TcPOU'));p=main.getElementsByTagName('POU')[0]
methods={m.getAttribute('Name'):m for m in p.getElementsByTagName('Method')}
source=txt(methods['ConfigureSourceSettings'].getElementsByTagName('ST')[0])
source=re.sub(r'//[^\n]*','',source)
for target,value in re.findall(r'GVL_SETTINGS\.([\w.]+)\s*:=\s*([^;]+);',source):
    value=re.sub(r'GVL_SETTINGS\.([\w.]+)',lambda m:get(settings,m[1]),value.strip())
    setval(settings,target,value)
# Correct source default search timeouts and source-specific PressButton simulation settings.
for name in ['PARAM_S_C_FZ','PARAM_S_MS_FZ','PARAM_S_C_US','PARAM_S_MS_US']:
    settings[name]['tStepTimeout']='T#60S'
# Remove duplicated motion dynamics from the application-only profile; effective values live in MOTION.
for name,val in settings.items():
    if name.startswith('CELL_'):
        for field in ['fDefaultLinearVelocity','fDefaultLinearAcceleration','fDefaultJointVelocity','fDefaultJointAcceleration']:val.pop(field,None)
parts=[];start=0
for m in matches:
    parts.append(code[start:m.start()]);parts.append(f'    {m[1]} : {m[2]} := {render(settings[m[1]])};');start=m.end()
parts.append(code[start:]);put(gd,''.join(parts));(RT/'GVLs/GVL_SETTINGS.TcGVL').write_text(g.toxml(),encoding='utf-8')
init=methods['InitializeApplication'].getElementsByTagName('ST')[0];put(init,txt(init).replace('ConfigureSourceSettings();\n',''))
p.removeChild(methods['ConfigureSourceSettings']);(RT/'POUs/MAIN.TcPOU').write_text(main.toxml(),encoding='utf-8')
profile=X.parse(str(RT/'DUTs/ST_CellMotionProfile.TcDUT'));n=profile.getElementsByTagName('Declaration')[0];put(n,'\n'.join(line for line in txt(n).splitlines() if 'fDefaultLinearVelocity' not in line));(RT/'DUTs/ST_CellMotionProfile.TcDUT').write_text(profile.toxml(),encoding='utf-8')
print('Materialized source values in readable GVL_SETTINGS initializers.')
