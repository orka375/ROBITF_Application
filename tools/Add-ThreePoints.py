"""Create the application-owned V2 native UR demonstration skill."""
from pathlib import Path
from xml.dom import minidom as X
import uuid
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'Application Project1/RUNTIME'
def txt(n):return ''.join(c.data for c in n.childNodes if c.nodeType in (3,4))
def put(n,s):
    for c in list(n.childNodes):n.removeChild(c)
    n.appendChild(n.ownerDocument.createCDATASection(s.strip()+'\n'))
def method(d,p,name,declaration,code):
    m=d.createElement('Method');m.setAttribute('Name',name);m.setAttribute('Id','{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'robitf/3points/'+name))+'}')
    a=d.createElement('Declaration');m.appendChild(a);put(a,declaration)
    i=d.createElement('Implementation');a=d.createElement('ST');i.appendChild(a);m.appendChild(i);put(a,code);p.appendChild(m)
d=X.parseString('<TcPlcObject Version="1.1.0.1" ProductVersion="3.1.4026.24"><POU Name="FB_CellThreePoints" Id="{5934f7ac-a3f3-524d-89e5-f7f78b906d01}"><Declaration/><Implementation><ST/></Implementation></POU></TcPlcObject>');p=d.getElementsByTagName('POU')[0]
put(p.getElementsByTagName('Declaration')[0],'''// Source behavior: run FNA/skill_3p.urp continuously until an explicit stop.
// The V2 executable owns the robot reservation until native stop is verified.
FUNCTION_BLOCK FB_CellThreePoints EXTENDS EXECUTION.FB_E1_Executable
VAR_INPUT
    ROBOT : POINTER TO ADAPTER.FB_A4_Robot_UR;
    bApplicationPermit, bStop : BOOL;
    fGlobalSpeedOverride : LREAL := 100.0;
    sRobotIP : STRING(15);
END_VAR
VAR_OUTPUT
    nProgramState : UINT;
    sDashboardReply : STRING(1023);
END_VAR
VAR
    _robot : POINTER TO ADAPTER.FB_A4_Robot_UR;
    _dashboard : ADAPTER.FB_A0_UR_Dashboard;
    _motion : COMMON.ST_MotionStatus;
    _stop : COMMON.ST_StopStatus;
    _request : COMMON.ST_Request;
    _receipt : COMMON.ST_RequestReceipt;
    _identity : COMMON.ST_ComponentIdentity;
    _loadQueued, _loaded, _playQueued, _playAccepted, _running : BOOL;
    _stopIssued, _stopReply, _cancelled, _pollPending, _idle : BOOL;
    _sampleAfterStop : UDINT;
    _startup : TON;
    _poll : TON;
END_VAR''')
method(d,p,'ServiceNative','METHOD PUBLIC ServiceNative','''// MAIN calls once before Cyclic, even while the component is stopping/failing.
_dashboard(sRobotIP := sRobotIP, bConnect := bApplicationPermit OR ExecutionActive());
_poll(IN := NOT _poll.Q, PT := T#250MS);
IF _dashboard.bResponseValid THEN
    sDashboardReply := _dashboard.sLastResponse;
    IF _dashboard.sLastCommand = 'running' THEN
        _pollPending := FALSE;
        _idle := _dashboard.sLastResponse = 'Program running: false';
        IF _dashboard.sLastResponse = 'Program running: true' THEN _running := TRUE; END_IF
    END_IF
END_IF
IF NOT ExecutionActive() AND _poll.Q AND _dashboard.bConnected AND NOT _dashboard.bBusy THEN
    _pollPending := _dashboard.Running();
END_IF
_startup(IN := ExecutionActive() AND NOT _running AND NOT _cancelled, PT := T#30S);''')
method(d,p,'OnValidateExecution','''METHOD PROTECTED OnValidateExecution : BOOL
VAR_OUTPUT stDiagnostic : COMMON.ST_ExecutionError; END_VAR''','''IF ROBOT = 0 THEN RETURN; END_IF
_motion := ROBOT^.GetMotionStatus();
OnValidateExecution := bApplicationPermit AND NOT bStop AND (fGlobalSpeedOverride = 100.0)
    AND ROBOT^.Operational() AND _motion.bFeedbackValid AND _motion.bMotionStopped
    AND _dashboard.bConnected AND NOT _dashboard.bBusy AND NOT _dashboard.bError AND _idle
    AND ROBOT^.UR_TRANSPORT.stFeedback.stFeedback.bNativeQueueEmpty;
IF NOT OnValidateExecution THEN
    stDiagnostic.eCode := COMMON.E_ExecutionError.NOT_READY;
    stDiagnostic.sMessage := '3Points requires stationary idle UR, native dashboard authority, speed 100% and application permit';
END_IF''')
method(d,p,'OnAcceptParameters','''METHOD PROTECTED OnAcceptParameters : BOOL
VAR_OUTPUT stDiagnostic : COMMON.ST_ExecutionError; END_VAR''','''_robot := ROBOT;
OnAcceptParameters := _robot <> 0;''')
method(d,p,'OnDefineResources','METHOD PROTECTED OnDefineResources','''IF _robot <> 0 THEN RequireResource(_robot^); END_IF''')
method(d,p,'OnStart','''METHOD PROTECTED OnStart : BOOL
VAR_OUTPUT stDiagnostic : COMMON.ST_ExecutionError; END_VAR''','''_loadQueued := FALSE; _loaded := FALSE;
_playQueued := FALSE; _playAccepted := FALSE; _running := FALSE;
_stopIssued := FALSE; _stopReply := FALSE; _cancelled := FALSE;
_pollPending := FALSE; _idle := FALSE;
nProgramState := 10;
OnStart := bApplicationPermit AND NOT bStop;''')
method(d,p,'OnExecute','METHOD PROTECTED OnExecute','''IF _robot = 0 THEN Fail('3Points robot disappeared'); RETURN; END_IF
_motion := _robot^.GetMotionStatus();
IF NOT bApplicationPermit OR NOT _motion.bFeedbackValid OR NOT _robot^.Operational()
    OR (fGlobalSpeedOverride <> 100.0) OR _dashboard.bError THEN
    Fail('3Points permission, feedback or dashboard lost'); RETURN;
END_IF
IF bStop THEN
    _cancelled := TRUE;
    IF StopNative() THEN Complete(); END_IF
    RETURN;
END_IF
IF _startup.Q THEN Fail('3Points startup exceeded source timeout of 30 seconds'); RETURN; END_IF
IF NOT _loaded THEN
    IF NOT _loadQueued THEN
        _loadQueued := _dashboard.LoadProgram('FNA/skill_3p.urp');
    ELSIF _dashboard.bResponseValid AND (_dashboard.sLastCommand = 'load FNA/skill_3p.urp') THEN
        IF _dashboard.LastResponseIncludes('Loading program:') THEN _loaded := TRUE;
        ELSE Fail('3Points native program load rejected'); END_IF
    END_IF
    RETURN;
END_IF
IF NOT _playQueued THEN
    IF NOT _motion.bMotionStopped OR NOT _robot^.UR_TRANSPORT.stFeedback.stFeedback.bNativeQueueEmpty THEN
        Fail('3Points lost stationary idle condition before play'); RETURN;
    END_IF
    _playQueued := _dashboard.Play();
    IF _playQueued THEN nProgramState := 20; END_IF
    RETURN;
END_IF
IF NOT _playAccepted THEN
    IF _dashboard.bResponseValid AND (_dashboard.sLastCommand = 'play') THEN
        IF _dashboard.LastResponseIncludes('Starting program') THEN _playAccepted := TRUE;
        ELSE Fail('3Points native play rejected'); END_IF
    END_IF
    RETURN;
END_IF
IF _dashboard.bResponseValid AND (_dashboard.sLastCommand = 'running') THEN
    _pollPending := FALSE;
    IF _dashboard.sLastResponse = 'Program running: true' THEN
        _running := TRUE; nProgramState := 30;
    ELSIF _running THEN Fail('Continuous 3Points demo ended or paused without a stop request'); RETURN;
    END_IF
END_IF
IF _poll.Q AND NOT _pollPending AND NOT _dashboard.bBusy THEN _pollPending := _dashboard.Running(); END_IF''')
method(d,p,'OnAbortExecution','METHOD PROTECTED OnAbortExecution','''_cancelled := TRUE;
nProgramState := 40;''')
method(d,p,'StopNative','METHOD PRIVATE StopNative : BOOL','''nProgramState := 40;
IF _robot = 0 THEN RETURN; END_IF
// Drain load/play before stopping; an unacknowledged play can already have reached UR.
IF _dashboard.bBusy THEN RETURN; END_IF
IF NOT _stopIssued THEN
    _identity := GetIdentity();
    _request.nRequestId := _request.nRequestId + 1;
    _request.nCallerId := _identity.nComponentId;
    _receipt := _robot^.StopMotion(_request);
    IF _receipt.bAccepted THEN
        _stopIssued := TRUE;
        _sampleAfterStop := _robot^.UR_TRANSPORT.stFeedback.stFeedback.nSequence;
    END_IF
    RETURN;
END_IF
_stop := _robot^.GetStopStatus();
_motion := _robot^.GetMotionStatus();
StopNative := _stop.bFeedbackValid AND _stop.bStandstillVerified
    AND (_stop.eProgress = COMMON.E_Progress.FINALIZED)
    AND _motion.bFeedbackValid AND _motion.bMotionStopped
    AND (_robot^.UR_TRANSPORT.stFeedback.stFeedback.nSequence <> _sampleAfterStop)
    AND _robot^.UR_TRANSPORT.stFeedback.stFeedback.bNativeQueueEmpty;
IF StopNative THEN nProgramState := 0; END_IF''')
method(d,p,'ConfirmExecutionStopped','METHOD PROTECTED ConfirmExecutionStopped : BOOL','ConfirmExecutionStopped := StopNative();')
method(d,p,'ConfirmExecutionCompleted','METHOD PROTECTED ConfirmExecutionCompleted : BOOL','ConfirmExecutionCompleted := StopNative();')
(RT/'POUs/FB_CellThreePoints.TcPOU').write_text(d.toxml(),encoding='utf-8')
main=X.parse(str(RT/'POUs/MAIN.TcPOU'))
for m in main.getElementsByTagName('Method'):
    if m.getAttribute('Name')=='CycleSkills':
        n=m.getElementsByTagName('ST')[0];put(n,txt(n).replace('stCycle.nHostId := 130;','S_A_3Points.ServiceNative();\nstCycle.nHostId := 130;'))
(RT/'POUs/MAIN.TcPOU').write_text(main.toxml(),encoding='utf-8')
print('Created native continuous 3Points executable with robot reservation and confirmed stop.')
