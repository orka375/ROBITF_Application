# Joint points, teaching and MoveJ

## Point and command data

`ST_StoredPoint` and `ST_Target` contain `stJoints : ST_Joint6`, `bJointsValid` and `eJointMode : E_JointTargetMode`. `ST_CommandParam.stTarget` and `ST_Command_Settings.Target` carry the full target. Six zero angles are valid. Angles use radians and retain multiple turns. Availability is explicit; it is never inferred from angle values.

| Mode | Endpoint and command |
| --- | --- |
| `Automatic = 0` | Cartesian MoveJ with the controller's normal configuration choice |
| `PreferStored = 1` | Cartesian MoveJ to the resolved pose; six stored angles are an IK seed |
| `ExplicitJoints = 2` | The six selected angles become an absolute `MoveJJoints` endpoint |

`bJointsValid` means an available joint seed or endpoint. It does not certify that manually edited Cartesian coordinates and joints are a measured pair. A user may explicitly validate a manual seed after editing. The flag also does not prove reachability or collision clearance.

`ST_CommandParam.bUseJoints = TRUE` is rejected with its existing diagnostic. Use the typed mode in `stTarget`; there is no implicit BOOL migration. Default mode is automatic. A MoveL request with a joint mode is rejected rather than changed to a joint command. Standard skill linear legs explicitly use automatic Cartesian semantics.

## Teaching and editing

`ST_MotionStatus.bJointFeedbackValid` is independent of general feedback availability. UR sets it from a fresh RTDE sample containing six finite joint positions. The Mecademic transport requires the host's `bJointFeedbackValid` input to confirm fresh joint PDO data; its default is false. Communication freshness also gates published joint availability.

The motion device supplies its PointManager with a single pose/joint observation, device capability, joint limits and confirmed stationary state. The live pose is converted into the edited point's frame before capture. `CaptureCurrentJoints` captures both pose and joints from that observation, keeps automatic mode and changes only the active edit. It requires fresh six-axis feedback, confirmed stop, an active edit, idle file service and configured joint limits. Failure gives a concrete diagnostic. An unsuccessful joint capture restores the prior edit.

`TouchupEditedPoint` accepts Cartesian teaching without joint capability. Pose-only `Touchup` clears previous angles, validity and mode. With valid joint feedback the device also attempts to capture the corresponding angles. `SaveSkillPoint` attaches joints only if the submitted BRF pose exactly matches the current stationary feedback record; a computed or older Cartesian measurement remains unavailable as a measured joint pair.

`ReplaceEditJoints` checks all six finite values against the actual configured `ST_Settings_MotionLimits`. Joint limits must be enabled and have finite, ordered bounds. `UpdateJointPointDraft` restores the old edit if any joint or mode validation fails. Normal point save, cancel, dirty state and file transactions remain the persistence path. Storage also applies the supported finite joint encoding envelope of +/-10000 rad.

Changing Cartesian coordinates or frame through pose APIs invalidates the joint pair. HMI pose and joint edits clear validity and mode until the operator explicitly validates a manual seed. A robot or point context change replaces or expires the local draft. Frame or TCP changes do not turn a seed into a new measured pair; recapture is required to establish a new pair. Point databases belong to their assigned robot; importing a seed does not prove its mechanical provenance.

## Motion data flow

Point lookup copies all joint metadata into `ST_Target`. Skill lookup resolves the Cartesian pose into BRF while keeping that metadata. `F_OffsetTargetTool` copies the whole target before changing coordinates, so an approach retains its IK seed. It rejects an explicit joint endpoint because Cartesian offsets have no defined meaning for joint coordinates.

PickAt keeps the mode for its joint approach. Its linear legs request automatic Cartesian movement. Related standard skills also keep linear movement Cartesian. Requests retain the existing accepted parameter and command value snapshots; later HMI edits do not modify accepted records.

Named movement requests, including HOME and SAFE, select the mode from their command settings. Stored point angles supply the reference. A command containing an explicitly valid manual reference uses those angles instead. This rule keeps automatic mode explicit at the request boundary. `MoveToEditedPoint` uses the edited point's own mode and angles.

The device resolves explicit mode to `MoveJJoints` before robot resolution and ordinary motion validation. It checks configured joint limits for every stored-reference mode. Existing motion ownership, limits, application permissions, TCP synchronization, stop and recovery paths remain active. Unknown modes and unavailable joint data are rejected.

## Native adapters

UR reports `SupportsJointHint() = TRUE`. Its encoder keeps the resolved Cartesian pose in the native request and carries a separate six-angle seed. The transport constructs `target_pose` and `q_near`, checks `get_inverse_kin_has_solution`, computes `get_inverse_kin(target_pose,qnear=q_near)` and sends `movej(q_target,...)`. An offset target therefore remains the actual endpoint. Blend radius is zero.

The command uses the existing sequence, opcode and registers 24–27. An unavailable IK solution writes result 8001 and command status 4, then returns without movement. The transport forwards that correlated error and its reason. Native execution and stop correlation remain in the existing command protocol.

UR firmware must provide the documented IK functions. `qnear` chooses a nearby solution; it is not a collision-free path guarantee. Physical reachability, firmware behavior and controller safety limits require commissioning. References: [UR inverse kinematics](https://www.universal-robots.com/manuals/EN/HTML/SW10_10/Content/prod-scriptmanual/all_scripts/get_inverse_kin.htm) and [UR IK availability check](https://www.universal-robots.com/manuals/EN/HTML/SW10_10/Content/prod-scriptmanual/all_scripts/get_inverse_kin_has_solution.htm).

Mecademic and axis adapters reject an explicitly requested Cartesian hint. No manufacturer posture is inferred from joint signs. Mecademic retains its existing explicit joint command. Axis devices do not accept six-axis stored-reference modes. The common communication interface provides `SupportsJointHint`; the default is false.

## File exchange

The PLC writer and Python writer emit the following semicolon-separated schema with marker `mm_rad_v3`:

```text
id;name;pose_kind;ref_frame;x;y;z;rx;ry;rz;unit_version;joints_valid;j1;j2;j3;j4;j5;j6;joint_mode
```

Positions use millimetres. Cartesian orientation and joint angles use radians. `joints_valid` accepts only `0` or `1`; `joint_mode` accepts only `0`, `1` or `2`. Unavailable data has flag zero. A nonautomatic mode requires available data. Incomplete rows, unknown modes, mismatched markers and nonfinite joint values are rejected. PLC loading validates candidate storage before replacing the active database.

Legacy Cartesian files and `mm_rad_v1` files load with unavailable joints and automatic mode. The Python reader also accepts joint-bearing `mm_rad_v2` input with automatic mode. Explicit `dumps(..., schema="mm_rad_v1")` rejects joint-bearing records. Default Python export and atomic writes preserve the extended metadata. RoboDK export keeps the existing backup and external-edit checks. Its optional drop operation clears both joint data and mode.

RoboDK preserves a reference only for the same point identity, frame and unchanged Cartesian coordinates within `1e-9` conversion roundoff. A changed pose or frame invalidates that reference. It cannot certify a measured pair after external TCP or geometry changes.

## HMI operation

The existing point editor contains six numeric joint fields in radians, explicit seed availability and one three-option mode selector. Measured joints are shown separately on the PointManager panel with feedback availability and reason. `Capture current pose + joints` uses a dedicated PointManager request and does not move the robot. Create or select an edit first, then capture, inspect and save it. Cancel discards the PLC edit.

The existing motion editor exposes the three meanings and six manual angles. Named requests use saved point angles unless a manual reference is marked valid. Before writing, RequestManager checks capability, joint availability, configured limits, point identity, prepared draft and current device context. Editing or selecting a mode alone never submits movement.

Point updates contain `nEditedPointId`, all six angles, availability and mode. Capture, update and save use fresh strictly increasing request IDs. Save first applies and confirms the complete edit, including the six joint values, then issues a separate save request. A changed point, device, draft or superseded request cancels the operation. PLC validation repeats the identity and data checks.

The cached ADS definitions include the new target, point, feedback and HMI fields. UserControl context parameters still bind to the existing DraftManager and RequestManager. Generated `bin` files are not deployment artifacts for this change; the HMI source and ADS layout must be built together during commissioning.

## Offline verification

Executed checks:

- Eight point-codec and RoboDK scan tests.
- Six joint-reference and UR simulation-parser tests.
- Eight source-contract checks, including evaluation of the actual pure ST joint-limit expressions, XML/control-block checks, native hint/error wiring, HMI JSON/control IDs and ADS cache fields.
- Seventeen existing simulator runtime tests with stubs.
- Eleven HMI joint-request/draft tests and six existing HMI jog-request tests.
- Existing declaration checker: zero interface/signature mismatches.

Commands:

```powershell
python -B -m unittest discover -s ROBITF_Library/Simulation/UR_RoboDK -p test_point_store.py -v
python -B -m unittest discover -s ROBITF_Library/Simulation/UR_RoboDK -p test_joint_reference.py -v
python -B -m unittest discover -s ROBITF_Library/Simulation/UR_RoboDK -p test_joint_contract.py -v
python -B -m unittest discover -s ROBITF_Library/Simulation/UR_RoboDK -p test_sim_runtime.py -v
python -B ROBITF_Library/tools/check_diagnostic_declarations.py
node --test ROBITF_HMI/tests/request-manager-joints.test.cjs ROBITF_HMI/tests/request-manager-jog.test.cjs
```

These checks do not execute the PLC parser, teaching state machine or URScript on a controller. They do not replace a TwinCAT compilation, HMI rendering check or hardware commissioning. No compilation, PDF generation, library export/install, PLC activation/download, live value writes or movement attempts were performed.

## Change report

Changes cover COMMON point/target/feedback types, the joint mode enum and joint-limit helper; PointManager serialization, capture and requests; device resolution and teaching; standard skill linear legs; UR native request encoding and script generation; unsupported adapter diagnostics; the Python codec, synchronizer and simulation parser; existing HMI editors, draft/request handling and ADS cache; and offline tests. Documentation sections for motion, tools and skills describe these contracts. Illustration descriptions distinguish the Cartesian endpoint, IK seed and explicit joint endpoint.
