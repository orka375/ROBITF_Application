# Control permissions audit: ROBITF_APP and ROBITF_Library

Historical findings before `GVL_Permissions` was implemented. The adjacent CSV is the same pre-change inventory. For current mappings and defaults, see `ROBITF_APP/ROBITF_APP/RUNTIME/GVLs/GVL_Permissions.TcGVL` and the runtime README's Central permissions section.

Static source audit, 2026-12-20. Scope: `ROBITF_Application/ROBITF_APP/ROBITF_APP/RUNTIME`, editable PLC sources under `ROBITF_Library/TwinCAT Project1`, and the control consumers in `ROBITF_HMI/ROBHMI`. Generated boot files, compiled libraries, package dependencies and `Masterproject2` are excluded. This verifies source behavior, not the currently downloaded PLC binary or commissioned IO mappings.

The example names `bEnableHMIContorl` and `bAllowProgrammAccess` do not occur in these PLC sources. The actual HMI switch is `bHmiControlEnabled`. PLC control is authorized through caller identity, ownership and resource reservations rather than one global program-access flag.

## 1. HMI settings that the integrator must configure

| Flag / setting | Required value / purpose | Current application behavior |
|---|---|---|
| `ST_Settings_Base.bHmiControlEnabled` | `TRUE` on each component to be controlled | Default `FALSE`. `MAIN.BindHmi` explicitly enables only `GVL_Cell.SET_CELL`. Device, feature, communication, tool and skill settings are otherwise left at their defaults. |
| `ST_Settings_Base.nHmiCallerId` | Nonzero authorized caller ID | Default `0`. `MAIN.BindHmi` assigns `9000` only to `GVL_Cell.SET_CELL`. This is required even though it is not a BOOL. |
| `<component>.bHmiManualExecutionAllowed` | `TRUE` to expose manual execution through the execution UI | Default `FALSE`. Startup deliberately assigns `FALSE` to the registered standalone skills and `TRUE` to `P_DEMO`. Process-owned procedures are also assigned `FALSE`. This is a UI opt-in; it does not replace PLC authorization. |
| `<component>.bHmiParameterEditingAllowed` | `TRUE` to expose supported parameter drafts as editable | Default `FALSE` in the library, but already explicitly assigned `TRUE` for registered application skills, the demo process and its procedures. Actual editing additionally checks control permission, state and schema. |
| `<motion-device>.bHmiJogHoldEnabled` | `TRUE` to expose HMI hold-to-run jog buttons | Default `FALSE`; no application enable assignment found. `SetupFeatures` copies it into feature descriptors, including `JOG`. Set before feature setup/registry publication. |
| `<motion-device settings>.bEnableJog` | `TRUE` to enable the PLC jog function | Default `FALSE`; no application enable assignment found. Separate from the HMI jog flag. |

The actual base permission condition in `FB_0_Component.HMI_ControlPermitted` is:

```iecst
SettingsAvailable()
AND GetBaseSettings().bHmiControlEnabled
AND (GetBaseSettings().nHmiCallerId <> 0)
AND _setupValid
```

Executable lifecycle components additionally reject HMI control when their nonzero owner differs from `nHmiCallerId`. Choosing `9000` everywhere therefore does not grant direct control of skills owned by devices or processes. `P_DEMO` controls in the demonstration UI are forwarded through CELL's command interface.

**Configure the bound settings.** If `SET_B` is bound, `GetBaseSettings()` reads that structure; assigning the inherited FB input `bHmiControlEnabled` or `nHmiCallerId` alone does not override it. Those FB inputs are the fallback for components without a settings pointer.

Application settings to review:

| Component | Settings root |
|---|---|
| ALPHA | `GVL_Alpha.SET_UR_ALPHA` |
| DELTA | `GVL_Delta.SET_AXIS_DELTA` |
| CHARLIE | `GVL_Charlie.SET_MECA_CHARLIE` |
| FOXTROTT | `GVL_Foxtrott.SET_AXIS_FOXTROTT` |
| VERISENS device / communication | `GVL_Cameras.SET_CAM_VERISENS` / `GVL_Cameras.SET_COMM_VERISENS` |
| Tools | `GVL_Tools.SET_TOOL_GIMATIC`, `SET_TOOL_TeachTool`, `SET_TOOL_CAMERA`, `SET_TOOL_EMAG`, `SET_TOOL_SENS` |
| Skills | Corresponding `GVL_Skills.SET_S_*` structure |
| Demo process / CELL | `GVL_Processes.SET_P_DEMO` / `GVL_Cell.SET_CELL` |

Motion-device feature settings are separate nested settings: `.MOTION`, `.PM`, `.JOG`, `.SAFETY`, and `.COMMAND`; communication uses `.COMM`. Enabling the device's base HMI setting does not automatically enable every feature's base HMI setting. For externally instantiated communication blocks, review the settings bound in `MAIN.Configure_*` as well.

## 2. Native hardware authorizations not enabled by the application

All flags below default to `FALSE` and have no automatic enabling assignment in the inspected application/library, except the explicitly described motion-permission forwarding. These gates affect commands from both PLC and HMI.

| Exact application instance | External flags | Purpose |
|---|---|---|
| `GVL_Alpha.UR_ALPHA.UR_TRANSPORT` | `bHardwareEnabled`, `bMotionPermitted`, `bExclusiveProgramControl` | Enable transport, authorize motion, and commission exclusive script-channel and RTDE-register 24..27 ownership. |
| Same UR transport | `bToolOutputConfigurationPermitted` | Permit native tool-output electrical configuration. Needed for that operation, not every robot command. |
| Same UR transport | `bResetPermitted`, `bUnlockPermitted`, `bSafetyRestartPermitted`, `bManualConditionConfirmed` | Reset/recovery permissions; protective-stop unlock and safety restart require their separate confirmations. |
| `GVL_Charlie.TRANSPORT_MECADEMIC` | `bHardwareEnabled`, `bRemoteAuthority`, `bTCPConfigurationPermitted`, `bResetPermitted` | Hardware/remote authorization, native SetTRF commissioning, reset. |
| `GVL_Delta.TRANSPORT_BECKHOFF` | `bHardwareEnabled`, `bPowerEnable`, `bRemoteAuthority`, `bResetPermitted` | Axis transport, power authorization, remote authority, reset. |
| `GVL_Foxtrott.TRANSPORT_XENAX` | `bHardwareEnabled`, `bPowerEnable`, `bRemoteAuthority`, `bResetPermitted` | Same gates for the Xenax axis. |
| `GVL_Cameras.TRANSPORT_VERISENS` | `bHardwareEnabled`, `bRemoteAuthority`, `bExclusiveTriggerControl`, `bResetPermitted` | Camera transport, exclusive trigger ownership, reset. |

`bMotionPermitted` is an external input of the UR and Mecademic transports, and defaults to `TRUE` on Xenax. `MAIN.Cycle_Charlie` and `Cycle_Foxtrott` already forward the corresponding device's `bApplicationMotionPermit`. **UR does not have that forwarding assignment:** `FB_A4_Robot_UR.ServiceCycle` calls its transport with only `stRequest`. Consequently `GVL_Alpha.UR_ALPHA.UR_TRANSPORT.bMotionPermitted` remains an additional external requirement even when the device's `bApplicationMotionPermit` is TRUE.

Recovery also has a capability gate on the communication adapter:

- `GVL_Alpha.UR_ALPHA.UR_COMM.bNativeResetSupported`
- `GVL_Charlie.COMM_MECADEMIC.bNativeResetSupported`
- `GVL_Delta.COMM_BECKHOFF.bNativeResetSupported`
- `GVL_Foxtrott.COMM_XENAX.bNativeResetSupported`
- `GVL_Cameras.COMM_VERISENS.bNativeResetSupported`
- UR additionally: `.bNativeUnlockSupported`, `.bNativeSafetyRestartSupported`.

These default to `FALSE`; no assignments enabling them were found. Set capability flags only for the recovery actions actually provided by the integration. The inherited communication input `bManualConditionConfirmed` also remains external and participates in external-condition recovery checks. Generic native adapters declare unlock/restart capability flags, but their generic implementation only uses the reset capability; the UR adapter supplies the unlock/restart implementation.

## 3. Tool and gripper commissioning gates

No enabling assignments were found for these inputs. The concrete application instances are listed so they can be configured at the integration boundary.

| Instances | Flags | Meaning |
|---|---|---|
| `GVL_Alpha.UR_ALPHA`, `GVL_Charlie.MECA_CHARLIE` | `bPhysicalToolConfirmed` | Independently confirm actual mounted tool/controller TCP, including the bare flange. Tool registration alone does not perform this confirmation. Tool selection/TCP synchronization is also required. |
| All five `GVL_Tools.TOOL_*` instances | `bTCPConfirmed`, `bToolFeedbackValid` | Confirm tool TCP and provide valid tool evidence; required by `TCPReady()`. |
| `GVL_Tools.TOOL_GIMATIC`, `GVL_Tools.TOOL_EMAG` | `bActuationPermitted`, `bActuatorStopped` | Permission to actuate and independent stopped-state evidence. |
| `GVL_Tools.TOOL_GIMATIC` | `bNativeConfigured`, `bToolOutputConfigurationConfirmed` | Confirm the robot output binding and commissioned tool-output configuration. |
| `GVL_Tools.TOOL_EMAG` | `bOutputMappingEnabled`, `bInitialOutputValid` | Enable the PLC output mapping and confirm the commissioned initial bistable output level. |
| Same EMAG | `bInitialOutputLevel` | Actual initial output level; may be `FALSE` or `TRUE`. It is not an enable switch. |

Sensor-backed grippers also require real `bGripFeedback`/`bReleaseFeedback` according to the configured sensor contract. The application explicitly disables grip/release sensor requirements in its tool settings. `bHasPartFeedback` is a separate setting, default `TRUE`; it is not disabled by those two assignments. Match it to the actual workpiece-sensor contract.

## 4. Skill, process and pallet confirmations

| Application path | External flag | Behavior |
|---|---|---|
| `GVL_Skills.S_A_LM` | `bCalibrationConfirmed` | Landmark calibration acknowledgement; no automatic enabling assignment. |
| `GVL_Skills.S_C_CT` | `bOldToolConfirmed`, `bNewToolMounted`, `bNewToolConfirmed` | Stage-specific tool-change confirmations; no automatic enabling assignments. They describe different physical stages. |
| `GVL_Skills.S_A_P` | `bHmiPalletVerifiedEmpty` | Independent empty-pallet confirmation passed to HMI pallet reset; no automatic enabling assignment. |
| `GVL_Processes.P_DEMO.Feedback` | `bStateReconciled` | External process-state reconciliation acknowledgement. The program can clear it to `FALSE`; it never supplies the positive acknowledgement itself. |

Library users must also provide `bApplicationPermit` on the execution skills, `bRobotMotionPermit` on ChangeTool, `bHoldPermitted`/`bRetractPermitted` on PressButton, and `bSearchRetractPermitted` on FindObjectZ/Unstack. They are integration inputs, but are **already assigned by MAIN/procedures for the connected demo paths**. `bHoldPermitted` defaults to `TRUE`; the other permissions default to `FALSE`. For standalone invocation, supply the process-specific interlocks that the demo procedures normally own.

Other library skill inputs such as `bRequireObjectFeedback`, `bApproachAfterMeasurement`, and the application's `bUseExplicitApproach` choose behavior. They are not blanket access permissions.

## 5. External feedback prerequisites, not static enable switches

These are also not fabricated by the program. A valid integration must supply them, but their values follow real equipment state rather than being permanently set to TRUE.

| Location | Inputs/evidence |
|---|---|
| `GVL_Cell` | `bSafetyInputsValid`, `bSearchSensorValid`, door/button/docking/search IO and `bEStopActive`. Normal motion requires valid safety inputs, closed door, no active E-stop. |
| Beckhoff/Xenax transports | `bNativeFeedbackValid`, fresh native sample sequence, `bControllerDisabledConfirmed`, `bHomedFeedback`, valid native axis references. Disabled-state confirmation is conditional evidence used for stop confirmation. |
| Mecademic transport | `bInProcessDataValid`, fresh native sample sequence, `bJointFeedbackValid`, `bVelocityFeedbackValid`, native status PDO booleans and velocity/joint data. |
| Tools/grippers | `bToolFeedbackValid`, `bActuatorStopped`, and configured sensor evidence. |
| Library execution skills | Search/contact/object/classification/docking evidence as required by the selected operation and parameters. MAIN maps several of these from actual application IO. |

UR remote mode, power state, RTDE validity, queue state, native ready state and standstill are evaluated from transport/controller feedback. In particular `UR_TRANSPORT.bRemoteConfirmed` is a computed output, not a permission the user should set.

## 6. Commands and optional settings excluded from the manual-enable list

- UR `bPowerOnRequest`, `bBrakeReleaseRequest`, `bPowerOffRequest`, and Mecademic `bActivateRequest`, `bDeactivateRequest`, `bResumeEmptyQueueRequest` are operator/application commands. They are externally issued, not permanent permissions.
- `bEnabled` in device/CELL settings defaults to `TRUE`; application GVLs already explicitly enable the principal devices/CELL.
- `bEnableAutomaticErrorRecovery` defaults to `FALSE`; opt in only if automatic recovery is desired. Manual control does not require it.
- `bAutoLoad` and `bAutoPersist` default to `TRUE`; these are point-storage policies.
- `bEnforceAxis`, `bEnforceJoints`, `bEnforceCartesian`, `bUseInstallationPose`, sensor-presence flags, and landmark/recipe strategy flags configure behavior or geometry. They are not general access gates.
- Low-level `FB_A0_UR_Script.bEnable` and RTDE enable inputs are driven by the UR transport. RTDE `bEnableInputs` is explicitly passed `FALSE` by this transport. They do not belong on the application's manual-enable checklist.
- `bTransportBound`, jog capability/permission inputs, status `bCan*`/`bControlEnabled`, motion leases, resource grants, setup/config-valid state and registry readiness are assigned or derived by the program. Do not manually force them as configuration.
- `bHmiSimulation` labels simulation in the registry; it is not a control-permission switch.

## 7. Non-BOOL prerequisites for PLC control

The library requires Setup, accepted configuration, valid cyclic context, fresh request IDs, caller/owner identity and appropriate execution/resource grants. MAIN already performs setup/configuration and schedules cyclic services. It does not automatically issue all start, power, homing, tool-selection or recovery operations.

For direct HMI execution, configuring UI flags alone is insufficient: the lifecycle owner check and resource admission still apply. Changes to registration metadata must be made before setup/registry publication or followed by the appropriate registry rebuild.

## Evidence and inventory

The adjacent `control-flags-inventory.csv` enumerates BOOL inputs of PLC POUs plus BOOL settings fields and demo feedback fields, with declaration locations/defaults and same-name assignment sites. Assignment matches are a lexical cross-reference: review the receiver because the same member name can belong to different types. The CSV includes command and feedback inputs for completeness; the tables above identify their role.

Principal implementation references, relative to repository root:

- `ROBITF_Library/TwinCAT Project1/CORE/POUs/Component/FB_0_Component.TcPOU`: `HMI_ControlPermitted`, `GetBaseSettings`, `RegisterHmiComponent`.
- `ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Motion/FB_D2_MotionDevice.TcPOU`: jog input binding and `SetupFeatures`.
- `ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Motion/FB_D4_Manipulator.TcPOU`: tool selection, TCP confirmation and motion admission.
- `ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Tool/FB_D2_Tool.TcPOU` and `FB_D3_Gripper.TcPOU`: TCP readiness and actuation gates.
- `ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Robot/FB_A0_Transport_UR.TcPOU`, `FB_A0_Transport_Mecademic.TcPOU`; corresponding Axis/Camera transport files: native authorization checks.
- `ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Native/FB_A4_NativeUnitAdapter.TcPOU`, `FB_A3_NativeCameraAdapter.TcPOU`, and Robot/`FB_A5_Comm_UR.TcPOU`: recovery capabilities and external-condition checks.
- `ROBITF_Application/ROBITF_APP/ROBITF_APP/RUNTIME/POUs/MAIN.TcPOU`: `BindHmi`, `Configure_*`, `Cycle_*`, `UpdateCellPermissions`, `UpdateSkillInputs`.
- `ROBITF_HMI/ROBHMI/Scripts/RegistryClient.js`, `ExecutionManager.js`, and `UserControl/Features/Jog/UC_Jog.usercontrol`: UI permission consumers.

No PLC control values or executable sources were changed by this audit.
