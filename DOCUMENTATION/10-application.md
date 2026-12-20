# 10 — How the current application uses ROBITF

## Project and instances

`RUNTIME.plcproj` compiles the task, runtime status type, settings/runtime GVLs and `MAIN`. `PlcTask.TcTTO` calls MAIN every 10,000 microseconds at priority 20. The configured cycle context uses 10 ms.

| Instance | Type | Component ID |
| --- | --- | --- |
| `UR_ALPHA` | `ADAPTER.FB_A4_Robot_UR` | 100; integrated feature IDs reserve 101–105 |
| `GRIPPER` | `ADAPTER.FB_A4_Gripper_Robot` | 200 |
| `PICK` | `EXECUTION.FB_E4_PickAt` | 300 |

Application caller/owner ID is 1; HMI caller ID is 2. `GVL_SETTINGS` holds settings and draft PickAt parameters. `GVL_RUNTIME` holds inputs, local request edges and exported status/diagnostic mailboxes.

## Initialization and startup

`InitializeApplication` binds settings and the speed-override pointer. It initializes UR and tracks configuration request 1 on the robot and its integrated features. It binds the gripper to the robot, sets it up, registers it as the configured tool and submits tool configuration.

PickAt receives separate motion-command, resource and feedback references to the robot, and equivalent gripper interfaces. Setup/configuration follow before normal service. Initialization acceptance is recorded separately from completion of tracked lifecycle requests.

`ServiceLifecycle` acquires the link, starts communication and individually starts motion, safety, points and jog services. It starts the gripper, acknowledges commissioned TCP selection when eligible, starts the robot, then starts PickAt's component service. Every accepted lifecycle request is tracked to its identified result.

Tracking has sixteen slots. Missing/mismatched results remain unresolved and trigger failure handling; they are not discarded as completed work.

## Scan order

After initialization, MAIN applies inputs, increments the cycle ID, sets its period and services UR, then gripper. It monitors lifecycle requests and handles rearm/startup/gripper-stop work. It refreshes execution permission before local execution submission, handles permit loss and requests, cycles PickAt, and publishes runtime/diagnostic status.

The order matters: PickAt sees the robot/gripper state already refreshed in that scan. The UR wrapper internally cycles its own transport/communication/features; MAIN does not duplicate those calls.

## Inputs and permissions

Machine permission is `bSafetyInputsValid AND NOT bEStopActive AND NOT bSoftwareStopActive`. Execution permission additionally checks robot operational state, synchronized/selected TCP, gripper TCP readiness, robot/gripper active lifecycle and absence of a lifecycle-request failure.

The current `ApplyInputs` also assigns commissioning assertions such as hardware enable, exclusive native control, physical-tool confirmation and several gripper native/TCP/feedback validity flags. Runtime defaults include safety-input-valid and power/brake request values. These source assignments describe the example's integration assumptions; they are not measurements proving an actual machine state. Real commissioned mappings must establish those facts independently.

## One PickAt request

1. The application continuously supplies the draft `PICK_PARAM`; its default target is named `PICK` in PointManager.
2. A rising `bExecutePick` edge allocates a fresh local execution request ID.
3. Admission checks that the skill service is started and execution is permitted.
4. `PICK.StartExecution` validates and snapshots the run, returning a receipt/execution ID.
5. Subsequent PickAt cycles acquire resources and submit identified robot/gripper operations.
6. Those operations pass through device/communication/native validation and return correlated outcomes.
7. Runtime status publishes the receipt, execution, result and sequence separately.

The named target must be taught/loaded. The application does not make an undefined zero pose a valid pickup point. Object feedback is required by the current settings.

## Controls and ownership

Local control priority is Abort, Pause, Resume, then Execute. Local control checks the active execution matches the locally owned run and application caller ID. HMI-owned runs use their own ownership contract.

`bApprovePausedMotion` requests approval only for a paused run with execution permission; approval does not generate Resume. Loss of application permission has a separate stop path, including HMI-owned work.

`bRearmLifecycle` clears application startup/request-failure latches only after its checks: valid stopped motion, no pending lifecycle work, no gripper command, no active pick and eligible components. It performs no safety reset, component fault reset or automatic production continuation.

Source checks: application MAIN and its initialization/input/lifecycle/request/rearm/status methods; both GVLs; PLC task and project file. See [source reference](source-reference.md).
