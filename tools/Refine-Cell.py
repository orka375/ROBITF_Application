"""Finalize source defaults, lifecycle correlation and effective cell profiles."""
from pathlib import Path
from xml.dom import minidom as X
import re, uuid
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'Application Project1/RUNTIME'
def txt(n):return ''.join(c.data for c in n.childNodes if c.nodeType in (3,4))
def put(n,s):
    for c in list(n.childNodes):n.removeChild(c)
    n.appendChild(n.ownerDocument.createCDATASection(s.strip()+'\n'))
def decl(n):return n.getElementsByTagName('Declaration')[0]
def body(n):return n.getElementsByTagName('Implementation')[0].getElementsByTagName('ST')[0]
def save(d,p):p.write_text(d.toxml(),encoding='utf-8')
def methods(n):return {m.getAttribute('Name'):m for m in n.getElementsByTagName('Method')}
def method(d,p,name,declaration,code):
    m=d.createElement('Method');m.setAttribute('Name',name);m.setAttribute('Id','{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'cell-refine/'+name))+'}')
    a=d.createElement('Declaration');m.appendChild(a);put(a,declaration);i=d.createElement('Implementation');a=d.createElement('ST');i.appendChild(a);m.appendChild(i);put(a,code);p.appendChild(m);return m

main=X.parse(str(RT/'POUs/MAIN.TcPOU'));p=main.getElementsByTagName('POU')[0];ms=methods(main)
init=txt(body(ms['InitializeApplication']))
# The branch's ConfigConnection and ConfigFeatures also need result correlation.
init=re.sub(r'(receipt := (\w+)\.ConfigConnection\([^\n]+\);\nIF NOT \(receipt.bAccepted\) THEN\n.*?\nEND_IF)',lambda m:m[1]+f"\nTrackLifecycle({m[2]}, receipt.nRequestId, '{m[2]} configuration');",init,flags=re.S)
init=re.sub(r'(IF NOT \((\w+)\.ConfigFeatures\(NewLifecycleRequest\(\), [^\n]+\)\) THEN\n[^\n]+\nEND_IF)',lambda m:m[1]+'\n'+'\n'.join(f"TrackLifecycle({m[2]}.{f}, nLifecycleRequest, '{m[2]}.{f} configuration');" for f in ['MOTION','SAFETY','PM','JOG']),init)
put(body(ms['InitializeApplication']),init)
p.removeChild(ms['RegisterFeatures'])
put(body(p),txt(body(p)).replace('RegisterFeatures();\n',''))
put(decl(p),txt(decl(p)).replace('    aFeatureTracked : ARRAY[1..4] OF BOOL;\n',''))
put(body(ms['UpdateStatus']),txt(body(ms['UpdateStatus'])).replace('bConnectIssued','bConnected_UR_ALPHA'))

# Simulation accelerations are inherited from V1 ST_Settings_Unit, not zero or V2 migration values.
sourceconfig=txt(body(ms['ConfigureSourceSettings']))
defaultcode='''// Inherited source defaults from ST_Settings_Unit (10 mm/s2 and 0.5 rad/s2).
GVL_SETTINGS.SET_UR_SIM.MOTION.DefaultLinearAcceleration := 10.0;
GVL_SETTINGS.SET_UR_SIM.COMM.fMaxLinearAcceleration := 0.01;
GVL_SETTINGS.SET_MECA_SIM.MOTION.DefaultLinearAcceleration := 10.0;
GVL_SETTINGS.SET_MECA_SIM.MOTION.DefaultJointAcceleration := 0.5;
GVL_SETTINGS.CELL_MECA_SIM.fSafePositionTolerance := 0.5;
GVL_SETTINGS.CELL_UR_ALPHA.fHomingVelocity := 10.0;
GVL_SETTINGS.SET_UR_ALPHA.bEnableJog := TRUE;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fLinearStep := 10.0;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fAngularStep := 0.17453292519943295;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fJointStep := 0.17453292519943295;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fLinearVelocity := 25.0;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fAngularVelocity := 0.1;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fJointVelocity := 0.1;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fLinearAcceleration := 100.0;
GVL_SETTINGS.SET_UR_ALPHA.JOG.fAngularAcceleration := 0.2;
GVL_SETTINGS.SET_UR_ALPHA.JOG.eFrame := COMMON.E_RefFrame.BRF;
'''
# Put inherited defaults before derived skill dynamics are assigned.
where=sourceconfig.index('GVL_SETTINGS.PARAM_S_A_Drop.fFastVelocity')
sourceconfig=sourceconfig[:where]+defaultcode+sourceconfig[where:]
sourceconfig+='''
// Native Mecademic velocity envelope must admit the source dynamics.
GVL_SETTINGS.SET_MECA_CHARLIE.COMM.fCartesianLinearLimit := 130.0;
GVL_SETTINGS.SET_MECA_CHARLIE.COMM.fJointVelocityLimitPct := 3.0*57.29577951308232/5.0;
GVL_SETTINGS.SET_MECA_SIM.COMM.fCartesianLinearLimit := 70.0;
GVL_SETTINGS.SET_MECA_SIM.COMM.fJointVelocityLimitPct := 0.523598776*57.29577951308232/5.0;
GVL_SETTINGS.SET_AXIS_FOXTROTT.COMM.nReferenceMode := Jenny_Science_Motion_Control_Library_TwinCAT3.gcJS_MC.jsmcREFERENCE_MODE_DONT_CHANGE;
'''
put(body(ms['ConfigureSourceSettings']),sourceconfig)

# Consume source standstill and safe-position settings without replacing native stop proof.
profiledecl='''FUNCTION_BLOCK FB_CellMotionProfile
VAR_INPUT
    MOTION : COMMON.I_OperationMotion;
    SET : POINTER TO ST_CellMotionProfile;
    bAxis : BOOL;
    sSafePoint : STRING(80);
END_VAR
VAR_OUTPUT
    bStandstill, bAtSafePosition, bPositioningAllowed : BOOL;
    nHmiIndex : UINT;
    fHomingVelocity : LREAL;
END_VAR
VAR
    motion : COMMON.ST_MotionStatus;
    unit : COMMON.ST_UnitStatus;
    safe : COMMON.ST_Target;
    joints : COMMON.ST_Joint6;
    linearSpeed, angularSpeed : LREAL;
END_VAR'''
profilecode='''bStandstill := FALSE; bAtSafePosition := FALSE; bPositioningAllowed := FALSE;
IF (MOTION = 0) OR (SET = 0) THEN RETURN; END_IF
nHmiIndex := SET^.nHmiIndex;
fHomingVelocity := SET^.fHomingVelocity;
motion := MOTION.GetMotionStatus();
unit := MOTION.GetUnitStatus();
bPositioningAllowed := NOT SET^.bRequireHomedForPositioning OR unit.bHomed;
IF NOT motion.bFeedbackValid THEN RETURN; END_IF
linearSpeed := SQRT(motion.stTCPVelocity.x*motion.stTCPVelocity.x + motion.stTCPVelocity.y*motion.stTCPVelocity.y + motion.stTCPVelocity.z*motion.stTCPVelocity.z);
angularSpeed := MAX(ABS(motion.stJointVelocity.joint1), MAX(ABS(motion.stJointVelocity.joint2), MAX(ABS(motion.stJointVelocity.joint3), MAX(ABS(motion.stJointVelocity.joint4), MAX(ABS(motion.stJointVelocity.joint5), ABS(motion.stJointVelocity.joint6))))));
IF bAxis THEN
    linearSpeed := ABS(motion.stJointVelocity.joint1);
    angularSpeed := 0.0;
END_IF
bStandstill := motion.bMotionStopped AND (linearSpeed <= SET^.fLinearStandStillLimit)
    AND (angularSpeed <= SET^.fAngularStandStillLimit);
IF NOT motion.bJointFeedbackValid AND NOT bAxis THEN RETURN; END_IF
joints := SET^.stManualSecurePosition;
IF MOTION.LoadSkillPoint(sSafePoint, stTarget => safe) = COMMON.E_Result.SUCCESS THEN
    IF safe.bJointsValid THEN joints := safe.stJoints; END_IF
END_IF
bAtSafePosition := bStandstill AND (ABS(motion.stJointPosition.joint1-joints.joint1) <= SET^.fSafePositionTolerance);
IF NOT bAxis THEN
    bAtSafePosition := bAtSafePosition
        AND (ABS(motion.stJointPosition.joint2-joints.joint2) <= SET^.fSafePositionTolerance)
        AND (ABS(motion.stJointPosition.joint3-joints.joint3) <= SET^.fSafePositionTolerance)
        AND (ABS(motion.stJointPosition.joint4-joints.joint4) <= SET^.fSafePositionTolerance)
        AND (ABS(motion.stJointPosition.joint5-joints.joint5) <= SET^.fSafePositionTolerance)
        AND (ABS(motion.stJointPosition.joint6-joints.joint6) <= SET^.fSafePositionTolerance);
END_IF'''
d=X.parseString('<TcPlcObject Version="1.1.0.1" ProductVersion="3.1.4026.24"><POU Name="FB_CellMotionProfile" Id="{f5c0834a-d672-5e88-b214-e21fb0f1ae20}"><Declaration/><Implementation><ST/></Implementation></POU></TcPlcObject>');pp=d.getElementsByTagName('POU')[0];put(decl(pp),profiledecl);put(body(pp),profilecode);save(d,RT/'POUs/FB_CellMotionProfile.TcPOU')
devs=['UR_ALPHA','MECA_CHARLIE','AXIS_DELTA','AXIS_FOXTROTT','UR_SIM','MECA_SIM']
put(decl(p),txt(decl(p)).replace('END_VAR','\n'.join("    {attribute 'OPC.UA.DA' := '1'}\n    PROFILE_"+dev+' : FB_CellMotionProfile;' for dev in devs)+'\nEND_VAR'))
method(main,p,'ServiceProfiles','METHOD PRIVATE ServiceProfiles','\n'.join(f"PROFILE_{dev}(MOTION := {dev}, SET := ADR(GVL_SETTINGS.CELL_{dev}), bAxis := {'TRUE' if dev.startswith('AXIS') else 'FALSE'}, sSafePoint := GVL_SETTINGS.SET_{dev}.sSafePoint);" for dev in devs))
put(body(p),txt(body(p)).replace('ApplyInputs();','ServiceProfiles();\nApplyInputs();'))
stop=txt(body(ms['ReadStopEvidence']))
for dev in devs:stop=stop.replace(f'bStopped_{dev} := ',f'bStopped_{dev} := PROFILE_{dev}.bStandstill AND ')
put(body(ms['ReadStopEvidence']),stop)
apply=txt(body(ms['ApplyInputs']))
# Homing remains possible while positioning is inhibited by the source homed requirement.
apply+='''
AXIS_FOXTROTT.bApplicationMotionPermit := bDevicePermit_AXIS_FOXTROTT AND PROFILE_AXIS_FOXTROTT.bPositioningAllowed;
S_F_MT.bApplicationPermit := S_F_MT.bApplicationPermit AND PROFILE_AXIS_FOXTROTT.bPositioningAllowed;
S_D_MT.fDeceleration := GVL_SETTINGS.CELL_AXIS_DELTA.fDefaultDeceleration;
S_D_MT.fJerk := GVL_SETTINGS.CELL_AXIS_DELTA.fDefaultJerk;
S_D_MT.fPositionTolerance := GVL_SETTINGS.CELL_AXIS_DELTA.fPositionTolerance;
S_F_MT.fDeceleration := GVL_SETTINGS.CELL_AXIS_FOXTROTT.fDefaultDeceleration;
S_F_MT.fJerk := GVL_SETTINGS.CELL_AXIS_FOXTROTT.fDefaultJerk;
S_F_MT.fPositionTolerance := GVL_SETTINGS.CELL_AXIS_FOXTROTT.fPositionTolerance;
'''
put(body(ms['ApplyInputs']),apply)
save(main,RT/'POUs/MAIN.TcPOU')

move=X.parse(str(RT/'POUs/FB_CellMoveTo.TcPOU'));mp=move.getElementsByTagName('POU')[0];mm=methods(move)
put(decl(mp),txt(decl(mp)).replace('fVelocity, fAcceleration, fDeceleration, fJerk : LREAL;','fVelocity, fAcceleration, fDeceleration, fJerk, fPositionTolerance : LREAL;').replace('    _id : ULINT;','    _id : ULINT;\n    _motion : COMMON.ST_MotionStatus;'))
s=txt(body(mm['OnExecute'])).replace('IF WaitForExecution(_robot, _id) THEN Complete(); END_IF','''IF WaitForExecution(_robot, _id) THEN
    IF fPositionTolerance > 0.0 THEN
        _motion := FEEDBACK.GetMotionStatus();
        IF NOT _motion.bFeedbackValid OR (ABS(_motion.stJointPosition.joint1-_param.stTarget.pose.x) > fPositionTolerance) THEN
            Fail('Axis completed outside source position tolerance'); RETURN;
        END_IF
    END_IF
    Complete();
END_IF''')
put(body(mm['OnExecute']),s);save(move,RT/'POUs/FB_CellMoveTo.TcPOU')

# Source Charlie manual gripper skill regrips after two seconds; keep the resource throughout.
grip=X.parse(str(RT/'POUs/FB_CellGripRelease.TcPOU'));gp=grip.getElementsByTagName('POU')[0];gm=methods(grip)
put(decl(gp),txt(decl(gp)).replace('bGrip, bApplicationPermit : BOOL;','bGrip, bApplicationPermit, bAutoGripAfterDelay : BOOL;\n    tDelay : TIME := T#2S;').replace('    _id : ULINT;','    _id : ULINT;\n    _autoGrip : BOOL;\n    _delay : TIME;'))
put(body(gm['OnAcceptParameters']),txt(body(gm['OnAcceptParameters'])).replace('OnAcceptParameters := TRUE;','_autoGrip := bAutoGripAfterDelay; _delay := tDelay; OnAcceptParameters := TRUE;'))
put(body(gm['OnExecute']),'''IF NOT bApplicationPermit OR (GetStepTime() >= T#10S) THEN Fail('Grip permission lost or timeout'); RETURN; END_IF
CASE GetStep() OF
0:
    IF IsFirstScan() THEN
        req := NewRequest();
        IF _grip THEN receipt := _gripper.GripCommand(req); ELSE receipt := _gripper.ReleaseCommand(req); END_IF
        _id := receipt.nExecutionId; RegisterExecution(_gripper, receipt); RETURN;
    END_IF
    IF WaitForExecution(_gripper, _id) THEN
        IF _autoGrip THEN SetStep(10, 'Source gripper delay'); ELSE Complete(); END_IF
    END_IF
10:
    IF GetStepTime() >= _delay THEN SetStep(20, 'Automatic regrip'); END_IF
20:
    IF IsFirstScan() THEN
        req := NewRequest(); receipt := _gripper.GripCommand(req);
        _id := receipt.nExecutionId; RegisterExecution(_gripper, receipt); RETURN;
    END_IF
    IF WaitForExecution(_gripper, _id) THEN Complete(); END_IF
END_CASE''')
save(grip,RT/'POUs/FB_CellGripRelease.TcPOU')
main=X.parse(str(RT/'POUs/MAIN.TcPOU'));ms=methods(main)
put(body(ms['ApplyInputs']),txt(body(ms['ApplyInputs']))+'\nS_GRIP_EMAG.bAutoGripAfterDelay := TRUE;\nS_GRIP_EMAG.tDelay := T#2S;')
save(main,RT/'POUs/MAIN.TcPOU')

# Pin the corrected execution library for a reproducible application build.
proj=X.parse(str(RT/'RUNTIME.plcproj'));ns=proj.documentElement.namespaceURI
for n in proj.getElementsByTagName('PlaceholderResolution'):
    if n.getAttribute('Include')=='EXECUTION':
        n.getElementsByTagName('Resolution')[0].firstChild.data='EXECUTION, 0.1.0.11 (Robitf)'
group=proj.getElementsByTagName('ItemGroup')[0];n=proj.createElementNS(ns,'Compile');n.setAttribute('Include','POUs\\FB_CellMotionProfile.TcPOU');group.appendChild(n);s=proj.createElementNS(ns,'SubType');s.appendChild(proj.createTextNode('Code'));n.appendChild(s);save(proj,RT/'RUNTIME.plcproj')

# The application clone also needs the corrected diagnostic string.
press=RT/'POUs/FB_CellPressButton.TcPOU';s=press.read_text(encoding='utf-8');s=re.sub(r"stDiagnostic.sMessage := 'PressButton: violated prerequisite: _runParam.bReturnHome[^\n]+", "stDiagnostic.sMessage := 'PressButton requires an existing named home point when return-home is enabled';",s);press.write_text(s,encoding='utf-8')
three=RT/'POUs/FB_CellThreePoints.TcPOU';s=three.read_text(encoding='utf-8').replace('IF _receipt.bAccepted THEN','IF _receipt.bAccepted OR (_receipt.sReason = \'Stop already pending\') THEN');three.write_text(s,encoding='utf-8')
print('Finalized inherited source defaults, configuration correlation and runtime profiles.')
