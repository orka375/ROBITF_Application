# Figure and graphics plan

This catalogue proposes **100 figures** for the [technical documentation](README.md). It deliberately includes more candidates than a final edition may need. The emphasis is on explaining mechanisms and capabilities, with limited demonstrator material.

Each row describes a proposed figure, not an existing asset or a verified runtime observation. An implementation diagram must be checked against the relevant methods before drawing its final arrows and conditions. Screenshots and measured plots require actual captures; synthetic illustrations must be labeled as examples.

## Priorities and production approach

| Priority | Meaning |
| --- | --- |
| **A** | Core explanatory figure: create in the first production pass. |
| **B** | Valuable detail or worked example: include when developing that subject. |
| **C** | Additional depth/reference: useful if space and production effort permit. |

- Use **Mermaid** for maintainable architecture, dependency, flow, sequence and state diagrams when its layout remains readable.
- Use **SVG/vector drawings** for geometry, frames, robot posture, spatial paths and annotated data structures. Retain an editable source.
- Use **plots/timing diagrams** for signals, freshness, IDs, limits and stop evidence. Distinguish illustrative values from measurements.
- Use **annotated screenshots** for actual project structure, symbol inspection and operator views. Crop around the technical point and retain readable labels.
- Use the same object colors throughout: Application, CORE, features, devices, execution, adapters/transport and external systems. Do not use color as the only distinction.
- Distinguish inheritance, containment, interface dependency, calls and data flow through line styles and a legend. A source dependency arrow must not look like an execution-order arrow.
- Put prerequisites and important limits in the graphic/caption. Mark V1 context, proposed extensions and pending V2 integration explicitly.
- Prefer several focused figures to one diagram containing the whole framework. Reuse the same figure by cross-reference when its explanation applies in multiple chapters.

## 01 — Architecture and responsibilities

Placement: [chapter 01](01-architecture.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F01 | A | **ROBITF in the automation system** — block diagram | Application/HMI, reusable library, native controller and equipment; distinguish requests, feedback and responsibility boundaries. Establish the system's purpose immediately. |
| F02 | A | **Seven library projects** — dependency graph | Actual `.plcproj` references among COMMON, CORE, FEATURES, DEVICES, ADAPTER, EXECUTION and CELL. Explain code organization without confusing dependencies with cycle order. |
| F03 | A | **Component inheritance tree** — class diagram | Current device, feature and execution branches with actual `EXTENDS` declarations. Make reusable behavior and specialization visible. |
| F04 | A | **A robot assembled from features** — containment diagram | UR wrapper, communication/transport and MOTION/SAFETY/PM/JOG; show contained instances and externally bound gripper. Explain composition. |
| F05 | A | **Five relationships to one object** — relationship diagram | Structural owner, cyclic owner, dependency, exposure and execution authority around one robot/skill example. Prevent ownership concepts from being conflated. |
| F06 | B | **One device, several capability interfaces** — interface diagram | Robot command, resource and feedback interfaces used by a skill; show one underlying instance providing distinct contracts. |
| F07 | B | **Library availability and application use** — capability map | Available device/adapter/skill families alongside the current application's UR/gripper/PickAt selection. Mark CELL integration and broader demonstrator integration as pending. |

## 02 — Component runtime

Placement: [chapter 02](02-component-runtime.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F08 | A | **Base component lifecycle** — state diagram | Actual base transitions, triggers and completion guards; show Reset/Recover separately. Explicitly identify the diagram's scope rather than applying it unchanged to every derived block. |
| F09 | A | **Component service versus workload** — aligned timelines | Component EXECUTING spanning idle periods and several separate execution runs. Explain why active service does not mean a pick is running. |
| F10 | A | **One PLC scan** — ordered flow | Input refresh, communication feedback, feature updates, lifecycle, workload and status publication for the inspected application. Explain data age and decision order. |
| F11 | B | **Transition votes** — worked aggregation graphic | Allow/Wait/Deny votes from several participants, first-denial retention and unknown-vote handling. Show why a later Allow cannot override a blocker. |
| F12 | B | **Transition and hook order** — sequence diagram | Legality/guard evaluation, exit, state commit, entry and cyclic hooks in verified dispatch order. Distinguish decision-making from committed actions. |
| F13 | B | **Valid and rejected cycle contexts** — annotated examples | Host ID, cycle ID, positive period, duplicate context and reentrant entry. Show the difference between cycle owner and serviced host. |
| F14 | C | **Instance lifetime and references** — memory/lifetime sketch | Long-lived application/FB storage, pointers to settings/signals and invalid temporary/relocated targets. Explain why valid addresses must outlive consumers. |

## 03 — Settings and requests

Placement: [chapter 03](03-settings-and-requests.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F15 | A | **Settings inheritance and composition** — type diagram | UR settings inheritance plus contained COMM/MOTION/SAFETY/PM/JOG records. Make each feature's independent base settings visible. |
| F16 | A | **Settings pointer binding** — memory/reference diagram | Application record, most-derived pointer, inherited views and shared COMM address used by adapter/transport. Distinguish addresses from copies. |
| F17 | A | **Draft parameters and accepted snapshot** — timeline | Draft edits before/after acceptance, fixed run target and continuously evaluated permission/feedback. Explain what can change during a run. |
| F18 | B | **When settings changes take effect** — lanes/timeline | Immediate reads, next-command defaults, reconnect endpoint changes and explicit TCP/configuration transactions. Use only confirmed consumer behavior. |
| F19 | A | **Identity and correlation map** — annotated request chain | Component/caller/request/execution/context/native-command/stop IDs across one operation. Show domains and widths where relevant. |
| F20 | A | **Acceptance is not completion** — sequence diagram | Submit, receipt, cyclic startup/resource acquisition, native action and terminal result. Include an accepted request that later fails. |
| F21 | B | **Replay and bounded history** — worked timeline | Exact stored repeat, conflicting ID reuse, receipt eviction, high-water mark and exhaustion. Explain why old lookup data can differ from a new invocation's rejection. |

## 04 — Communication and native adapters

Placement: [chapter 04](04-communication-and-adapters.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F22 | A | **Command journey through the layers** — sequence diagram | Skill/device, communication, native adapter, transport and controller; identify validation, preparation, publication and correlated feedback. |
| F23 | A | **UR communication channels** — protocol architecture | Dashboard, URScript and RTDE roles with verified channel configuration. Show which path carries control, commands and observations. |
| F24 | B | **Adapter versus transport** — contract diagram | Native request/feedback structures between common hooks and protocol implementation. Explain the seam used to add another controller. |
| F25 | A | **Fresh feedback and stale feedback** — timing plot | Samples/timestamps, age threshold, freshness loss and invalidation of command/motion evidence. Explain why an open socket does not establish readiness. |
| F26 | B | **Independent status dimensions** — example dashboard schematic | Connection, controller readiness, command progress, motion, stop and recovery. Include connected-but-not-ready and stopped-but-recovery-required examples. |
| F27 | B | **Effective command capability** — layered filter | Device validation → resolution → adapter support → encoding → runtime permission. Use the axis adapter/device mismatch as a concrete example. |
| F28 | C | **Connection loss during a command** — branching timeline | Last confirmed stage, unknown acceptance/outcome, reconnect and reconciliation before new work. Avoid implying automatic replay. |

## 05 — Motion and geometry

Placement: [chapter 05](05-motion-and-geometry.md). Spatial figures are especially valuable here.

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F29 | A | **All reference frames in one cell** — 3D schematic | WRF, robot BRF, fixture CRF, flange, TCP/TRF and camera axes. Label transform directions and units. |
| F30 | A | **Resolving an absolute target** — geometric worked example | One fixture-local point converted through CRF into BRF. Show coordinates before/after without moving the physical point. |
| F31 | A | **Relative BRF and TRF movement** — side-by-side paths | Same displacement numbers with rotated tool; show different physical directions. Explain frame-dependent relative motion. |
| F32 | B | **Rotation around the current TCP** — geometric comparison | Selected-frame orientation axes, TCP pivot and unchanged reference-frame origin. Explain the current relative resolver's pivot semantics. |
| F33 | A | **MoveL, Cartesian MoveJ and explicit joints** — comparison drawing | Same endpoint with different command meanings and illustrative paths. Mark curves as schematic rather than controller-predicted trajectories. |
| F34 | B | **Pose conventions at vendor boundaries** — conversion diagram | PLC RPY/millimetres, UR rotation vector/metres and vendor-specific representations. Emphasize that angle-unit conversion alone is insufficient. |
| F35 | B | **Mixed-axis orientation example** — axes/rendered pose | A pose with nonzero roll, pitch and yaw, compared with a changed rotation order. Make convention errors visible. |
| F36 | B | **One TCP pose, different arm postures** — robot silhouettes | Different joint configurations at the same pose; taught joint hints versus explicit joint targets. Do not imply guaranteed path clearance. |
| F37 | A | **Defaults, overrides and limits** — pipeline diagram | Draft dynamics, zero/default substitution, effective override and software/native checks in verified order. Display PLC/native units at the boundary. |
| F38 | B | **Why a dynamics request is rejected** — limit plot | Example requested velocity/acceleration against commissioned limits, with native/PLC unit equivalence. Label numbers as illustrative or source defaults. |
| F39 | A | **Motion lease ownership** — state/timeline graphic | Free, acquired, inhibited, release pending and released; competing jog/skill/manual callers and required standstill evidence. |

## 06 — Tools and reusable features

Placement: [chapter 06](06-tools-and-features.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F40 | A | **Registered, selected, mounted and active tool** — relationship diagram | Four distinct concepts plus controller TCP state. Explain which observations and references establish each one. |
| F41 | A | **Acknowledging TCP versus sending SetTCP** — two sequences | Commissioned `SelectTool` path beside correlated native configuration. Include prerequisites and resulting synchronization state. |
| F42 | B | **Bare flange and mounted tool geometry** — paired schematic | Zero-offset flange TCP and nonzero tool TCP; show why TOOL=0 needs explicit physical/controller confirmation. |
| F43 | B | **Grip state and part presence** — four-state illustration | Open/closed gripper with and without a part, plus validity. Explain why actuator position cannot replace independent object evidence. |
| F44 | A | **Point editing and persistence** — data-flow diagram | Live collection, edit record, saved file, imported file and explicit load. Show which action changes which copy. |
| F45 | B | **Anatomy of a taught point** — annotated record | ID/name, frame, pose, joint data and validity. Connect fields to the robot/fixture/tool in a small spatial inset. |
| F46 | A | **Jog hold, heartbeat and command timing** — timing diagram | Press/release, heartbeat age, admitted command, interruption and rearm. Separate mailbox request IDs from hold authorization. |
| F47 | B | **Translation versus orientation jog** — paired path/axis drawing | Linear relative translation and joint-interpolated orientation-only target, with their different dynamics units. Reflect the current implementation. |
| F48 | B | **Pallet reserve and commit** — grid plus timeline | Calculated position, reservation owner/placement ID, verified commit and duplicate confirmation. Show why retries do not count a placement twice. |

## 07 — Executions, sequences and resources

Placement: [chapter 07](07-execution.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F49 | A | **Execution lifecycle** — state diagram | Current workload states, control/failure paths and terminal results. Keep separate from F08's component lifecycle. |
| F50 | A | **Admission and startup** — detailed flow | Replay gate, service readiness, parameter validation/snapshot, ACCEPTED, resource definition/acquisition and OnStart. Show rejection versus accepted startup failure. |
| F51 | A | **Submit once, check over several scans** — scan timeline | First-scan child submission, receipt registration, later matching result and one step advance. Contrast stale feedback with the current child. |
| F52 | B | **Parent and child identities** — execution tree | Parent context, separate child execution IDs and resource delegation. Explain why shared context does not mean shared execution ID. |
| F53 | B | **Sequential and concurrent procedures** — paired swimlanes | Serial children beside concurrent children with join/failure handling. Identify them as patterns supplied by concrete application workflows. |
| F54 | A | **Resource acquisition and failure cleanup** — sequence diagram | Stable resource-ID order, successful grants, failed acquisition and cleanup of partial ownership. Draw actual release/error behavior. |
| F55 | B | **Delegation and return of a grant** — stack diagram | Root owner, child/grandchild, maximum-depth concept and release returning authority to the parent. Include a rejected ownership cycle. |
| F56 | C | **Checkpoint and continuation choices** — decision diagram | Retained step/attempt, unresolved child outcome, continuation/restart/recovery alternatives. Use current sequence capabilities rather than old generic retry proposals. |

## 08 — Standard skill capabilities

Placement: [chapter 08](08-skill-capabilities.md). Use a consistent visual vocabulary for target, approach, motion, actuation and evidence.

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F57 | A | **PickAt spatial sequence** — annotated path | Joint approach, linear target move, grip/object confirmation and linear retract. Label target/approach and travel direction. |
| F58 | A | **PickAt steps and child results** — sequence chart | Actual step numbers, motion/gripper children, verification step and completion. Tie the spatial story to the code mechanism. |
| F59 | B | **Approach direction and target offset** — geometric detail | Component-wise BRF offset versus tool-axis approach construction and negative approach distance. Prevent direction/sign mistakes. |
| F60 | B | **PlaceAt and DropAt** — paired sequence strips | Actual differences in placement/release/retreat behavior and required initial grip state. Confirm details against each implementation before drawing. |
| F61 | A | **PickPlace with optional middle point** — path diagram | Pick/place approaches and targets, grip/release transitions and optional transfer point. Mark retained ownership across phases. |
| F62 | B | **PressButton and external conditions** — signal/sequence lanes | Pose arrival, pressed feedback, validity, hold permission and retract authorization. Explain the distinction between position and process completion. |
| F63 | B | **Sensor-guided search** — vertical path and timing | Search start/end, detection, captured pose, stop confirmation, result offset and retract permission. Identify FindObjectZ/Unstack differences. |
| F64 | B | **DetectColor data flow** — sequence diagram | Scene/measurement execution, returned measurement ID, application classification and matched Light/Dark result. Avoid obsolete fixed-decoder assumptions. |
| F65 | B | **Physical tool-change handshake** — swimlanes | Robot, changer axis, old/new tool lifecycle, external mounted evidence and native TCP configuration. Make the external mechanical responsibility visible. |
| F66 | B | **Landmark measurement geometry** — geometric schematic | Base/flange/camera/landmark/CRF transforms, photo pose, measured plane and calibration/tilt constraints. Mark the specific geometry assumptions. |

## 09 — Cell coordination

Placement: [chapter 09](09-cell-coordination.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F67 | A | **CELL coordinates externally owned instances** — ownership/call diagram | Application cycles devices/processes/CELL; CELL polls and requests through interfaces. Prevent registration from being mistaken for scheduling. |
| F68 | B | **Cell start prerequisites and dispatch** — flowchart | Required-device readiness, mode, selected process, motion evidence and start ticket. Distinguish dispatch success from completed production. |
| F69 | B | **Mode change during activity** — timeline | Deferred mode, global stop, settled execution and valid standstill before applying the change. No automatic process restart. |
| F70 | B | **Global speed calculation** — numeric graphic | Example cell/device/execution percentages, minimum result and application propagation to motion. Clearly identify the missing integration arrow where relevant. |
| F71 | C | **V1 demonstrator context** — compact cell layout | Alpha, Charlie, Delta, Foxtrott and camera with stock-to-pallet flow. One overview only; caption it as valid V1 setup with V2 integration pending. |

## 10 — Application assembly and operation

Placement: [chapter 10](10-application.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F72 | A | **Current application object graph** — wiring diagram | UR_ALPHA, GRIPPER and PICK; their command/resource/feedback interfaces, settings and IDs. Use current instance names. |
| F73 | B | **RUNTIME project structure** — annotated screenshot/tree | MAIN, task, two GVLs, runtime status DUT and library placeholders. Explain where each integration concern lives. |
| F74 | A | **Startup dependency ladder** — sequence diagram | Configuration, connection, communication/features, gripper, TCP acknowledgement, robot and PickAt service. Include asynchronous receipt monitoring. |
| F75 | A | **MAIN scan walkthrough** — swimlane diagram | ApplyInputs, robot/gripper cycles, lifecycle tracking, permission refresh, request processing, PICK.Cyclic and status/diagnostics. Reference F10 rather than repeat its generic explanation. |
| F76 | A | **Execution-permission calculation** — logic/data-flow diagram | Machine/tool permission, operational state, selected/synchronized TCP, active lifecycle and request-failure latch. Distinguish inputs from assertions/constants. |
| F77 | A | **One PickAt run end to end** — cross-layer trace | Local edge → request/receipt → snapshot/resources → native moves/grip → correlated result. Use a consistent sample identity set across F19/F22/F58. |
| F78 | B | **Local and HMI ownership** — two-client sequence | Separate callers, accepted owner, rejected unrelated control and explicit pause approval/resume. Explain control priority. |
| F79 | B | **Application runtime watch view** — annotated live screenshot | Matching receipt/execution/result IDs, sequence step, permission and lifecycle status for one recorded operation. Use actual captured data and baseline. |

## 11 — Diagnostics, stopping and recovery

Placement: [chapter 11](11-diagnostics-and-recovery.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F80 | A | **Runtime logging and retained diagnostics** — two-path flow | EventLogger publication alongside component diagnostic registry/HMI/lifecycle effects. Make plain why runtime Error is not automatically a fault. |
| F81 | B | **Diagnostic lifetime** — state diagram | Active/resolved crossed with acknowledged/unacknowledged, recurrence and new instance identity. Show acknowledgement does not clear the condition. |
| F82 | A | **Cause propagation across layers** — causal chain | Native rejection through command, device, skill and application/HMI. Preserve original cause and separate secondary rollback/release problems. |
| F83 | B | **Synchronous rejection and historical lookup** — two-attempt timeline | Accepted old invocation, rejected repeated-ID attempt and old retained result. Explain which diagnostic belongs to which attempt. |
| F84 | A | **Evidence required for stop confirmation** — timing/logic diagram | Matching request/stop sequence, finalized progress, valid feedback and standstill evidence. Include a stale-feedback case that remains unconfirmed. |
| F85 | A | **Pause, abort, stop and reset** — comparative timelines | Sequence advancement, native motion, retained resources and result for each action. Use actual supported paths, not assumed uniform behavior. |
| F86 | A | **Recovery and authorized continuation** — decision flow | Cause cleared, communication/controller/component recovery, part/path reconciliation, approval, explicit Resume or new run. Keep application rearm separate. |
| F87 | B | **Relative-motion replay hazard** — path example | A 100 mm request stopped after 40 mm; naive repeated relative command versus retained original destination. Label the geometry illustrative, not an automatic replan policy. |

## 12 — HMI and external clients

Placement: [chapter 12](12-hmi-and-clients.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F88 | A | **PLC/client data contract** — directional diagram | Read-only snapshots, editable drafts and authorized request mailboxes; identify PLC validation and response correlation. |
| F89 | A | **Mailbox transaction** — client/PLC sequence | Fresh ID, payload/target, trigger, PLC consumption and matching response. Show why successful transport write is not successful execution. |
| F90 | A | **Revision/session-aware acknowledgement** — sequence | Snapshot selection, component/instance/revision/session payload, request trigger and accepted/rejected response. Include stale-snapshot rejection. |
| F91 | B | **Typed parameter editor and generic execution controls** — schematic UI | Shared start/status/result controls beside skill-specific parameters. Label as conceptual unless captured from the actual HMI. |
| F92 | B | **Unknown and unavailable status presentation** — UI examples | Measured zero, stale data, unsupported field and denied control with reason. Prevent visually identical representations. |
| F93 | C | **Symbol/type compatibility** — version flow | PLC DUT/build → generated ADS/OPC UA symbols → client cache/bindings. Show the effect of a changed field/string width. |

## 13 — Simulation, extension and delivery

Placement: [chapter 13](13-simulation-and-extension.md).

| ID | Priority | Figure / form | What it should show and why |
| --- | --- | --- | --- |
| F94 | A | **Physical and simulated controller paths** — paired architecture | Same framework boundary, physical endpoint versus Python/RoboDK; distinguish UR network emulation and Mecademic ADS. Mark current symbol-routing integration status. |
| F95 | B | **Simulation command and sampled feedback** — timing diagram | Command ID, RoboDK movement, independent sampling and PLC freshness/completion checks. Explain fidelity and timing limits. |
| F96 | B | **Point/tool/frame exchange boundaries** — data-flow diagram | Saved records, RoboDK items, read-only frame bridge, PLC live collection and native TCP authority. Identify explicit load/confirmation steps. |
| F97 | B | **Adding an adapter** — extension map | Common communication contract, new translation/transport implementation, supported commands and independent feedback/stop contract. Highlight reused versus new code. |
| F98 | B | **Adding a skill or procedure** — extension map | Validation/snapshot hooks, resources, child operations, sequence behavior, diagnostics and application bindings. Show the base workload hook is not an implementation. |
| F99 | A | **Source to running application** — artifact pipeline | PLC source → dependency builds → exported/installed libraries → resolved application versions → generated symbols. Keep activation/download a distinct stage. |
| F100 | B | **Capability and evidence map** — matrix/graphic | Interface declared, source implemented, application integrated, simulation checked and hardware validated as separate dimensions. Display unknown/pending evidence explicitly. |

## Recommended first production pass

Start with these twelve figures. Together they explain the framework and one working request without requiring every detailed illustration:

1. **F01:** system boundaries and purpose.
2. **F02:** library structure.
3. **F04:** composition of a robot.
4. **F08:** component lifecycle.
5. **F09:** active service versus one workload.
6. **F16:** application-owned settings and pointer binding.
7. **F22:** request/feedback journey.
8. **F29:** reference frames.
9. **F49:** execution lifecycle.
10. **F57:** PickAt's spatial sequence.
11. **F72:** actual application wiring.
12. **F84:** what establishes stop confirmation.

Then complete the remaining A-priority figures, followed by B and selected C figures. Review possible combinations after drafting: F10/F75, F19/F77 and F44/F96 share concepts but answer different questions. Combine only if the result remains readable.

## Asset and caption conventions

- Use stable IDs in filenames, for example `figures/F029-reference-frames.svg`; retain Mermaid or drawing source alongside export where applicable.
- Keep robot/tool colors and frame-axis colors consistent across geometric figures. Label axes, frame names, units and viewpoint.
- Give diagrams a caption that states the mechanism illustrated, assumptions and relevant restrictions. Reference exact source methods in authoring notes.
- For timelines, label time direction, trigger edges, sample/receipt/terminal events and whether intervals are to scale.
- For runtime screenshots, record source/build version, simulation/hardware environment and what the capture actually demonstrates.
- Reuse/update thesis figures only after checking geometry, symbols, source revision and applicability to V2. The valid V1 demonstrator overview may remain explicitly historical.
- The existing Mermaid diagrams in chapters 01 and 07 are starting material for this plan. Figure IDs are proposed asset identifiers, not evidence that all graphics have already been produced.

Joint-point figures must distinguish six stored radians from measured radians, explicit availability, a Cartesian IK seed from a joint endpoint, and local edits from a movement request. Use the detailed descriptions in `thesis-chapter-02-image-placeholders.md`.
