"""Apply the reviewed V1 source values to the V2 application (offline only)."""
from pathlib import Path
from xml.dom import minidom as X
import re, uuid, json
ROOT=Path(__file__).resolve().parents[1]; RT=ROOT/'Application Project1/RUNTIME'
LIB=ROOT.parent/'ROBITF_Library/TwinCAT Project1'
SRC=ROOT.parent/'Masterproject2/10_Twincat/ROBITF/ROBITF/RUNTIME/POUs/MAIN.TcPOU'
def txt(n): return ''.join(c.data for c in n.childNodes if c.nodeType in (3,4))
def put(n,s):
    for c in list(n.childNodes):n.removeChild(c)
    n.appendChild(n.ownerDocument.createCDATASection(s.strip()+'\n'))
def decl(n):return n.getElementsByTagName('Declaration')[0]
def body(n):return n.getElementsByTagName('Implementation')[0].getElementsByTagName('ST')[0]
def methods(n):return {m.getAttribute('Name'):m for m in n.getElementsByTagName('Method')}
def save(d,p):p.write_text(d.toxml(),encoding='utf-8')
def method(d,pou,name,declaration,implementation):
    n=d.createElement('Method');n.setAttribute('Name',name);n.setAttribute('Id','{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'robitf/cell/'+name))+'}')
    a=d.createElement('Declaration');n.appendChild(a);put(a,declaration)
    i=d.createElement('Implementation');a=d.createElement('ST');i.appendChild(a);n.appendChild(i);put(a,implementation);pou.appendChild(n);return n
def newpou(name,declaration):
    d=X.parseString(f'<TcPlcObject Version="1.1.0.1" ProductVersion="3.1.4026.24"><POU Name="{name}" Id="{{{uuid.uuid5(uuid.NAMESPACE_URL,name)}}}"><Declaration/><Implementation><ST/></Implementation></POU></TcPlcObject>');p=d.getElementsByTagName('POU')[0];put(decl(p),declaration);return d,p

source=X.parse(str(SRC)); sourcecode='\n'.join(txt(body(m)) for m in source.getElementsByTagName('Method') if m.getAttribute('Name').startswith('Configure_'))
sourcecode=re.sub(r'//[^\n]*','',sourcecode)
assignments=re.findall(r'(?m)^\s*([\w.]+)\s*:=\s*([^;]+);',sourcecode)
values=dict(assignments)
doc=X.parse(str(RT/'POUs/MAIN.TcPOU'));pou=doc.getElementsByTagName('POU')[0]; mm=methods(doc)
settings=X.parse(str(RT/'GVLs/GVL_SETTINGS.TcGVL'));sd=decl(settings);st=txt(sd)
out=[];mapping=[]
def emit(origin,dest,value=None):
    v=values[origin] if value is None else value
    v=v.replace('E_Directions.','COMMON.E_Directions.').replace('E_RefFrame.','COMMON.E_RefFrame.')
    out.append(f'GVL_SETTINGS.{dest} := {v};');mapping.append({'source':origin,'target':dest,'value':v})
devs=['UR_ALPHA','MECA_CHARLIE','AXIS_DELTA','AXIS_FOXTROTT','UR_SIM','MECA_SIM']
for dev in devs:
    out.append('\n// '+dev+' — source values, PLC mm/rad; native conversion remains in the adapter.')
    old='SET_'+dev; new=old
    for key in ['bAutoConfigure','nMaxAutoRecoveryAttempts']:
        if old+'.'+key in values:emit(old+'.'+key,new+'.'+key)
    for key in ['DefaultLinearVelocity','DefaultLinearAcceleration','DefaultJointVelocity','DefaultJointAcceleration']:
        if old+'.'+key in values:emit(old+'.'+key,new+'.MOTION.'+key)
    for key,target in [('NameOfSavedSecurePosition','sSafePoint'),('NameOfHomePosition','sHomePoint')]:
        if old+'.'+key in values:emit(old+'.'+key,new+'.'+target)
    for j in range(1,7):
        for key,target in [('JointMinPosition','stJointMin'),('JointMaxPosition','stJointMax')]:
            k=f'{old}.{key}.joint{j}'
            if k in values:
                dest=f'{new}.MOTION.Limits.{target}.joint{j}'
                if dev.startswith('AXIS_'):dest=f'{new}.MOTION.Limits.'+('fAxisMin' if key=='JointMinPosition' else 'fAxisMax')
                emit(k,dest)
    for axis in ['x','y','z','roll','pitch','yaw']:
        k=f'{old}.InstallationPose.{axis}'
        if k in values:emit(k,f'{new}.InstallationPose.{axis}')
    # Retain legacy settings without a V2 library field as a named application profile.
    prof={'nHMIIndex':'nHmiIndex','LinearStandStillLimit':'fLinearStandStillLimit','AngularStandStillLimit':'fAngularStandStillLimit','SafePositionTolerance':'fSafePositionTolerance','HomingVelocity':'fHomingVelocity','DefaultDeceleration':'fDefaultDeceleration','DefaultJerk':'fDefaultJerk','PositionTolerance':'fPositionTolerance','RequireHomedForPositioning':'bRequireHomedForPositioning'}
    for key,target in prof.items():
        if old+'.'+key in values:emit(old+'.'+key,'CELL_'+dev+'.'+target)
    for j in range(1,7):
        k=f'{old}.ManualSecurePosition.joint{j}'
        if k in values:emit(k,f'CELL_{dev}.stManualSecurePosition.joint{j}')
    if dev.startswith('AXIS_'):
        for key in ['MaxVelocity','MaxAcceleration','MaxDeceleration','MaxJerk']:
            emit(old+'.'+key,new+'.MOTION.Limits.f'+key)
        emit(old+'.LinearStandStillLimit',new+'.COMM.fStopVelocityTolerance')
        if dev=='AXIS_DELTA':emit(old+'.DefaultDeceleration',new+'.COMM.fStopDeceleration')
    if dev.startswith('UR_'):
        emit(dev+'.sRobotIp',new+'.COMM.sRobotIP')
        # UR transport is in m/rad while V2 motion settings are in mm/rad.
        for key,target,factor in [('DefaultLinearVelocity','fMaxLinearVelocity','/1000.0'),('DefaultLinearAcceleration','fMaxLinearAcceleration','/1000.0'),('DefaultJointVelocity','fMaxJointVelocity',''),('DefaultJointAcceleration','fMaxJointAcceleration','')]:
            if old+'.'+key in values:emit(old+'.'+key,new+'.COMM.'+target,values[old+'.'+key]+factor)
        emit(old+'.AngularStandStillLimit',new+'.COMM.fStopVelocityTolerance')
    else:
        if dev.startswith('MECA_'):emit(old+'.AngularStandStillLimit',new+'.COMM.fStopVelocityTolerance')

# Source-specific camera, tool offsets and communication timeouts.
for key,v in assignments:
    if key.startswith('SET_COMM_VERISENS.'):
        emit(key,'SET_CAMERA_VERISENS.COMM.'+key.split('.',1)[1])
    if key.startswith('SET_TOOL_') and ('.TCPOffset.' in key or key.endswith('.bAutoConfigure') or key.endswith('.bGripLevel')):
        dest=key.replace('SET_TOOL_GIMATIC.','SET_GRIPPER.')
        if re.search(r'\b'+dest.split('.')[0]+r'\s*:',st):emit(key,dest)
emit('SET_GRIP_GIMATIC_HW.bGripLevel','SET_GRIPPER.bGripLevel')
emit('SET_GRIP_GIMATIC_HW.nToolOutput','SET_GRIPPER.nOutputPin')
emit('SET_GRIP_SIM_GIMATIC_HW.bGripLevel','SET_TOOL_SIM_GIMATIC.bGripLevel')
emit('SET_GRIP_SIM_GIMATIC_HW.nToolOutput','SET_TOOL_SIM_GIMATIC.nOutputPin')
for axis in ['x','y','z','roll','pitch','yaw']:
    emit('SET_CAM_VERISENS.Pose_OffsetFlangeToCamera.'+axis,'SET_TOOL_CAMERA.TCPOffset.'+axis)
    emit('SET_CAM_VERISENS.Pose_OffsetFlangeToCamera.'+axis,'SET_TOOL_SIM_CAMERA.TCPOffset.'+axis)
emit('SET_CAM_VERISENS.nMaxAutoRecoveryAttempts','SET_CAMERA_VERISENS.nMaxAutoRecoveryAttempts')
emit('UR_ALPHA.UR_COMM.SET_C.tCommandExecutionTimeout','SET_UR_ALPHA.COMM.tCommandExecutionTimeout')

# Bind all concrete source skill settings, including recovery counts.
aliases={'S_A_Pick':'PICK','S_A_Drop':'S_A_Drop'}
for key,v in assignments:
    m=re.fullmatch(r'(S_\w+)\.SET_S\.(bAutoConfigure|nMaxAutoRecoveryAttempts)',key)
    if m:
        name=aliases.get(m[1],m[1]);setting='SET_PICK' if name=='PICK' else 'SET_'+name
        if re.search(r'\b'+setting+r'\s*:',st):emit(key,setting+'.'+m[2])

# Source skill parameters mapped field-for-field to V2; zero velocity selects device defaults.
parammap={'PickPositionName':'sTargetPoint','PlacePositionName':'sTargetPoint','PressPositionName':'sTargetPoint','sNameOfPositionToStart':'sTargetPoint',
 'PickPositionOffset':'stOffset','PlacePositionOffset':'stOffset','PressPositionOffset':'stOffset','PickApproachDirection':'eApproachDirection','PlaceApproachDirection':'eApproachDirection','PressDirection':'eApproachDirection',
 'PickApproachOffset':'fApproachDistance','PlaceApproachOffset':'fApproachDistance','PressApproachOffset':'fApproachDistance','SlowVelocity':'fSlowVelocity','JointVelocity':'fApproachJointVelocity',
 'bPassTroughMiddlePoint':'bUseMiddle','MiddlePointName':'sMiddlePoint','MoveDirectionTRF':'eSearchDirection','MaxDistanceMm':'fSearchDistance','SensorOffsetMm':'fSensorOffset',
 'sSavePositionName':'sSavePointName','fSearchVelocity':'fSlowVelocity','fRetractVelocity':'fRetractVelocity','Scene':'nScene'}
for key,v in assignments:
    m=re.fullmatch(r'(S_\w+)_pp\.(.+)',key)
    if not m:continue
    name,field=m.groups();param='PICK_PARAM' if name=='S_A_Pick' else 'PARAM_'+name
    if not re.search(r'\b'+param+r'\s*:',st):continue
    if name.endswith('_PP'):
        field=field.replace('PlacePositionName','sSecondPoint').replace('PlacePositionOffset','stSecondOffset').replace('PlaceApproachDirection','eSecondApproachDirection').replace('PlaceApproachOffset','fSecondApproachDistance')
    if field.startswith('Search.'):field=field[7:]
    first,*rest=field.split('.')
    target=parammap.get(first,first if first in ['sSecondPoint','stSecondOffset','eSecondApproachDirection','fSecondApproachDistance'] else None)
    if target:
        dest=param+'.'+target+(''.join('.'+s for s in rest))
        if target=='fApproachJointVelocity' and v.strip()=='0.0':continue # V2 resolves 0 through MOTION defaults.
        emit(key,dest)

# Dynamics omitted by V1 skill drafts inherit the source device settings, not migration defaults.
owners={'S_A_':'UR_ALPHA','S_C_':'MECA_CHARLIE','S_SIM_':'UR_SIM','S_MS_':'MECA_SIM'}
for param in re.findall(r'^\s*(\w+) : COMMON.ST_ManipulationParameters',st,re.M):
    if param=='PICK_PARAM':dev='UR_ALPHA'
    else:dev=next((d for pre,d in owners.items() if param.startswith('PARAM_'+pre)),None)
    if not dev:continue
    for field,sourcefield in [('fFastVelocity','DefaultLinearVelocity'),('fAcceleration','DefaultLinearAcceleration'),('fApproachJointVelocity','DefaultJointVelocity'),('fApproachJointAcceleration','DefaultJointAcceleration')]:
        out.append(f'GVL_SETTINGS.{param}.{field} := GVL_SETTINGS.SET_{dev}.MOTION.{sourcefield};')

for skill in ['S_A_PB','S_C_PB','S_SIM_PB']:
    emit(skill+'_pp.PressDirectionFrame',skill+'_Frame')
    emit(skill+'_pp.bButtonPointIsApproach',skill+'_PointIsApproach')
for skill in ['S_A_GoTo','S_C_GoTo']:
    dev='UR_ALPHA' if skill=='S_A_GoTo' else 'MECA_CHARLIE'
    emit(skill+'_pp.PositionName','POINT_'+skill)
    out += [f'GVL_SETTINGS.VELOCITY_{skill} := GVL_SETTINGS.SET_{dev}.MOTION.DefaultJointVelocity;',f'GVL_SETTINGS.ACCEL_{skill} := GVL_SETTINGS.SET_{dev}.MOTION.DefaultJointAcceleration;']

if 'ConfigureSourceSettings' not in mm:
    method(doc,pou,'ConfigureSourceSettings','METHOD PRIVATE ConfigureSourceSettings','\n'.join(out))
else:put(body(mm['ConfigureSourceSettings']),'\n'.join(out))
init=txt(body(mm['InitializeApplication']));put(body(mm['InitializeApplication']),'ConfigureSourceSettings();\n'+init)

# Source profiles replace inert V1 archives and are consumed by the cell profile service.
st=st.replace('ST_V1_MOTION_CONFIG','ST_CellMotionProfile')
for dev in devs:st=st.replace('V1_'+dev,'CELL_'+dev)
for prefix in ['S_A_LM','S_C_CT','S_MS_CT']:
    st=st.replace('V1_'+prefix+'_',prefix+'_')
st='\n'.join(line for line in st.splitlines() if not re.match(r'\s*V1_',line))
put(sd,st);save(settings,RT/'GVLs/GVL_SETTINGS.TcGVL')
for n in doc.getElementsByTagName('ST'):
    s=txt(n)
    for prefix in ['S_A_LM','S_C_CT','S_MS_CT']:s=s.replace('GVL_SETTINGS.V1_'+prefix+'_','GVL_SETTINGS.'+prefix+'_')
    put(n,s)
# V1 GoTo uses a named point's taught joints, never an uninitialized external joint vector.
apply=txt(body(mm['ApplyInputs']))
apply=re.sub(r'S_A_GoTo\.bUseJoints := [^;]+;', 'S_A_GoTo.bUseJoints := FALSE;',apply)
apply+='\nS_A_GoTo.bUseNamedJoints := TRUE;\n'
put(body(mm['ApplyInputs']),apply)
save(doc,RT/'POUs/MAIN.TcPOU')

profile=X.parse(str(RT/'DUTs/ST_V1_MOTION_CONFIG.TcDUT'));p=profile.getElementsByTagName('DUT')[0];p.setAttribute('Name','ST_CellMotionProfile');put(decl(p),txt(decl(p)).replace('ST_V1_MOTION_CONFIG','ST_CellMotionProfile'))
save(profile,RT/'DUTs/ST_CellMotionProfile.TcDUT')
project=(RT/'RUNTIME.plcproj').read_text(encoding='utf-8');project=project.replace('ST_V1_MOTION_CONFIG.TcDUT','ST_CellMotionProfile.TcDUT');(RT/'RUNTIME.plcproj').write_text(project,encoding='utf-8')
(ROOT/'.cell-migration/source-parameter-map.json').write_text(json.dumps(mapping,indent=2),encoding='utf-8')

# Extend the concrete move wrapper with source axis dynamics and taught-joint semantics.
move=X.parse(str(RT/'POUs/FB_CellMoveTo.TcPOU'));mp=move.getElementsByTagName('POU')[0];ms=methods(move)
put(decl(mp),txt(decl(mp)).replace('fVelocity, fAcceleration : LREAL;','fVelocity, fAcceleration, fDeceleration, fJerk : LREAL;\n    bUseNamedJoints : BOOL;'))
s=txt(body(ms['OnAcceptParameters'])).replace('_param.fVelocity := fVelocity; _param.fAcceleration := fAcceleration;','_param.fVelocity := fVelocity; _param.fAcceleration := fAcceleration;\n_param.fDeceleration := fDeceleration; _param.fJerk := fJerk;')
s=s.replace('ELSE OnAcceptParameters := FEEDBACK.LoadSkillPoint(sPoint, stTarget => _param.stTarget) = COMMON.E_Result.SUCCESS; END_IF','''ELSE
    OnAcceptParameters := FEEDBACK.LoadSkillPoint(sPoint, stTarget => _param.stTarget) = COMMON.E_Result.SUCCESS;
    IF OnAcceptParameters AND bUseNamedJoints THEN
        OnAcceptParameters := _param.stTarget.bJointsValid;
        _param.bUseJoints := TRUE;
        _param.stJoints := _param.stTarget.stJoints;
    END_IF
END_IF''')
put(body(ms['OnAcceptParameters']),s);save(move,RT/'POUs/FB_CellMoveTo.TcPOU')

# Application PressButton retains V2 sequencing; only source geometry construction differs.
press=X.parse(str(LIB/'EXECUTION/POUs/Skills/FB_E4_PressButton.TcPOU'));pp=press.getElementsByTagName('POU')[0]
pp.setAttribute('Name','FB_CellPressButton');pp.setAttribute('Id','{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'FB_CellPressButton'))+'}')
syms=set()
for p in (LIB/'COMMON').rglob('*'):
    if p.suffix in ['.TcDUT','.TcPOU','.TcIO','.TcGVL']:syms.add(p.stem)
for n in [decl(pp)]+list(press.getElementsByTagName('ST'))+[decl(m) for m in pp.getElementsByTagName('Method')]:
    s=txt(n).replace('FUNCTION_BLOCK FB_E4_PressButton EXTENDS FB_E3_Skill','FUNCTION_BLOCK FB_CellPressButton EXTENDS EXECUTION.FB_E3_Skill')
    s=re.sub(r'(?<![.\w])('+'|'.join(sorted(syms,key=len,reverse=True))+r')\b',r'COMMON.\1',s)
    put(n,s)
put(decl(pp),txt(decl(pp)).replace('    Param :', '    ePressDirectionFrame : COMMON.E_RefFrame := COMMON.E_RefFrame.TRF;\n    bButtonPointIsApproach : BOOL;\n    Param :'))
pb=methods(press)['BuildTarget'];s=txt(body(pb))
start=s.index('// Approach direction defines');end=s.index('IF NOT ValidPose(approach.pose)',start)
s=s[:start]+'''// The source distinguishes a taught contact point from a taught approach point.
IF bButtonPointIsApproach THEN
    approach := target;
    IF NOT OffsetPressTarget(approach, p.eApproachDirection, p.fApproachDistance, target => target) THEN RETURN; END_IF
ELSE
    IF NOT OffsetPressTarget(target, p.eApproachDirection, -p.fApproachDistance, target => approach) THEN RETURN; END_IF
END_IF
'''+s[end:];put(body(pb),s)
method(press,pp,'OffsetPressTarget','''METHOD PRIVATE OffsetPressTarget : BOOL
VAR_INPUT origin : COMMON.ST_Target; direction : COMMON.E_Directions; distance : LREAL; END_VAR
VAR_OUTPUT target : COMMON.ST_Target; END_VAR''','''IF ePressDirectionFrame = COMMON.E_RefFrame.TRF THEN
    OffsetPressTarget := COMMON.F_OffsetTargetTool(origin, direction, distance, stTarget => target);
ELSIF ePressDirectionFrame = COMMON.E_RefFrame.BRF THEN
    target := origin;
    CASE direction OF
        COMMON.E_Directions.Xplus: target.pose.x := target.pose.x + distance;
        COMMON.E_Directions.Xminus: target.pose.x := target.pose.x - distance;
        COMMON.E_Directions.Yplus: target.pose.y := target.pose.y + distance;
        COMMON.E_Directions.Yminus: target.pose.y := target.pose.y - distance;
        COMMON.E_Directions.Zplus: target.pose.z := target.pose.z + distance;
        COMMON.E_Directions.Zminus: target.pose.z := target.pose.z - distance;
        ELSE RETURN;
    END_CASE
    OffsetPressTarget := TRUE;
END_IF''')
save(press,RT/'POUs/FB_CellPressButton.TcPOU')
print(f'Mapped {len(mapping)} source assignments and source PressButton geometry.')
