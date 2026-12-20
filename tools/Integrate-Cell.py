"""One-time, offline integration of the reviewed cell branch and main lifecycle.

Does not check out a branch, deploy code, or write to the Masterproject.
Baseline files are retained under .cell-migration/baseline for review.
"""
from pathlib import Path
from xml.dom import minidom as X
import subprocess, re, shutil, hashlib, json

ROOT = Path(__file__).resolve().parents[1]
RT = ROOT / 'Application Project1/RUNTIME'
LIB = ROOT.parent / 'ROBITF_Library/TwinCAT Project1'
SRC = ROOT.parent / 'Masterproject2/10_Twincat/ROBITF/ROBITF/RUNTIME/POUs/MAIN.TcPOU'
BASE = ROOT / '.cell-migration/baseline'
BRANCH = 'origin/v1-cell-migration'
def gitfile(p):
    return subprocess.check_output(['git','show',f'{BRANCH}:Application Project1/RUNTIME/{p}'],cwd=ROOT).decode('utf-8-sig')
def txt(n):
    return ''.join(c.data for c in n.childNodes if c.nodeType in (c.TEXT_NODE,c.CDATA_SECTION_NODE))
def put(n,s):
    for c in list(n.childNodes): n.removeChild(c)
    n.appendChild(n.ownerDocument.createCDATASection(s.strip()+'\n'))
def decl(n): return n.getElementsByTagName('Declaration')[0]
def body(n): return n.getElementsByTagName('Implementation')[0].getElementsByTagName('ST')[0]
def methods(n): return {m.getAttribute('Name'):m for m in n.getElementsByTagName('Method')}
def write(doc,p):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(doc.toxml(),encoding='utf-8')
def method(doc,pou,name,declaration,implementation):
    import uuid
    node=doc.createElement('Method'); node.setAttribute('Name',name); node.setAttribute('Id','{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'robitf/cell/'+name))+'}')
    d=doc.createElement('Declaration');node.appendChild(d);put(d,declaration)
    i=doc.createElement('Implementation');s=doc.createElement('ST');i.appendChild(s);node.appendChild(i);put(s,implementation)
    pou.appendChild(node);return node
def rename(s):
    for a,b in [('TOOL_GIMATIC','GRIPPER'),('S_A_Pick','PICK'),('SET_TOOL_GIMATIC','SET_GRIPPER'),('SET_S_A_Pick','SET_PICK'),('PARAM_S_A_Pick','PICK_PARAM')]:
        s=re.sub(r'\b'+a+r'\b',b,s)
    return s

BASE.mkdir(parents=True,exist_ok=True)
for p in [RT/'POUs/MAIN.TcPOU',RT/'GVLs/GVL_SETTINGS.TcGVL',RT/'GVLs/GVL_RUNTIME.TcGVL',RT/'RUNTIME.plcproj']:
    target=BASE/p.relative_to(RT)
    if not target.exists():
        target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
local=X.parse(str(BASE/'POUs/MAIN.TcPOU')); lm=methods(local)
doc=X.parseString(rename(gitfile('POUs/MAIN.TcPOU')));pou=doc.getElementsByTagName('POU')[0]; bm=methods(doc)
removed=['S_A_MVLM','S_SIM_LM','P_DEMO']
for name in removed:
    init=txt(body(bm['InitializeApplication']))
    init=re.sub(r'(?ms)^'+name+r'\.SET_E.*?^END_IF\n(?=\w|InitializeApplication)', '',init,count=1)
    # Each removed setup block ends after Config, not after Setup.
    # Use the following component's SET assignment as the unambiguous boundary.
    put(body(bm['InitializeApplication']),init)

# Remove whole initialization blocks by their original boundaries (Setup has nested END_IFs).
init=rename(gitfile('POUs/MAIN.TcPOU'))
init=txt(body(methods(X.parseString(init))['InitializeApplication']))
for name,nxt in [('S_A_MVLM','S_A_PP'),('S_SIM_LM','S_SIM_P'),('P_DEMO','InitializeApplication')]:
    start=init.index(name+'.SET_E')
    end=init.index(nxt+('.SET' if nxt!='InitializeApplication' else ' :='),start)
    init=init[:start]+init[end:]
init=init.replace("S_A_3Points.sMigrationBlocker := 'V1 controller program FNA/skill_3p.urp has no correlated V2 execution';",'S_A_3Points.ROBOT := ADR(UR_ALPHA);')
# Track configuration completion, not just admission, for every configured participant.
init=re.sub(r'(receipt := (\w+)\.Config(?:Tool)?\([^\n]+\);\nIF NOT \(receipt.bAccepted\) THEN\n.*?\nEND_IF)',
            lambda m:m[1]+f'\nTrackLifecycle({m[2]}, receipt.nRequestId, \'{m[2]} configuration\');',init,flags=re.S)
# Integrated robot Initialize() submits request 1 for the device and its features.
for robot in ['UR_ALPHA','UR_SIM']:
    needle=f"    GVL_RUNTIME.sInitializationError := '{robot} Initialize rejected'; RETURN;\nEND_IF"
    tracking='\n'.join(f"TrackLifecycle({c}, 1, '{c} configuration');" for c in [robot,robot+'.UR_COMM',robot+'.MOTION',robot+'.SAFETY',robot+'.PM',robot+'.JOG'])
    init=init.replace(needle,needle+'\n'+tracking)
# Non-integrated devices configure their features from OnConfigured (request 1).
for dev in ['MECA_CHARLIE','AXIS_DELTA','AXIS_FOXTROTT','MECA_SIM']:
    # Register feature tracking when their auto-configuration is actually submitted; see MonitorFeatureConfiguration.
    pass
put(body(bm['InitializeApplication']),init)

# Drop removed instances, HMI attributes and all one-line references.
for node in [decl(pou)]+[body(m) for k,m in bm.items() if k!='InitializeApplication']:
    s=txt(node)
    s=re.sub(r"    \{attribute 'OPC.UA.DA' := '1'\}\n    (?:"+'|'.join(removed)+r') : [^\n]+;\n','',s)
    s='\n'.join(line for line in s.splitlines() if not any(re.search(r'\b'+n+r'\b',line) for n in removed))
    s=s.replace('S_A_3Points : FB_MigrationBlockedSkill','S_A_3Points : FB_CellThreePoints')
    s=s.replace('EXECUTION.FB_E4_PressButton','FB_CellPressButton')
    put(node,s)

# Keep main's public status structure and all of its lifecycle helpers.
statusfields=['bInitialized','bInitializationFailed','sInitializationError','bLifecycleRequestFailed','sLifecycleError','stLifecycleReceipt']
for n in [body(pou)]+[body(m) for m in bm.values()]:
    s=txt(n)
    for field in statusfields:s=s.replace('GVL_RUNTIME.'+field,'GVL_RUNTIME.HMI_RUNTIME_S.'+field)
    put(n,s.replace('RecordReceipt(','RecordLifecycleReceipt('))
pou.removeChild(bm['RecordReceipt'])
for name in ['NewLifecycleRequest','RecordLifecycleReceipt','LifecycleFailure','TrackLifecycle','MonitorLifecycleRequests','StartReadyComponent','CanRearmComponent','IsActivePick','ServicePickRequests','UpdateStatus']:
    if name in bm and name!='RecordReceipt':pou.removeChild(bm[name])
    node=doc.importNode(lm[name],True);pou.appendChild(node)
    for n in node.getElementsByTagName('ST'):
        s=txt(n).replace('1 TO 16','1 TO GVL_SETTINGS.nLifecycleCapacity')
        put(n,s)

extra='''
    aLifecycleComponent : ARRAY[1..GVL_SETTINGS.nLifecycleCapacity] OF COMMON.I_Component;
    aLifecycleId : ARRAY[1..GVL_SETTINGS.nLifecycleCapacity] OF UDINT;
    aLifecycleDescription : ARRAY[1..GVL_SETTINGS.nLifecycleCapacity] OF STRING(255);
    aComponent : ARRAY[1..GVL_SETTINGS.nLifecycleCapacity] OF COMMON.I_Component;
    nComponents : UINT;
    aFeatureTracked : ARRAY[1..4] OF BOOL;
    aPermitStopped : ARRAY[1..40] OF ULINT;
    rtRearm : R_TRIG;
    nPickRequest, nLocalPickId : ULINT;
    rtExecute, rtPause, rtResume, rtAbort, rtApprove : R_TRIG;
    bMachinePermit, bToolPermit, bExecutionPermit : BOOL;
'''
put(decl(pou),txt(decl(pou)).replace('END_VAR',extra+'END_VAR'))
# Register configured components for explicit rearm. Tracking is idempotent.
mm=methods(doc); track=txt(body(mm['TrackLifecycle']))
track=track.replace('FOR i := 1 TO GVL_SETTINGS.nLifecycleCapacity DO', 'RegisterComponent(Component);\nFOR i := 1 TO GVL_SETTINGS.nLifecycleCapacity DO',1)
put(body(mm['TrackLifecycle']),track)
method(doc,pou,'RegisterComponent','''METHOD PRIVATE RegisterComponent
VAR_INPUT Component : COMMON.I_Component; END_VAR
VAR i : UINT; END_VAR''','''IF Component = 0 THEN RETURN; END_IF
FOR i := 1 TO nComponents DO
    IF aComponent[i] = Component THEN RETURN; END_IF
END_FOR
IF nComponents >= GVL_SETTINGS.nLifecycleCapacity THEN LifecycleFailure('Component registry capacity exceeded'); RETURN; END_IF
nComponents := nComponents + 1;
aComponent[nComponents] := Component;''')

# Start each feature individually and correlate every asynchronous request.
life=txt(body(bm['ServiceLifecycle']))
life=re.sub(r'(bConnected_\w+) := TRUE; RecordLifecycleReceipt\(([^;]+)\.Connect\(NewLifecycleRequest\(\)\), \'([^\']+)\'\);',
    lambda m:f"receipt := {m[2]}.Connect(NewLifecycleRequest());\n    RecordLifecycleReceipt(receipt, '{m[3]}');\n    IF receipt.bAccepted THEN TrackLifecycle({m[2]}, receipt.nRequestId, '{m[3]}'); {m[1]} := TRUE; END_IF",life)
life=re.sub(r'(bStarted_\w+) := TRUE; RecordLifecycleReceipt\((\w+(?:\.\w+)?)\.Start\(NewLifecycleRequest\(\)\), \'([^\']+)\'\);',
    lambda m:f"{m[1]} := StartReadyComponent({m[2]}, '{m[3]}');",life)
# Issue flags cannot prevent restarting a recovered READY participant.
life=re.sub(r' AND NOT bStarted_\w+', '',life)
life=re.sub(r'IF ([^\n]+) AND NOT bFeatures_(\w+) AND .*? THEN\n    bFeatures_\2 := TRUE; IF NOT \2.StartFeatures\(NewLifecycleRequest\(\)\) THEN .*? END_IF\nEND_IF',
    lambda m:'IF '+m[1]+' THEN\n'+'\n'.join(f"    StartReadyComponent({m[2]}.{f}, '{m[2]} {f} Start');" for f in ['MOTION','SAFETY','PM','JOG'])+'\nEND_IF',life,flags=re.S)
put(decl(bm['ServiceLifecycle']),'''METHOD PRIVATE ServiceLifecycle
VAR receipt : COMMON.ST_RequestReceipt; END_VAR''')
put(body(bm['ServiceLifecycle']),life)

# Configuration requests for composed devices/features are issued lazily by their own cycle.
featurecode=[]
for idx,dev in enumerate(['MECA_CHARLIE','AXIS_DELTA','AXIS_FOXTROTT','MECA_SIM'],1):
    featurecode.append(f'''IF NOT aFeatureTracked[{idx}] AND ({dev}.MOTION.GetState() <> COMMON.E_ComponentState.UNCONFIGURED) THEN
    aFeatureTracked[{idx}] := TRUE;
'''+ '\n'.join(f"    RegisterComponent({dev}.{f});" for f in ['MOTION','SAFETY','PM','JOG'])+'\nEND_IF')
# Query component configuration state rather than depending on a particular unconfigured enum.
featurecode=[s.replace(f'({d}.MOTION.GetState() <> COMMON.E_ComponentState.UNCONFIGURED)',f'{d}.MOTION.GetStatus().bConfigValid') for s,d in zip(featurecode,['MECA_CHARLIE','AXIS_DELTA','AXIS_FOXTROTT','MECA_SIM'])]
method(doc,pou,'RegisterFeatures','METHOD PRIVATE RegisterFeatures','\n'.join(featurecode))

decltext=txt(decl(pou)); flags=re.findall(r'\b(bConnected_\w+|bStarted_\w+|bFeatures_\w+)\s*:',decltext)
rearm='''rtRearm(CLK := GVL_RUNTIME.bRearmLifecycle);
IF NOT rtRearm.Q THEN RETURN; END_IF
GVL_RUNTIME.HMI_RUNTIME_S.bRearmAccepted := FALSE;
IF NOT bMachinePermit OR (GVL_RUNTIME.HMI_RUNTIME_S.nLifecyclePending <> 0)
    OR NOT bStopped_UR_ALPHA OR NOT bStopped_MECA_CHARLIE OR NOT bStopped_AXIS_DELTA OR NOT bStopped_AXIS_FOXTROTT
    OR (GVL_RUNTIME.bEnableSimulation AND (NOT bStopped_UR_SIM OR NOT bStopped_MECA_SIM)) THEN RETURN; END_IF
FOR i := 1 TO nComponents DO
    IF NOT CanRearmComponent(aComponent[i]) THEN RETURN; END_IF
END_FOR
'''+ '\n'.join(f'{f} := FALSE;' for f in flags)+'''
GVL_RUNTIME.HMI_RUNTIME_S.bLifecycleRequestFailed := FALSE;
GVL_RUNTIME.HMI_RUNTIME_S.sLifecycleError := '';
GVL_RUNTIME.HMI_RUNTIME_S.bRearmAccepted := TRUE;
MESSENGER.Resolve(GVL_SETTINGS.nApplicationId, 9102);'''
method(doc,pou,'ServiceLifecycleRearm','METHOD PRIVATE ServiceLifecycleRearm\nVAR i : UINT; END_VAR',rearm)

# Every execution gets the main permit-loss stop policy, including paused HMI-owned runs.
permits=re.findall(r'(?m)^(\w+)\.bApplicationPermit :=',txt(body(bm['ApplyInputs'])))
permits=list(dict.fromkeys(permits))+['S_A_3Points']
permitcode=[]
for idx,skill in enumerate(permits,1):
    permitcode.append(f'''active := {skill}.HMI_EXECUTABLE_V2_S.stExecution;
IF NOT {skill}.bApplicationPermit AND IsActivePick(active) AND (active.nExecutionId <> aPermitStopped[{idx}])
    AND ({skill}.GetState() = COMMON.E_ComponentState.EXECUTING) THEN
    aPermitStopped[{idx}] := active.nExecutionId;
    receipt := {skill}.Stop(NewLifecycleRequest());
    RecordLifecycleReceipt(receipt, '{skill} permit-loss Stop');
    IF receipt.bAccepted THEN TrackLifecycle({skill}, receipt.nRequestId, '{skill} permit-loss Stop'); END_IF
END_IF''')
method(doc,pou,'ServicePermitLoss','METHOD PRIVATE ServicePermitLoss\nVAR active : COMMON.ST_ExecutionControlStatus; receipt : COMMON.ST_RequestReceipt; END_VAR','\n'.join(permitcode))

# Preserve main local PICK controls and status while extending the cell's status.
apply=txt(body(bm['ApplyInputs']))+'''
bMachinePermit := GVL_RUNTIME.bHardwareEnabled AND GVL_RUNTIME.bActivate AND GVL_RUNTIME.bSafetyInputsValid
    AND NOT GVL_RUNTIME.bEStopActive AND NOT bStopLatched;
bToolPermit := GVL_RUNTIME.IN_UR_ALPHA.bPhysicalToolConfirmed AND GVL_RUNTIME.IN_UR_ALPHA.bTCPConfirmed
    AND GVL_RUNTIME.IN_UR_ALPHA.bGripperIOCommissioned AND GVL_RUNTIME.IN_UR_ALPHA.bToolFeedbackValid;
bExecutionPermit := PICK.bApplicationPermit;
S_A_3Points.bApplicationPermit := bPermit_UR_ALPHA AND UR_ALPHA.Operational()
    AND GVL_RUNTIME.IN_UR_ALPHA.bSkillPermit AND GVL_RUNTIME.IN_UR_ALPHA.bParametersConfirmed
    AND NOT GVL_RUNTIME.HMI_RUNTIME_S.bLifecycleRequestFailed;
S_A_3Points.bStop := GVL_RUNTIME.bStopThreePoints;
S_A_3Points.fGlobalSpeedOverride := GVL_SETTINGS.GlobalSpeedOverride;
S_A_3Points.sRobotIP := GVL_SETTINGS.SET_UR_ALPHA.COMM.sRobotIP;
GVL_SETTINGS.SET_S_A_3Points.bHmiControlEnabled := GVL_RUNTIME.bHmiControlPermitted AND S_A_3Points.bApplicationPermit;
'''
for robot in ['UR_ALPHA','UR_SIM']:
    init=txt(body(bm['InitializeApplication']))
    init=f'{robot}.UR_COMM.pGlobalSpeedOverride := ADR(GVL_SETTINGS.GlobalSpeedOverride);\n'+init
    put(body(bm['InitializeApplication']),init)
for skill in ['S_A_PB','S_C_PB','S_SIM_PB','S_MS_PB']:
    apply+=f'{skill}.ePressDirectionFrame := GVL_SETTINGS.{skill}_Frame;\n{skill}.bButtonPointIsApproach := GVL_SETTINGS.{skill}_PointIsApproach;\n'
put(body(bm['ApplyInputs']),apply)
status=txt(body(mm['UpdateStatus']))+'\n'+txt(body(bm['UpdateStatus']))+'''
GVL_RUNTIME.HMI_RUNTIME_S.bPickPermitted := bExecutionPermit AND (PICK.GetState() = COMMON.E_ComponentState.EXECUTING);
'''
put(body(mm['UpdateStatus']),status)
cycle='''IF NOT bInitAttempted THEN
    bInitAttempted := TRUE;
    MESSENGER.sDefaultSource := 'APPLICATION.RUNTIME';
    MESSENGER.sDefaultGroup := 'RUNTIME';
    GVL_RUNTIME.HMI_RUNTIME_S.bInitialized := InitializeApplication();
    GVL_RUNTIME.HMI_RUNTIME_S.bInitializationFailed := NOT GVL_RUNTIME.HMI_RUNTIME_S.bInitialized;
    IF GVL_RUNTIME.HMI_RUNTIME_S.bInitializationFailed THEN
        MESSENGER.SetFault(GVL_SETTINGS.nApplicationId, 9101, GVL_RUNTIME.HMI_RUNTIME_S.sInitializationError);
    END_IF
END_IF
IF NOT GVL_RUNTIME.HMI_RUNTIME_S.bInitialized THEN ServiceDiagnostics(); RETURN; END_IF
stCycle.nCycleId := stCycle.nCycleId + 1;
IF stCycle.nCycleId = 0 THEN stCycle.nCycleId := 1; END_IF
stCycle.tCycleTime := GVL_SETTINGS.tCycleTime;
ReadStopEvidence();
rtStopReset(CLK := GVL_RUNTIME.bSoftwareStopResetRequest);
IF GVL_RUNTIME.bSoftwareStopActive THEN bStopLatched := TRUE;
ELSIF rtStopReset.Q AND GVL_RUNTIME.bSafetyInputsValid AND NOT GVL_RUNTIME.bEStopActive
    AND bStopped_UR_ALPHA AND bStopped_MECA_CHARLIE AND bStopped_AXIS_DELTA AND bStopped_AXIS_FOXTROTT
    AND (NOT GVL_RUNTIME.bEnableSimulation OR (bStopped_UR_SIM AND bStopped_MECA_SIM)) THEN
    bStopLatched := FALSE;
END_IF
GVL_RUNTIME.bSoftwareStopLatched := bStopLatched;
ApplyInputs();
CycleDevices();
ReadStopEvidence();
RegisterFeatures();
MonitorLifecycleRequests();
ServiceLifecycleRearm();
ApplyInputs();
ServiceLifecycle();
ServicePermitLoss();
ServicePickRequests();
CycleSkills();
UpdateStatus();
ServiceDiagnostics();'''
put(body(pou),cycle)
# ThreePoints participates in the normal lifecycle and is cycled even while stopping.
life=txt(body(bm['ServiceLifecycle']))+'''
IF S_A_3Points.bApplicationPermit THEN StartReadyComponent(S_A_3Points, '3Points Start'); END_IF
'''
put(body(bm['ServiceLifecycle']),life)
write(doc,RT/'POUs/MAIN.TcPOU')

# Copy supporting native types and concrete wrappers, never the migration blockers.
for p in ['DUTs/ST_CELL_DEVICE_INPUT.TcDUT','DUTs/ST_MECA_NATIVE_IN.TcDUT','DUTs/ST_MECA_NATIVE_OUT.TcDUT','DUTs/ST_V1_MOTION_CONFIG.TcDUT','POUs/FB_CellMoveTo.TcPOU','POUs/FB_CellGripRelease.TcPOU']:
    target=RT/p;target.parent.mkdir(exist_ok=True,parents=True);target.write_text(gitfile(p),encoding='utf-8')

runtime=X.parseString(rename(gitfile('GVLs/GVL_RUNTIME.TcGVL')));rd=decl(runtime);s=txt(rd)
for field in statusfields:
    s=re.sub(r"    \{attribute 'OPC.UA.DA' := '1'\}\n    \{attribute 'OPC.UA.DA.Access' := '1'\}\n    "+field+r' : [^\n]+;\n','',s)
for name in removed:
    s=re.sub(r"    \{attribute 'OPC.UA.DA' := '1'\}\n    \{attribute 'OPC.UA.DA.Access' := '1'\}\n    STATUS_"+name+r' : [^\n]+;\n','',s)
oldr=X.parse(str(BASE/'GVLs/GVL_RUNTIME.TcGVL'));old=txt(decl(oldr));control=old[old.index('    // Local PLC command edges.'):old.index("    {attribute 'OPC.UA.DA' := '1'}")]
s=s.replace('END_VAR',control+'''    {attribute 'OPC.UA.DA' := '1'}
    {attribute 'OPC.UA.DA.Access' := '1'}
    HMI_RUNTIME_S : ST_RUNTIME_STATUS;
    bStopThreePoints : BOOL;
END_VAR''')
put(rd,s);write(runtime,RT/'GVLs/GVL_RUNTIME.TcGVL')

# Settings are expanded to readable field assignments. Source mappings follow separately.
settings=X.parseString(rename(gitfile('GVLs/GVL_SETTINGS.TcGVL')));sd=decl(settings);s=txt(sd)
s='\n'.join(line for line in s.splitlines() if not any(n in line for n in removed))
s=s.replace('    tCycleTime : TIME', '''    nRobotId : UDINT := 100;
    nGripperId : UDINT := 110;
    nPickId : UDINT := 124;
    nLifecycleCapacity : UINT := 128;
    tCycleTime : TIME''')
s=s.replace('VAR_GLOBAL\n','VAR_GLOBAL\n    GlobalSpeedOverride : LREAL := 100.0;\n',1)
s=s.replace('V1_S_A_PB_','S_A_PB_').replace('V1_S_C_PB_','S_C_PB_').replace('V1_S_SIM_PB_','S_SIM_PB_').replace('V1_S_MS_PB_','S_MS_PB_')
put(sd,s);write(settings,RT/'GVLs/GVL_SETTINGS.TcGVL')

# Add PLC compile items and native dependencies without replacing local project settings.
project=X.parse(str(RT/'RUNTIME.plcproj'));ns=project.documentElement.namespaceURI
groups=project.getElementsByTagName('ItemGroup');group=groups[0]
existing={n.getAttribute('Include') for n in project.getElementsByTagName('Compile')}
for p in ['DUTs/ST_CELL_DEVICE_INPUT.TcDUT','DUTs/ST_MECA_NATIVE_IN.TcDUT','DUTs/ST_MECA_NATIVE_OUT.TcDUT','DUTs/ST_V1_MOTION_CONFIG.TcDUT','POUs/FB_CellMoveTo.TcPOU','POUs/FB_CellGripRelease.TcPOU','POUs/FB_CellThreePoints.TcPOU','POUs/FB_CellPressButton.TcPOU']:
    inc=p.replace('/','\\')
    if inc not in existing:
        n=project.createElementNS(ns,'Compile');n.setAttribute('Include',inc);group.appendChild(n)
        sub=project.createElementNS(ns,'SubType');sub.appendChild(project.createTextNode('Code'));n.appendChild(sub)
refs={n.getAttribute('Include') for n in project.getElementsByTagName('PlaceholderReference')}
bproj=X.parseString(gitfile('RUNTIME.plcproj'))
for node in bproj.getElementsByTagName('PlaceholderReference'):
    if node.getAttribute('Include') not in refs:group.appendChild(project.importNode(node,True))
(RT/'RUNTIME.plcproj').write_text(project.toxml(),encoding='utf-8')
(ROOT/'.cell-migration/source.json').write_text(json.dumps({'source':str(SRC),'sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'branch':BRANCH},indent=2),encoding='utf-8')
print('Integrated cell structure and main lifecycle; baseline preserved.')
