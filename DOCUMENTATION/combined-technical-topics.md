# ROBITF — Combined technical topic list

Purpose: define the subjects for an up-to-date explanation of **how ROBITF works**, **what it is capable of**, and **how ROBITF_Application uses ROBITF_Library**.

This is a topic catalogue for writing the documentation, not the finished manual or a claim that every listed capability is implemented. It combines the current library documents, their archived design material, and the older thesis. Current source was inspected selectively to identify version differences and concrete application entry points; a complete implementation audit remains separate.

The V1 demonstrator setup in the thesis is valid historical project context. V2 has not yet reached that demonstrator integration. Its equipment layout and five-task process need only a short example section; the main documentation should explain the reusable framework and its capabilities.

## Focus and source interpretation

- **Primary emphasis:** architecture, mechanisms, data flow, public contracts, supported operations, parameter meaning, ownership, state and result semantics, and restrictions.
- **Application emphasis:** explain how instances, settings, dependencies, inputs, requests and cyclic calls assemble the library into a working application.
- **Supporting emphasis:** simulation, extension, library delivery and verification where they explain capabilities or how to use them correctly.
- **Brief context:** demonstrator material flow, engineering roles and historical motivation. Academic front matter, company narrative and thesis-writing mechanics do not need technical chapters.
- **Version rule:** use the thesis and `docs/Archiv` for topic discovery and rationale. Determine current symbols and behavior from library code, and current application wiring from application code. Resolve disagreements explicitly.
- **Capability rule:** distinguish a declared interface, an implemented behavior, an application integration, a simulation result and a physical validation. A proposed interface or an enum member alone does not establish a working capability.

For each substantive topic, the eventual documentation should answer: **What is it? How does it work? What can a caller do with it? What conditions and limits apply?** Use exact current symbols, a diagram where useful, and a small example when it explains the contract.

Source keys below link to the source register at the end. Topic numbers identify subjects; they do not require one chapter per subject.

## A. System architecture and common concepts

### 01. Purpose, responsibilities and system boundaries

Scope: Library and Application. Sources: T1, T2, L5, A1–A4.

- Explain ROBITF's position between PLC/application/HMI requests and physical device controllers.
- Describe manufacturer-independent operations and the controller-specific translation boundary; identify what can be reused when changing equipment.
- Separate application sequencing, middleware coordination, native motion execution and independent machine safety responsibilities.
- Explain which equipment categories the framework is intended to represent and which are currently implemented.
- Give a compact system diagram covering the application, library, controller, HMI and optional simulation endpoints.

### 02. Library structure and dependency architecture

Scope: Library. Sources: L5, L8, A5, C1.

- Explain the responsibilities and dependencies of `COMMON`, `CORE`, `FEATURES`, `DEVICES`, `ADAPTER`, `EXECUTION` and `CELL`.
- Show where types, contracts, lifecycle engines, composed behavior, equipment implementations and execution orchestration belong.
- Explain library boundaries, namespaces, project references and the reason to avoid circular dependencies.
- Distinguish PLC library projects, exported `.library` files and consuming application projects.

### 03. Component model, inheritance and composition

Scope: Library. Sources: L1, T2, T5, A3–A6.

- Explain the common component root and the device, feature, adapter and executable specializations.
- Show how inheritance supplies shared behavior while composition adds independently controlled features such as `COMM`, `MOTION`, `SAFETY`, `PM` and `JOG`.
- Distinguish structural ownership, dependency references, public exposure, cyclic ownership and execution authority.
- Explain why a device's lifecycle, a feature's lifecycle and a child's execution status remain separate.
- Describe capability interfaces and how a consumer uses a narrow contract without depending on a concrete vendor function block.

### 04. Naming, terminology and public data contracts

Scope: Library and Application. Sources: L1, T1, T2, T5, A4–A6.

- Define component, device, feature, adapter, command, operation, skill, procedure, process, request, execution, receipt and result.
- Explain function-block category prefixes, inheritance levels, interface names, DUTs, GVLs, methods and uppercase composed instances.
- Describe the common identity, status, request, result, diagnostic, motion and settings structures and their relationships.
- Explain units, enum meanings, valid/unknown flags, optional capabilities, bounded strings and array capacities as parts of the API contract.
- Include a short V1-to-V2 terminology map so that old terms such as unit, command report and task can be interpreted without treating them as exact V2 equivalents.

## B. Component runtime and configuration

### 05. Component lifecycle and transition mechanism

Scope: Library. Sources: T2, T5, L5, A2–A6.

- Explain setup, configuration, readiness, activation, active behavior, stopping, fault handling and recovery using the current lifecycle states.
- Distinguish readiness to start, an active component service and an individual workload in progress.
- Describe legal transitions, incoming requests, guard evaluation, blockers and transition results.
- Explain inherited and registered participant contributions, aggregation order, entry/exit/cyclic hooks and failure propagation.
- Show why setup, request acceptance, reset and recovery completion do not each imply that a device is operational or that an execution has started.

### 06. Cyclic execution, scheduling and feedback order

Scope: Library and Application. Sources: L2, L4, T2, T3, A6, C2.

- Explain the single cyclic owner, `ST_CycleContext`, host identity, cycle identifiers and cycle time.
- Describe the order of input acquisition, native feedback refresh, feature service, lifecycle processing, execution and status publication.
- Document the roles of `ServiceCycle`, `Cyclic` and internal child updates for each relevant block family.
- Explain rejection of invalid or repeated cycle contexts and why exposing or referencing an instance does not schedule it.
- Cover stale feedback, task boundaries and the lifetime of snapshots; identify where cross-task transport needs an explicit consistency mechanism.

### 07. Setup, identities and dependency binding

Scope: Library and Application. Sources: L2, L4, T2, T3, A6, C2.

- Explain unique nonzero component IDs, owner and cycle-owner IDs, caller IDs and the separate execution identity domain.
- Describe one-time dependency binding, interface compatibility, feature/participant registration and capacity checks.
- Explain how robot, communication, transport, tool, gripper and execution references fit together.
- Show the difference between a structurally valid binding and an operationally ready dependency.
- Cover stable instance storage, pointers and references, rebinding restrictions, Online Change and invalidation of affected execution context.

### 08. Settings architecture and execution parameter snapshots

Scope: Library and Application. Sources: L2, L6, T2, T3, A6, C2.

- Explain application-owned settings, typed library pointers and the most-derived `BindSettings()` chain.
- Describe settings inheritance and composed settings, including each feature's independent base settings.
- Separate desired settings, identity/dependency bindings, live feedback, application permissions, draft execution parameters and accepted snapshots.
- Explain which edits apply immediately, on a subsequent command, on reconnect, at standstill or during explicit reconfiguration.
- Cover defaults, validation, multi-field consistency, pointer lifetime, restart persistence and compatibility with older value-based configuration APIs.

### 09. Request, command and execution correlation

Scope: Library and Application. Sources: L3, L6, T2, T5, A1, A4, A6.

- Explain component request IDs, execution request IDs, execution IDs, native command IDs, context IDs and stop sequences, including their different types and scopes.
- Describe the sequence from invocation to acceptance, pending work, completion and retained result lookup.
- Explain idempotent exact repeats, conflicting repeated IDs, monotonic request rules, high-water marks and ID exhaustion.
- Cover bounded receipt/result histories, delayed feedback and why a historical result may belong to an earlier accepted invocation.
- Show how a caller proves that a successful terminal result belongs to its current request rather than a stale `Done` or acceptance flag.

## C. Communication and equipment abstraction

### 10. Communication lifecycle and supervision

Scope: Library. Sources: L3, L6, T2, T5, A1, A2, A6.

- Explain connection establishment, disconnection, synchronization, readiness and recovery as separate concerns.
- Describe transport health, heartbeat/watchdog supervision, freshness, timeouts and connection endpoint settings.
- Explain native control authority, dispatch permission, exclusive program control and controller readiness.
- Describe reconnect behavior and handling of commands whose acceptance or outcome became unknown.
- Explain why communication may need to remain active while motion or process execution is stopped or faulted.

### 11. Native adapter and transport contract

Scope: Library. Sources: L6, T2, T4, T6, A1, A6, C1.

- Trace a vendor-independent request through validation, native preparation, publication, acceptance and correlated feedback.
- Explain the division between common communication behavior, native adapters and protocol/driver transport blocks.
- Describe hardware hooks and native request/feedback structures using current declarations; distinguish read-only observation from actions.
- Cover native error translation, unsupported actions, sequence correlation, command cancellation and stop feedback.
- Explain the required evidence for connection, controller readiness, command completion and standstill separately.

### 12. Equipment and vendor capability catalogue

Scope: Library, with Application bindings. Sources: T1–T4, T6, L2, L5, L6, C1.

- Catalogue current devices: generic devices, motion devices, robots/manipulators, axes, cameras, tools and grippers.
- For each concrete adapter, record supported commands, required feedback, native units, transport, configuration and known restrictions.
- Cover the source implementations for UR, Mecademic, Beckhoff, XENAX and Baumer without assuming identical command support.
- Treat the thesis's Stäubli/CS9/uniVAL example as an extension case whose current availability must be established, rather than listing it automatically as a delivered V2 adapter.
- Separate existing capabilities from possible equipment extensions such as AMRs, feeders, doors, lights, force control or other kinematics.

### 13. Status, feedback quality and capability discovery

Scope: Library and Application. Sources: T2, T5, L4, L6, A1–A4, A7.

- Explain component, communication, controller, device, motion, stop and execution status and why these views are independent.
- Describe freshness, validity, age, connected/operational flags, feedback availability and unknown outcomes.
- Explain interface/capability discovery and the difference between unsupported, unavailable, not ready and rejected.
- Cover joint feedback, TCP feedback, moving/stopped evidence, native program state and I/O feedback where supplied.
- Explain how the application and HMI avoid presenting absent or stale data as a measured zero or confirmed standstill.

## D. Motion, geometry and reusable equipment features

### 14. Coordinate frames, geometry and unit conventions

Scope: Library and Application. Sources: T2, T3, T7, L2, A1, A4, C3.

- Define BRF, WRF, CRF, TRF, robot flange, active TCP and camera frames and show their transform relationships.
- Explain installation pose, custom-frame configuration, absolute target resolution and relative displacements.
- Describe PLC length/angle units, roll/pitch/yaw order, transforms, inverse/composition operations and native conversion boundaries.
- Cover UR rotation vectors, Mecademic Euler conventions and RoboDK conversion as distinct representations.
- Explain offset semantics, frame-dependent approach directions, rigid-transform validation and numerical limits, including singular orientation cases.

### 15. Motion command model and target resolution

Scope: Library. Sources: T2, T7, L2, L6, A1, A4, A8.

- Explain Cartesian linear moves, Cartesian targets reached by joint movement, explicit joint moves and supported relative moves.
- Trace named/explicit target input through snapshotting, frame resolution, validation, dispatch and completion.
- Describe command parameters, pin/value arguments for I/O and device-specific capability checks.
- Explain already-at-target and short moves, command timeouts, rejected/aborted commands and unknown outcomes.
- Distinguish moving to a named `HOME` or `SAFE` point from native homing and from a safety-rated movement.

### 16. Motion dynamics, limits and speed overrides

Scope: Library and Application. Sources: L2, L4, L6, T2, T6, C2.

- Explain velocity, acceleration, deceleration, jerk, command defaults and explicit values, including their units and actual adapter support.
- Describe the separate software motion envelope, joint bounds and native transport/controller limits.
- Explain cell/device/execution overrides, how effective values are combined and where the application must propagate them.
- Document how scaling affects velocity and other dynamics, and whether changes affect an active command or subsequent commands.
- Explain finite-value/range validation and diagnostic reporting of requested values, limits and units.

### 17. Taught joint configurations and arm posture

Scope: Library. Sources: T2, T5, T7, L6, C3.

- Explain why a Cartesian pose can correspond to different arm configurations and what taught joint angles contribute.
- Describe joint-validity flags, posture hints and the relationship between Cartesian targets and explicit joint targets.
- Explain vendor-specific posture selection, including UR near-joint guidance and Mecademic configuration handling where implemented.
- Establish current rules for posture data after offsets and frame changes; do not assume the thesis's rules still apply unchanged.
- State that endpoint posture guidance does not establish clearance or collision avoidance along the path.

### 18. Motion ownership and operational interlocks

Scope: Library and Application. Sources: T2, T5, L6, A1, A3, A6.

- Explain motion tokens/leases, caller identity, acquisition, validation, inhibit and release.
- Describe contention between jogging, direct commands, skills and other execution owners.
- Explain the relationship between a motion lease and an execution resource grant; possession of one is not a substitute for every other permission.
- Cover delegated ownership, hold requests, release after verified termination and retained reservations during recovery.
- Explain stop latches and rearming so that software cleanup cannot be mistaken for physical standstill.

### 19. Tools, TCP synchronization and gripper behavior

Scope: Library and Application. Sources: L7, L2, L6, T2–T4, C2, C3.

- Explain registered tools, configured tool references, the physically mounted tool and the active tool identity.
- Distinguish commissioning acknowledgement (`SelectTool`/reserved confirmation) from sending and completing a native TCP configuration command.
- Explain TCP validity, synchronization, pending changes and how these conditions gate motion.
- Cover `TOOL = 0` as a bare flange, zero-offset TCP confirmation and restrictions on gripper outputs without a confirmed active tool.
- Describe gripper output pin/polarity, actuation requests, completion, feedback validity and independent part-presence evidence.
- Explain physical tool-change confirmation and resource ownership without assuming a simulated exchange represents a real changer.

### 20. Point management, teaching and persistence

Scope: Library and Application. Sources: L2, L6, T2, T3, T7, C3.

- Explain point identity/name, pose, frame, taught joint data and per-device storage.
- Describe create/select/load/edit/touchup/save/delete operations, snapshots and edit ownership.
- Explain conversion of current feedback into an edited point's frame and validation before movement to a stored point.
- Cover file format/version compatibility, directories, filenames, load/save behavior, pending transactions and persistence failures.
- Distinguish live point collections, unsaved edits, saved files and imported RoboDK targets; explain when a change becomes active.

### 21. Jogging and manual motion

Scope: Library and Application. Sources: L2, L6, T2, T3, T7, C2.

- Explain available Cartesian and joint directions, step sizes, reference-frame selection and TCP alignment commands.
- Describe how a jog becomes a bounded motion command and how it acquires motion authority.
- Explain hold authorization, heartbeat/watchdog behavior, release, focus/client loss and direction changes.
- Cover parameter-application requests, custom-frame request/confirmation and correlated rejection feedback.
- Explain dynamics and transport restrictions, interruption handling and conditions for another jog after stopping.

## E. Execution and cell coordination

### 22. Executable model and execution lifecycle

Scope: Library. Sources: L5, L6, T2, T5, A4, A6, A8, C1.

- Explain the common executable abstraction and its relationship to component lifecycle and sequence state.
- Distinguish starting a component service from starting one workload, using the current public APIs.
- Describe accepted parameters, caller/context identity, execution status, outcome, failure and retained results.
- Explain execute, pause, resume, abort/stop, reset and recovery semantics and which controls a particular executable supports.
- Cover local PLC and HMI ownership and why one client cannot control an unrelated run merely by writing an execution ID.

### 23. Reusable device operations and command supervision

Scope: Library. Sources: T2, T5, L6, A6, A8, C1.

- Explain the shared mechanism for submitting a command once, tracking its identity and advancing only after a successful correlated result.
- Describe movement, named-home/safe, I/O, camera and gripper operations actually exposed by the current implementation.
- Explain how operation parameters map to command snapshots and runtime/device capability interfaces.
- Locate current operation implementations and avoid preserving obsolete class names from archived standardized-operation descriptions.
- Describe interruption of absolute versus relative or irreversible commands and why a replay needs an explicit policy.

### 24. Standard skill capabilities

Scope: Library, with Application examples. Sources: L6, T2–T4, A8, C1.

- Explain the parameters, dependencies, sequence, result and restrictions of current standard skills.
- Cover `PickAt`, `PlaceAt`, `DropAt`, `PickPlace` and `PressButton`, including approach/retreat behavior and object evidence.
- Cover `DetectColor`, correlated camera responses and supported classification/telegram formats.
- Cover `FindObjectZ` and `Unstack`, bounded sensor-guided search, detection-pose capture, standstill, retraction and measured-point storage.
- Cover `ChangeTool` and `Landmark`, including physical confirmation, measurement/frame contracts and implementation limitations.
- Include a compact skill capability table: required devices/resources, target frames, supported interruption controls and output data.

### 25. Sequences, child execution, procedures and processes

Scope: Library and Application. Sources: L5, L6, T2–T5, A4, A6, A8, C1.

- Explain command/check steps, sequence transitions, step timing, checkpoints and result propagation.
- Describe parent/child request registration, independent child execution IDs and correlated completion.
- Explain sequential and parallel procedure patterns, join/completion rules and failure/stop propagation where supported.
- Describe the responsibilities of skills, procedures and processes without forcing every level to share identical internal logic.
- Use the thesis's SlowPull composition as a small conceptual example to rewrite against current execution and delegation APIs.
- Explain retained state during pause, explicit recovery/continuation choices and invalidation of replay context.

### 26. Execution resources, reservations and delegation

Scope: Library and Application. Sources: L6, T3–T6, A6, A8, C1.

- Explain resource identity, root reservations, grants, caller/execution context and resource state.
- Describe bounded acquisition, acquisition order, conflict reporting and rollback after partial acquisition.
- Explain delegation to child executions, depth/ownership checks, revocation and release.
- Cover retained robot/gripper/workspace ownership while child work is active, unresolved or recovering.
- Explain what the current resource system coordinates and which physical or workspace constraints remain application responsibilities.

### 27. Cell management capabilities

Scope: Library and Application integration. Sources: L4, L6, A4, C1, C2.

- Explain device/process registration, required versus optional devices, capacities and registration sealing.
- Describe global mode, speed override, process selection and the single selected/active process policy.
- Explain global start, pause, continue, stop, reset and deferred mode changes, including their prerequisites.
- Describe aggregated readiness/state, operation tickets, timeouts, forwarded receipts and HMI status.
- Explain that CELL coordinates externally cycled instances; it does not become their implicit cyclic owner.
- Identify current integration boundaries: application motion evidence, effective-speed/mode propagation, direct process-start authorization and explicit recovery.

## F. Application assembly and use

### 28. Application structure and library consumption

Scope: Application. Sources: T3, T7, L2, L5, C2.

- Explain the application solution, `RUNTIME` project, PLC task, `MAIN`, `GVL_SETTINGS`, `GVL_RUNTIME` and runtime status structures.
- Show where the application declares long-lived robot, tool/gripper and skill instances and where it resolves library namespaces/versions.
- Describe application-owned settings, live inputs, local command edges and exported status/mailboxes.
- Explain the current UR/gripper/`PickAt` example as the V2 application baseline.
- Distinguish reusable library mechanisms from equipment-specific application choices.

### 29. Initialization, startup and normal cyclic operation

Scope: Application, using Library contracts. Sources: L2, T3, T7, C2.

- Walk through settings assignment, dependency binding, setup/configuration submission and asynchronous result monitoring.
- Explain connection, communication start, individual feature start, tool confirmation, robot start and skill-service start in dependency order.
- Describe native power/brake/controller requests and the difference between an edge-triggered request and a persistent desired state.
- Show the application scan order and how fresh feedback reaches permission checks before new execution is submitted.
- Explain initialization failure, pending lifecycle tracking and deliberate lifecycle rearming after recovery.

### 30. Application inputs, feedback and operation permission

Scope: Application. Sources: T2, T3, T6, L2, L7, C2.

- Explain which physical/simulated inputs the application must supply: stop indications, input validity, gripper state, actuator standstill and object evidence.
- Trace machine permission, tool permission and execution permission through transport, safety feature, gripper and skill.
- Explain commissioned assertions such as physical-tool or native-TCP confirmation and distinguish them from measured feedback.
- Identify example constants/defaults and which values require real I/O mapping or independent commissioning evidence.
- Explain permission loss during a run, resulting stop/hold behavior and conditions for accepting later work.

### 31. Requesting and observing work from application code

Scope: Application. Sources: L6, T3, T7, C2.

- Show how to prepare parameters and submit a local execution request with a fresh ID and caller identity.
- Explain acceptance, current execution status, sequence status and final result as separate observations.
- Trace a request through application, skill, robot/gripper, adapter and native feedback.
- Describe local versus HMI execution ownership, controls targeted at the active run and priority between competing control intents.
- Explain pause approval, explicit resume, abort/stop, permit-loss handling and correlated diagnostics in the current example.

### 32. Recipes and demonstrator context — brief example

Scope: Application context. Sources: T1, T3, T7.

- Summarize the valid V1 setup: UR Alpha, Mecademic Charlie, Beckhoff Delta, XENAX Foxtrott and the Baumer camera interface.
- Use the stock-to-pallet flow to illustrate how reusable operations and skills support application-level coordination.
- Explain recipe drafts versus active snapshots, workpiece-state reconciliation, task eligibility, resource needs and counting completion once.
- Mention the five-task scheduler/handovers as V1 application design; explain their relationship to V2 procedures/processes/resources only after checking the intended migration.
- Keep detailed equipment narratives, full task listings and a complete demonstrator rebuild outside the main explanation. V2 demonstrator integration is pending.

## G. Diagnostics, interruption and operator interfaces

### 33. Runtime messages and retained diagnostics

Scope: Library and Application. Sources: L3, L6, T2, T5, A1, A6.

- Explain runtime EventLogger messages versus retained identifiable diagnostic conditions.
- Describe `Trace`, `Info`, `Warning`, `Error`, explicit tags, source/group selection and trace enable.
- Explain diagnostic IDs, native/cause identity, severity, activation, deduplication, recurrence, resolution and acknowledgement.
- Cover registry capacity/overflow, instance IDs, timestamps, retained snapshots and EventLogger publication failures.
- Explain which reporting calls affect lifecycle fault processing and why logging, acknowledgement and physical recovery remain separate actions.

### 34. Rejection causes and diagnostic propagation

Scope: Library and Application. Sources: L6, L3, C2.

- Explain synchronous `stDiagnostic`/`stError` outputs, receipts, command/request results and execution failures.
- Describe first-failed-precondition ordering, preservation of child causes and separate rollback/release failures.
- Trace a native rejection through communication, motion, jog/skill and application/HMI status.
- Explain repeated-ID invocation diagnostics, correlation fields and why an old stored result cannot explain every newly rejected attempt.
- Describe stable code catalogues, API matrix and branch inventory as documentation aids; state the limits of static coverage evidence.

### 35. Stopping, holding, pausing and cancellation

Scope: Library and Application. Sources: T2, T4–T6, L4, L6, A1–A3, A6.

- Distinguish stopping a sequence, cancelling a command, stopping native program execution and stopping physical motion.
- Explain software stop/hold, pause, abort and global stop propagation, including request priorities.
- Describe stop sequence correlation, native acceptance/progress, fresh motion evidence and verified standstill.
- Cover stop rejection, lost communication, timeout, retained ownership and unknown outcomes.
- Explain expected lifecycle interruption codes without treating a code alone as evidence of standstill.
- State the boundary between standard-control stop requests and independently implemented emergency/protective/safety-rated functions; verify normative references separately when writing that material.

### 36. Recovery, reset and authorized continuation

Scope: Library and Application. Sources: L3, L4, L6, T2, T4–T6, A1–A3, A6, A8.

- Separate diagnostic acknowledgement, communication reset, controller fault reset, component Reset/Recover and process reconciliation.
- Explain recovery policy, automatic attempt limits/delays, manual intervention and native error plans.
- Describe the retained interrupted execution, command snapshot, checkpoint and unresolved work that constrain continuation.
- Explain when the same attempt can resume, when a new absolute movement needs approval and when a new execution is required.
- Cover relative-command replay hazards, irreversible actions, gripper/part state and release/reacquisition of resources.
- Explain why recovery, lifecycle rearm and a new production start are distinct operations.

### 37. HMI and external-client contracts

Scope: Library interfaces and Application integration. Sources: L3–L6, T2–T4, T7, A7, C2.

- Explain read-only status snapshots, typed parameter editors and authorized command mailboxes.
- Describe request IDs, payload/target identity, caller permissions, response correlation and executable ownership.
- Explain diagnostic acknowledgement with component/instance/revision/session matching.
- Cover ADS/OPC UA symbol export, type/schema changes, bounded strings, client reconnect and cached-symbol regeneration.
- Describe stale/unknown status, unsupported controls, selection changes and jog heartbeat/release behavior.
- Define the contract a future SCADA client would use without implying a live SCADA integration is delivered.
- Keep TwinCAT HMI and archived native PLC VIS designs distinct. Cover external HMI implementation only as needed to explain the Library/Application interface.

## H. Simulation, extension and capability reference

### 38. Simulation architecture and supported behavior

Scope: Supporting Library/Application understanding. Sources: T7, C3.

- Explain TwinCAT, Python and RoboDK roles, endpoint configuration and separation from physical equipment instances.
- Describe the UR Dashboard/URScript/RTDE path and Mecademic ADS bridge and the command/status correlation they emulate.
- Catalogue modeled moves, I/O, TCP changes, gripper attachment, sensor inputs and startup behavior.
- Explain simulator timing, feedback sampling, reconnect behavior and interactions with PLC freshness/timeout checks.
- State controller/protocol fidelity limits and which physical, safety, sensing, dynamics or equipment behaviors are outside the model.
- Reconcile legacy simulator symbol paths with the current application before presenting runnable examples.

### 39. Point, tool and frame exchange with RoboDK

Scope: Supporting Library/Application data flow. Sources: T2, T7, C3.

- Explain point import, preview and export, managed identities, backups and explicit PLC reload.
- Describe supported point/frame types and unit/orientation compatibility, including old saved-record limitations.
- Explain read-only frame mirroring, station alignment, installation transforms and stale frame data.
- Describe tool-file/ADS synchronization versus native TCP ownership and when changes require explicit confirmation.
- Show which tool changes affect a file, a RoboDK item, the PLC collection or an active controller TCP.

### 40. Extension mechanisms and reusable integration patterns

Scope: Library and Application. Sources: L1–L3, L6, T4, T6, T8, A5, A6.

- Explain how to add a device/feature, a controller adapter and a skill/procedure using existing contracts.
- Describe mandatory inherited/participant behavior, lifecycle hooks, settings binding, capability interfaces and cyclic ownership.
- Explain native command/feedback translation, completion/stop evidence and explicit rejection of unsupported operations for a new adapter.
- Describe parameter snapshots, child execution, resource delegation, diagnostics and interruption behavior for a new skill.
- Use Stäubli and SlowPull as compact legacy extension examples to be rewritten against V2, rather than copied as current APIs.
- Explain what application bindings and HMI parameters change when extending functionality; update implementation checklists to current symbols.

### 41. Building and consuming the library

Scope: Library and Application. Sources: L8, L5, T3, T4, C1, C2.

- Explain source projects, dependency build order, export/install and application library resolution.
- Describe version selection, compatible COMMON/interface types, EventLogger catalog integration and source/binary differences.
- Explain the update script's planning/export/install options and the difference between library generation and PLC activation/download.
- Cover migration of application calls, ADS layouts and HMI schemas when interfaces or DUTs change.
- Keep environment-specific deployment instructions concise and subordinate to the explanation of how the pieces are connected.

### 42. Capability limits, evidence and future directions

Scope: Library and Application. Sources: L2–L7, T1, T5–T8, C1–C3.

- Maintain a capability table that separates interface availability, implementation, application integration, simulation evidence and hardware validation.
- Explain known limits: resource/history capacities, finite ID ranges, supported frames, dynamics, kinematics and adapter-specific restrictions.
- Relate requirement categories to actual capabilities without carrying over the thesis's old completion verdicts as current facts.
- Describe focused verification scenarios: stale IDs, competing callers, zero-distance moves, invalid units, partial resource failure, interrupted feedback, stop timeout and recovery.
- Keep proposed features separate: broader equipment, trajectory blending, force operations, richer native program control and perception-driven execution.
- Explain camera-derived targets, calibration, measurement freshness and validated motion admission as the technical bridge to future physical-AI approaches; do not present autonomous approach planning as a current capability.

## What should change when integrating the old material

| Older material | Treatment in the updated documentation |
| --- | --- |
| V1 demonstrator equipment and material flow | Retain as correct V1 context. Keep the explanation short and label V2 integration as pending. |
| `FB_0_Base`, `FB_1_UNIT`, old `Skill_*` names and owner skill slots | Explain the concepts using current component/device/executable names and actual ownership/cycle contracts. Include only a small terminology map. |
| Owner-driven skill calls and `CYCLIC_*` action chaining | Rewrite examples around the actual V2 cycle owners and entry points. Do not transplant V1 scheduling assumptions. |
| Old Messenger events/conditions/interlocks API | Rewrite with current runtime message and retained diagnostic APIs, including correlated acknowledgement. |
| Pointer command reports and generic `Busy/Done/Error` examples | Rewrite with current requests, receipts, execution/command results and matching identities. |
| Old value-based settings and inherited copy operations | Explain application-owned pointer settings and accepted parameter snapshots; identify remaining compatibility paths. |
| Thesis discussion proposes common execution, features and lifecycle improvements | Reassess each proposal against V2. Explain delivered mechanisms as current architecture and retain only unresolved items as future work. |
| Archived standardized-skill/runtime class names | Use them to recover intended behavior, then locate current classes/interfaces before writing API examples. |
| December 17 CELL guide says project metadata is still missing | The current library tree contains `CELL.plcproj`; reassess the guide's integration status. The inspected application does not reference CELL. |
| Older CELL control examples | Include December 19 operation tickets, correlated results and operation timeout semantics where current code confirms them. |
| Older rejection and HMI examples | Include synchronous diagnostic outputs, fresh request IDs, ID exhaustion and current status fields. |
| Older TCP/tool activation descriptions | Distinguish physical/commissioned acknowledgement from correlated native TCP commands; include the bare-flange case. |
| Stäubli/uniVAL and SlowPull examples | Preserve as extension rationale. Check availability and rewrite against current V2 interfaces before presenting them as executable examples. |
| Simulation documentation still names V1 instances/symbols | Preserve the bridge and geometry concepts, then verify symbol routing and applicability to the current application. |
| Old findings, test totals, screenshots and requirement assessments | Keep their version/provenance. Reproduce or replace the evidence before claiming present behavior or validation. |
| Academic introduction, company history, AI-chat workflow and document build details | Omit from the main technical account. Retain only useful context and optional contributor guidance. |

## Suggested documentation arrangement

The topics can be organized into four connected documents or parts:

1. **How ROBITF works:** topics 01–11, 13–14, 18, 22, 25–27 and 33–36 explain architecture, state, ownership and data flow.
2. **What ROBITF can do:** topics 12, 15–17, 19–21, 23–24, 27 and 42 provide capability tables and their conditions/limits.
3. **How the application uses ROBITF:** topics 28–31, with short context from 32 and interface details from 37. Cross-reference the library explanations instead of repeating them.
4. **Supporting reference:** topics 38–41, exact interfaces/types and concise migration notes.

For the first writing pass, establish the architecture and capability tables, then explain one current UR/gripper/`PickAt` request end to end. Expand the mechanisms referenced by that example. The complete V1 demonstrator should not determine the chapter structure.

## Source register

Links are relative to this output directory. Source documents remain unchanged.

### Current library documents

| Key | Sources and extracted contribution |
| --- | --- |
| L1 | [Naming convention](../../ROBITF_Library/docs/2026-12-17-naming-convention.md): categories, inheritance depth and instance/API naming. |
| L2 | [Settings architecture](../../ROBITF_Library/docs/2026-12-17-settings-architecture.md): ownership, binding, live changes, snapshots and application setup. |
| L3 | [Diagnostics and Messenger](../../ROBITF_Library/docs/2026-12-17-diagnostics-and-messenger.md): runtime messages, retained diagnostics, EventLogger and acknowledgement. |
| L4 | [Cell management](../../ROBITF_Library/docs/2026-12-17-cell-management.md): registration, mode/speed, global control and application/HMI boundaries. |
| L5 | [V2 manual outline](../../ROBITF_Library/docs/2026-12-17-v2-manual-outline.md): baseline coverage, source precedence and distinction between implementation/integration/validation. |
| L6 | [Rejection diagnostics](../../ROBITF_Library/docs/2026-12-19-rejection-diagnostics.md), [changed files](../../ROBITF_Library/docs/diagnostic-changed-files.md), [API matrix](../../ROBITF_Library/docs/diagnostic-api-matrix.csv), [branch inventory](../../ROBITF_Library/docs/diagnostic-branch-inventory.csv), [review manifest](../../ROBITF_Library/docs/diagnostic-review.json), [receipt codes](../../ROBITF_Library/docs/diagnostic-receipt-codes.json), [execution codes](../../ROBITF_Library/docs/diagnostic-execution-codes.json), [admission codes](../../ROBITF_Library/docs/diagnostic-admission-codes.json): causes, correlation, interface changes and static evidence limits. |
| L7 | [Motion without a mounted tool](../../ROBITF_Library/docs/2026-12-19-tool-free-motion.md): flange/TCP confirmation, motion admission and application configuration. |
| L8 | [Library update](../../ROBITF_Library/docs/library-update.md): project discovery, dependency order, version/export/install behavior. |

### Archived library material

| Key | Sources and extracted contribution |
| --- | --- |
| A1 | [01 Stopping methods](../../ROBITF_Library/docs/Archiv/01-robot-stopping-methods.md), [02 Emergency-stop recovery](../../ROBITF_Library/docs/Archiv/02-emergency-stop-recovery.md), [03 Safety standards](../../ROBITF_Library/docs/Archiv/03-robot-safety-standards.md), [05 Error handling](../../ROBITF_Library/docs/Archiv/05-controller-error-handling-and-recovery.md), [06 Middleware](../../ROBITF_Library/docs/Archiv/06-scada-plc-robot-middleware.md): system boundaries, command uncertainty, errors, stopping and recovery. |
| A2 | [07 Middleware state machine](../../ROBITF_Library/docs/Archiv/07-robot-middleware-state-machine.md), [09 Generic component state machine](../../ROBITF_Library/docs/Archiv/09-generic-component-state-machine.md): lifecycle and independent supporting states. |
| A3 | [10 Inheritance and features](../../ROBITF_Library/docs/Archiv/10-function-block-inheritance-and-features.md), [11 Component categories](../../ROBITF_Library/docs/Archiv/11-industrial-component-categories.md): guards, hooks, composition and capabilities. |
| A4 | [12 Component/skill composition](../../ROBITF_Library/docs/Archiv/12-component-skill-composition-and-scada.md), [13 Executable terminology](../../ROBITF_Library/docs/Archiv/13-executable-terminology.md): ownership, external access and execution levels. |
| A5 | [14 Project structure](../../ROBITF_Library/docs/Archiv/14-project-structure.md): library placement and dependency rationale. |
| A6 | [15 Skill and feature interfaces](../../ROBITF_Library/docs/Archiv/15-skill-and-feature-interfaces.md): proposed setup/check/guard/sequence/resource contracts to reconcile against current implementations. |
| A7 | [VIS design](../../ROBITF_Library/docs/Archiv/VIS-Design-Standard.md), [state overview](../../ROBITF_Library/docs/Archiv/vis/Batch01-StateOverview.md), [snapshot adapters](../../ROBITF_Library/docs/Archiv/vis/DeviceFeatureAdapters.md), [VIS manager](../../ROBITF_Library/docs/Archiv/vis/VisManager.md): optional native VIS, snapshot validity and host publication. |
| A8 | [16 Standardized skills](../../ROBITF_Library/docs/Archiv/16-standardized-skills.md), [17 Execution migration](../../ROBITF_Library/docs/Archiv/17-execution-migration.md): skill/operation behavior, interruption, search and migration issues. |

The [archive index](../../ROBITF_Library/docs/Archiv/README.md) and [04 reference request](../../ROBITF_Library/docs/Archiv/04-markdown-reference-request.md) provide provenance. [08 communication question](../../ROBITF_Library/docs/Archiv/08-communication-function-block-question.md) is an unanswered source question; its subject is covered by topics 10–11, not treated as an implementation specification.

### Older thesis

| Key | Sources and extracted contribution |
| --- | --- |
| T1 | [Introduction](../../Masterproject2/00_Documentation/thesis/content/01_introduction.tex), [terminology](../../Masterproject2/00_Documentation/thesis/content/terminology.tex): aims, requirements, equipment and scope. |
| T2 | [Architecture source directory](../../Masterproject2/00_Documentation/thesis/content/02_architecture/): inheritance, communication, skills, lifecycle, motion ownership, command execution, features, diagnostics/safety and geometry. Includes `09_geometry_conventions.tex`, which is included through the features source. |
| T3 | [Application source directory](../../Masterproject2/00_Documentation/thesis/content/03_application_development/): setup, calls/results, points/tools, HMI, recipes, five-task coordination and engineering interfaces. |
| T4 | [Extension source directory](../../Masterproject2/00_Documentation/thesis/content/05_extending/): Stäubli robot/adapter/application/HMI integration and SlowPull composition. |
| T5 | [Discussion source directory](../../Masterproject2/00_Documentation/thesis/content/06_discussion/): recovery, reusable command supervision, communication features, lifecycle, composition, generalized components, common execution contracts and perception-driven targets. Also consider the three source sections commented out in the chapter wrapper; their concepts remain useful topic inputs. |
| T6 | [Implementation checklist appendix](../../Masterproject2/00_Documentation/thesis/content/appendix_implementation_checklists.tex), [skill checklist](../../Masterproject2/00_Documentation/thesis/files/KI_Tutorials/New_Skill_Implementation_Checklist.md), [manipulator/COMM checklist](../../Masterproject2/00_Documentation/thesis/files/KI_Tutorials/New_Manipulator_And_COMM_Implementation_Checklist.md): extension contracts, failure cases and acceptance questions. Historical defect findings require current-source rechecking. |
| T7 | [Application reference](../../Masterproject2/00_Documentation/thesis/content/appendix_application_reference.tex), [simulation chapter](../../Masterproject2/00_Documentation/thesis/content/04_simulation.tex), [simulation reference](../../Masterproject2/00_Documentation/thesis/content/appendix_simulation_reference.tex): request tracing, frames, tools, bridge configuration and data exchange. |
| T8 | [Conclusions](../../Masterproject2/00_Documentation/thesis/content/07_conclusion.tex), [AI development appendix](../../Masterproject2/00_Documentation/thesis/content/appendix_ai_development.tex): evidence boundaries, regression scenarios, extension-review context and unresolved capabilities. |

The thesis [README](../../Masterproject2/00_Documentation/thesis/README.md) and [main document](../../Masterproject2/00_Documentation/thesis/robotinterface.tex) establish its structure. Figures and bibliography are supporting material to revisit when writing individual explanations; `_build` outputs are not an independent current implementation source.

### Selective current-source checks

| Key | Entry points and purpose |
| --- | --- |
| C1 | [Library projects](<../../ROBITF_Library/TwinCAT Project1/>), especially [EXECUTION](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/>) and [CELL project](<../../ROBITF_Library/TwinCAT Project1/CELL/CELL.plcproj>): identify current project/class availability and differences from older design documents. |
| C2 | [MAIN](<../Application Project1/RUNTIME/POUs/MAIN.TcPOU>), [settings](<../Application Project1/RUNTIME/GVLs/GVL_SETTINGS.TcGVL>), [runtime inputs/status](<../Application Project1/RUNTIME/GVLs/GVL_RUNTIME.TcGVL>), [task](<../Application Project1/RUNTIME/PlcTask.TcTTO>), [project references](<../Application Project1/RUNTIME/RUNTIME.plcproj>): current UR/gripper/PickAt assembly, cycle order, lifecycle tracking and client ownership. |
| C3 | [Simulation sources and guides](../../ROBITF_Library/Simulation/UR_RoboDK/): available bridge, frame, point and tool exchange material; some guide symbols still describe V1. |

## Coverage and writing boundaries

- All current `docs` subject areas are represented, including the later rejection-diagnostics and tool-free-motion additions.
- All substantive thesis chapter families and technical appendices contribute topics. Historical text is being integrated by subject, not copied into a new thesis structure.
- Detailed HMI styling, a complete HMI repository manual and native VIS implementation are outside the primary Library/Application documentation scope. Their public interfaces and operational effects remain included.
- The topic list adds no implementation and establishes no new build, simulator or physical test results. Exact API examples and capability verdicts must be checked against the source revision used for writing.
