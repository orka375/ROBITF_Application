# Chapter 2 — Image briefs and placeholders for sections 2.1–2.13

Sections 2.1–2.13 retain 58 C2 figure positions. Following the ROBITF_APP recheck, 54 use embedded images and four application diagrams use updated placeholders. Their old assets remain on disk; the new briefs at the end of this file replace the earlier descriptions for C2-39, C2-41, C2-42 and C2-43. This file preserves the production briefs. Descriptions belong here rather than inside the thesis text.

Use the demonstrator as equipment context and the library's names and behavior for code explanations. The Alpha/gripper/PickAt drawings are deliberately small examples, not a claim that the full application setup is finished. The rest of the demonstrator does not need to appear in every picture.

## Visual style

- Favor clear diagrams and spatial sketches over screenshots of code. A TwinCAT reader should understand the main point before reading the caption.
- Use the same colors for Application, Skill, Device, Feature and Controller across figures. Add a small legend when different arrow types are necessary.
- Keep labels short and in English. Include actual instance names only where they help connect the picture to a listing.
- Distinguish a request arrow from feedback. Distinguish a settings-address connection from a copied value.
- Use realistic equipment silhouettes where they help; avoid decorative backgrounds and unnecessary hardware detail.
- Retain editable sources and export vector images. Proposed asset names below are production targets; already inserted images may use another format. The four updated placeholder boxes need no external image files.
- Numbers in request examples are explanatory values, not recorded measurements.

## Overview

| Image | Section | Placeholder label | Related general figure-plan item |
| --- | --- | --- | --- |
| C2-01 System overview | 2.1 opening | `fig:architecture_system_overview` | F01 / F22 |
| C2-02 Alpha and its features | 2.1 Components | `fig:architecture_robot_features` | F04 |
| C2-03 One robot, three connections | 2.1 Connecting the blocks | `fig:architecture_robot_connections` | F06 |
| C2-04 Component states | 2.2 Being ready | `fig:architecture_component_states` | F08 |
| C2-05 Active skill and individual pickups | 2.2 Being ready | `fig:architecture_skill_activity` | F09 |
| C2-06 One PLC cycle | 2.2 Calling blocks | `fig:architecture_cycle_order` | F10 / F75 |
| C2-07 Settings and blocks | 2.3 Settings | `fig:architecture_settings_connections` | F16 |
| C2-08 Editing parameters during a pickup | 2.3 Parameters | `fig:architecture_parameter_snapshot` | F17 |
| C2-09 Following one pickup by its IDs | 2.3 Request IDs | `fig:architecture_request_ids` | F19 |
| C2-10 Request, acceptance and completion | 2.3 Acceptance | `fig:architecture_request_completion` | F20 |
| C2-11 A movement request and its feedback | 2.4 Request and feedback | `fig:architecture_command_feedback` | F22 |
| C2-12 The three UR communication paths | 2.4 UR connection | `fig:architecture_ur_channels` | F23 |
| C2-13 Connected, ready and moving | 2.4 Feedback | `fig:architecture_feedback_states` | F25 / F26 |
| C2-14 Reference frames around Alpha | 2.5 Frames | `fig:architecture_motion_frames` | F29 |
| C2-15 The same offset in base and tool axes | 2.5 Frames | `fig:architecture_relative_frames` | F31 |
| C2-16 Different ways to reach a target | 2.5 Movement forms | `fig:architecture_movement_forms` | F33 |
| C2-17 A requested speed and its limits | 2.5 Limits | `fig:architecture_motion_limits` | F37 / F38 |
| C2-18 Picking and jogging share one robot | 2.5 Movement access | `fig:architecture_motion_access` | F39 |
| C2-19 A tool and its TCP | 2.6 Tool selection | `fig:architecture_tool_tcp` | F40 / F41 / F42 |
| C2-20 Closed gripper or successful pickup? | 2.6 Gripper feedback | `fig:architecture_gripper_object` | F43 |
| C2-21 Teaching, editing and saving a point | 2.6 PointManager | `fig:architecture_point_workflow` | F44 |
| C2-22 A jog request over time | 2.6 Jogging | `fig:architecture_jog_timing` | F46 |
| C2-23 Reserve and confirm a pallet position | 2.6 Pallets | `fig:architecture_pallet_positions` | F48 |
| C2-24 One task from request to result | 2.7 Starting a task | `fig:architecture_execution_task` | F49 / F50 |
| C2-25 Send once and wait | 2.7 Steps | `fig:architecture_sequence_wait` | F51 |
| C2-26 Robot and gripper reserved | 2.7 Resources | `fig:architecture_execution_resources` | F54 / F55 |
| C2-27 Tasks in sequence or together | 2.7 Procedures | `fig:architecture_sequence_patterns` | F53 |
| C2-28 The PickAt path | 2.8 PickAt | `fig:architecture_pickat_path` | F57 / F58 |
| C2-29 PickPlace and middle point | 2.8 Handling | `fig:architecture_pickplace_path` | F61 |
| C2-30 Press, wait and retract | 2.8 Process signals | `fig:architecture_pressbutton_signals` | F62 |
| C2-31 Bounded search | 2.8 Search | `fig:architecture_search_sequence` | F63 |
| C2-32 Camera measurement and result | 2.8 Camera | `fig:architecture_color_measurement` | F64 |
| C2-33 Tool-change handshake | 2.8 Tool exchange | `fig:architecture_changetool_sequence` | F65 |
| C2-34 Application and CELL | 2.9 Connections | `fig:architecture_cell_connections` | F67 |
| C2-35 Mode, selection and Start | 2.9 Selection | `fig:architecture_cell_selection` | F68 |
| C2-36 Cell Start to process run | 2.9 Start | `fig:architecture_cell_start` | F68 / F20 |
| C2-37 Stop before mode change | 2.9 Stop and mode | `fig:architecture_cell_stop_mode` | F69 / F84 |
| C2-38 Lowest speed setting | 2.9 Speed | `fig:architecture_cell_speed` | F70 |
| C2-39 Small pickup application | 2.10 Connections | `fig:architecture_application_connections` | F72 |
| C2-40 Preparing the blocks | 2.10 Startup | `fig:architecture_application_startup` | F74 |
| C2-41 One MAIN cycle | 2.10 Scan order | `fig:architecture_application_cycle` | F75 |
| C2-42 Pickup permission | 2.10 Inputs | `fig:architecture_application_permission` | F76 |
| C2-43 Pickup request to result | 2.10 Request | `fig:architecture_application_pick_trace` | F77 |
| C2-44 Messages and conditions | 2.11 Messages | `fig:architecture_diagnostic_paths` | F80 |
| C2-45 Original failure | 2.11 Rejections | `fig:architecture_diagnostic_cause` | F82 |
| C2-46 Stop confirmation | 2.11 Stopping | `fig:architecture_stop_confirmation` | F84 |
| C2-47 Recovery decisions | 2.11 Recovery | `fig:architecture_recovery_decisions` | F86 |
| C2-48 Relative-move replay | 2.11 Continuation | `fig:architecture_relative_replay` | F87 |
| C2-49 HMI data directions | 2.12 Data | `fig:architecture_hmi_data` | F88 / F91 |
| C2-50 Screen request and answer | 2.12 Mailboxes | `fig:architecture_hmi_request` | F89 |
| C2-51 Jog hold and heartbeat | 2.12 Jog | `fig:architecture_hmi_jog_hold` | F46 / F88 |
| C2-52 Diagnostic acknowledgement | 2.12 Diagnostics | `fig:architecture_hmi_acknowledgement` | F90 |
| C2-53 Current and unknown status | 2.12 Overview | `fig:architecture_hmi_overview` | F92 |
| C2-54 Simulated controller paths | 2.13 Simulation | `fig:architecture_simulation_paths` | F94 / F95 |
| C2-55 Point exchange and load | 2.13 Exchange | `fig:architecture_simulation_point_exchange` | F96 |
| C2-56 Extension points | 2.13 Extension | `fig:architecture_extension_points` | F97 / F98 |
| C2-57 Library delivery | 2.13 Libraries | `fig:architecture_library_delivery` | F99 / F93 |
| C2-58 Checking a capability | 2.13 Checks | `fig:architecture_capability_checks` | F100 |

## C2-01 — System overview

**Question:** How does the PLC's request become a robot action, and how does the result return?

Draw a left-to-right chain: Application → PickAt → Robot → Communication/adapter → Robot controller → Physical movement. Below it, show feedback returning towards the skill/application. Add the gripper as a second action requested during the pickup. Label the application “When to pick”, the skill “Approach, grip, withdraw”, the robot “Movement and tool commands”, and the controller “Carry out movement”.

Keep communication/transport detail grouped at this introductory level. A small robot/gripper silhouette makes the physical end clear. Do not draw the standard PLC as a safety controller.

**Takeaway:** The application requests a task; each part has a smaller job within it.

**Proposed file:** `chapter02-01-system-overview.svg`.

## C2-02 — Alpha and its features

**Question:** What does a robot block contain besides movement commands?

Draw a large `UR_ALPHA` rectangle containing `MOTION`, `PM`, `JOG`, `SAFETY`, `UR_COMM` and `UR_TRANSPORT`. Give each a short plain-English purpose: Movement access, Named points, Manual movement, Input checks, Command exchange, Connection. Use a small robot silhouette next to the block.

Place GRIPPER outside the robot rectangle and connect it as a tool. Place PICK outside as the task that uses the robot. The figure shows containment and connections; it is not a class-inheritance tree or an order-of-calls diagram.

**Takeaway:** Supporting functions have their own jobs and can report their own problems.

**Proposed file:** `chapter02-02-alpha-features.svg`.

## C2-03 — One robot, three connections

**Question:** Why do three assignments all refer to UR_ALPHA?

Put PICK on the left and one UR_ALPHA block on the right. Connect three labeled lines: ROBOT / Request movement, ROBOT_RESOURCE / Reserve robot, ROBOT_FEEDBACK / Read feedback. Show only one robot on the right. Align the labels visually with the three-line listing.

Do not imply that assigning a line starts motion or creates another robot. Reserve more detailed reservation/permission behavior for later sections.

**Takeaway:** The skill uses the same robot in three different ways.

**Proposed file:** `chapter02-03-robot-connections.svg`.

## C2-04 — Component states

**Question:** What happens between setup, readiness, operation and recovery?

Use a spacious state diagram. Show the normal path from UNAVAILABLE through INITIALIZING and NOT_READY to READY, then STARTING and EXECUTING. Label the start request and the checks needed to progress. Show a separate stop branch through STOPPING to STOPPED, and a fault branch to FAULTED.

From STOPPED/FAULTED, show Reset → RECOVERY_REQUIRED, Recover → RECOVERING, and successful recovery/stop checks → NOT_READY. Keep individual pickup states out of this picture. It represents the base component path, not every specialized transition. Verify arrows against `FB_0_Component` and the state machine before final drawing.

**Takeaway:** Start, Stop, Reset and Recover have separate purposes.

**Proposed file:** `chapter02-04-component-states.svg`.

## C2-05 — Active skill and individual pickups

**Question:** How can PICK be EXECUTING while no pickup is running?

Use two aligned horizontal timelines. Top: component startup, a long EXECUTING band, then stop. Bottom: Waiting → Pickup A → Waiting → Pickup B → Waiting. Place “Component active” on the top band and “One requested task” above each pickup. Add clear accepted/finished markers.

Do not use a robot-moving icon throughout the top EXECUTING band. Keep this diagram simple; the exact execution-state machine belongs later.

**Takeaway:** An active skill can wait between tasks.

**Proposed file:** `chapter02-05-active-skill-and-pickups.svg`.

## C2-06 — One PLC cycle

**Question:** In what order should the example update its blocks and make decisions?

Draw a loop with five main steps: Read application inputs → Update Alpha → Update gripper → Check pickup permission and requests → Update PICK and publish status. An inset under Alpha shows Transport → Communication → Device/features.

Add a note that the calls repeat each PLC cycle and a movement can take many cycles. Explain visually that a command can be sent in one cycle and confirmed later. Group smaller lifecycle/diagnostic helper calls rather than pretending this is a complete line-by-line MAIN listing. It is a simplified explanation, not the final cell-wide scheduling diagram.

**Takeaway:** The skill uses feedback refreshed by the equipment calls, then continues on later cycles.

**Proposed file:** `chapter02-06-plc-cycle.svg`.

## C2-07 — Settings and the blocks that use them

**Question:** What do the three ADR assignments connect?

On the left, draw GVL_SETTINGS containing SET_UR_ALPHA, SET_GRIPPER and SET_PICK. On the right, draw UR_ALPHA, GRIPPER and PICK. Address arrows connect each block's settings input to the matching record. Add one brief legend: “ADR: address of the settings variable”.

Expand SET_UR_ALPHA enough to show COMM, MOTION, PM, JOG and SAFETY. Show the internal BindSettings connections to their features, grouped more lightly than the three application assignments. COMM is shared by the UR communication and transport settings inputs. Do not draw additional independent copies of the records. If needed, use two panels rather than squeezing every field into one image.

**Takeaway:** The application stores settings once and the blocks read the relevant records.

**Proposed file:** `chapter02-07-settings-connections.svg`.

## C2-08 — Editing parameters during a pickup

**Question:** Does editing approach distance change a pickup already in progress?

Draw a timeline with an editable-parameters row and an active-task row. At task acceptance, copy the 50 mm approach value into Pickup A. During Pickup A, change the editable value to 30 mm. Pickup A retains 50 mm; Pickup B takes 30 mm when accepted.

Add a separate live-permission row below both: permission/sensor signals continue to be checked while the task runs. Use a small motion sketch to show what approach distance means. Label distances as explanatory example values.

**Takeaway:** Parameters are saved for the task, while live inputs continue to matter.

**Proposed file:** `chapter02-08-parameter-editing.svg`.

## C2-09 — Following one pickup by its IDs

**Question:** How can the application tell which task a result belongs to?

Draw Application → PICK → Robot, with request 42 to PICK, execution 7 returned by PICK, and a separately identified robot movement underneath. Show a result explicitly marked execution 7. Place an old execution-6 result to the side, with a line showing it does not complete execution 7.

Use words such as “New request”, “Accepted task” and “Matching result” before the field names. Avoid the root-context calculation, integer widths and storage internals here. A small optional note can explain that related steps also share a context ID.

**Takeaway:** A successful result is useful only when it belongs to the requested task.

**Proposed file:** `chapter02-09-request-ids.svg`.

## C2-10 — Request, acceptance and completion

**Question:** What does a successful StartExecution return actually mean?

Use three lanes: Application, PickAt, Robot/gripper. Show Request → Accepted receipt → Equipment checks and actions → Final result. Make the movement interval visibly longer than the request/receipt exchange.

After acceptance, add one alternative branch: the expected object signal does not arrive, so the task reports failure rather than success. Show the application waiting for the final matching result before continuing. A tick mark on “Accepted” must not also mean “Part held”.

**Takeaway:** Acceptance starts the work; only the final result tells whether the pickup succeeded.

**Proposed file:** `chapter02-10-request-to-result.svg`.

## C2-11 — A movement request and its feedback

**Question:** What happens between requesting a movement and reporting that it finished?

Use lanes for PICK, robot/device, communication, adapter/transport and controller. Show one target going out and matching feedback coming back over several PLC cycles. Distinguish command accepted, running and completed. Add a small old-result example with a different command ID that cannot complete the new movement. Use the same explanatory IDs as C2-09 where useful.

**Takeaway:** Sending a command does not complete the movement; the returning result must match it.

**Proposed file:** `chapter02-11-command-feedback.svg`.

## C2-12 — The three UR communication paths

**Question:** Why does Alpha need several controller interfaces?

Draw the PLC/UR communication blocks on one side and the UR controller on the other. Use three parallel channels: Dashboard / Controller requests, URScript / Movement and supported outputs, RTDE / Position and command feedback. Put short examples under each channel, such as power/brake request, MoveL and joint/TCP/status data. Show the primary data direction without implying that every channel is strictly one-way.

Do not add network ports, register layouts or socket internals to the first version. Those details can distract from the channels' different purposes.

**Takeaway:** A working controller connection is only part of what is needed for movement.

**Proposed file:** `chapter02-12-ur-channels.svg`.

## C2-13 — Connected, ready and moving are different

**Question:** Which robot status does the application need for its next decision?

Show three small panels: Connected but waiting for permission; Command running with valid feedback; Feedback no longer current. Give each panel separate connection, readiness, movement and feedback-validity fields. In the last panel show a previous stopped value crossed out as confirmation, with current motion labeled Unknown rather than Moving or Stopped.

An optional lower timeline can show feedback updates resetting age and a missing update reaching the configured timeout. No particular timeout value is assumed here.

**Takeaway:** Connection, readiness, movement and feedback validity answer different questions.

**Proposed file:** `chapter02-13-feedback-states.svg`.

## C2-14 — Reference frames around Alpha

**Question:** Where are the coordinates of a target measured from?

Use a clear 3D cell sketch showing WRF, Alpha's BRF, a fixture CRF, flange and TCP/TRF. Give each frame readable XYZ axes and mark the configured relationships between world, base, fixture and tool. A point on the fixture should appear once physically, with a small inset showing its fixture-local and base coordinates.

Keep the first drawing free of matrix equations. Name the frames consistently with C2-15 and the planned TCP figure. Do not imply that any arbitrary sensor/frame is calibrated automatically.

**Takeaway:** The same physical target can be described from different reference frames.

**Proposed file:** `chapter02-14-reference-frames.svg`.

## C2-15 — The same offset in base and tool axes

**Question:** Why can two 10 mm requests lead in different directions?

Draw a top view with the tool rotated 90 degrees around base Z so tool X points along base Y. In the left panel, a 10 mm BRF X arrow follows base X. In the right panel, a 10 mm TRF X arrow follows tool X/base Y. Use the same initial TCP position and tool orientation in both panels.

Add a small inset showing an orientation change around the current TCP rather than an orbit around the fixture/world origin. Mark the distances as explanatory values.

**Takeaway:** Direction depends on the selected frame as well as the numeric displacement.

**Proposed file:** `chapter02-15-relative-frames.svg`.

## C2-16 — Different ways to reach a target

**Question:** What changes when MoveL, MoveJ or explicit joint coordinates are used?

Use matching start/end TCP markers. Show MoveL with a straight TCP path, MoveJ with an illustrative curved path, and a third panel listing joint positions beside the resulting arm pose. Label paths as schematic, not predicted controller trajectories.

An inset should show two arm postures at the same TCP pose. Add the taught-joint record and distinguish Automatic, PreferStored and ExplicitJoints. PreferStored guides a Cartesian MoveJ through the supporting UR adapter; an explicit joint endpoint is refused when building a Cartesian offset. Valid stored joints and configured limits are required. The existing path sketch remains schematic.

**Takeaway:** A TCP endpoint, a straight TCP path and a set of joint coordinates are different movement descriptions.

**Proposed file:** `chapter02-16-movement-forms.svg`.

## C2-17 — A requested speed and its limits

**Question:** Why can a movement setting be accepted in one place and refused later?

Show request/default settings → device checks → unit conversion → native transport limits. Use linear-speed examples 25 mm/s = 0.025 m/s, and 50 mm/s > an example 0.025 m/s limit. Add a separate acceleration line so a reduced speed is not shown as clearing all checks.

Indicate that zero-valued request dynamics can use configured defaults. Keep software position/joint limits visually distinct from the connection's speed/acceleration limits. These are configured software checks, not a safety-rated envelope.

**Takeaway:** Units and every applicable limit must agree; one successful field check is not the complete movement check.

**Proposed file:** `chapter02-17-motion-limits.svg`.

## C2-18 — Picking and jogging share one robot

**Question:** What stops a manual jog from taking over during a pickup?

Show PICK and JOG requesting one Alpha movement resource. In the first panel PICK holds access and JOG is refused. In the second, PICK is ending but release waits for confirmed standstill. In the third, the next eligible requester can acquire access after the other conditions are met.

Keep task reservations and the motion permission/token as two labeled layers; do not imply that owning a reservation bypasses feedback or movement checks. No detailed delegation stack is needed in this section.

**Takeaway:** Movement access belongs to one owner and is not released just because software has reached an ending step.

**Proposed file:** `chapter02-18-motion-access.svg`.

## C2-19 — A tool and its TCP

**Question:** How do physical mounting, selected tool and controller TCP fit together?

Top: flange, gripper and TCP offset, with a longer-tool comparison reaching the same physical point. Bottom: two short paths. Path A is already commissioned mounting/TCP → SelectTool acknowledgement. Path B is selected/confirmed mounting → native TCP request → matching success → synchronized TCP.

Show SelectTool without an outgoing SetTCP arrow. Add a small bare-flange inset with explicit zero TCP and physical confirmation. An unselected nonzero configured tool must not turn into the bare-flange case automatically.

**Takeaway:** Tool acknowledgement and sending a TCP change are different operations.

**Proposed file:** `chapter02-19-tool-tcp.svg`.

## C2-20 — Closed gripper or successful pickup?

**Question:** Does a completed close command prove a disc is held?

Draw three situations: output command completed; jaws closed without a part; closed gripper with separately confirmed part presence. Beside each, show command result, grip feedback and object feedback as separate fields. Include feedback-validity markers rather than treating absent information as FALSE measurements.

The successful-pickup condition should refer to the case where the skill is configured to require independent object evidence. Do not imply every gripper physically includes that sensor.

**Takeaway:** Controller command completion, actuator position and held-part confirmation are separate observations.

**Proposed file:** `chapter02-20-gripper-object.svg`.

## C2-21 — Teaching, editing and saving a point

**Question:** When does an edited point affect the next task, and when is it saved to disk?

Draw measured robot pose → Touchup → Edit record → SaveEditedPoint → Active point collection. From the active collection, show file save as a separate operation with busy/done/error. Show file load as a deliberate reverse path through validation, not a direct shared-memory connection.

Label the stored data as name/ID, frame and Cartesian position/orientation. Include six joint values, their validity indicator and selected movement mode. The device Touchup path and HMI pose/joint capture require valid stopped feedback and use the configured point frame. Show that pose/frame edits clear the previous joint association. The point editor includes J1–J6, capture and mode controls. Saving an edit, writing the file and requesting movement remain separate actions. The existing image illustrates the Cartesian edit/file workflow; the text supplies the joint-record details.

**Takeaway:** Teaching, accepting an edit and writing a file are separate steps.

**Proposed file:** `chapter02-21-point-workflow.svg`.

## C2-22 — A jog request over time

**Question:** How does the PLC detect that a jog control is no longer authorized?

Use timing rows for selected direction, held state, heartbeat changes, movement command and stop handling. Show normal release, then a separate loss-of-heartbeat example with the 500 ms freshness threshold. Keep parameter/apply/explicit Stop request IDs on a separate small mailbox row.

Mark that stop confirmation and rearming are evaluated before another movement. Do not draw the heartbeat as an independent safety function or promise zero stopping delay. The HMI selection, permission and device checks remain part of the behavior.

**Takeaway:** Hold state and a changing heartbeat support supervision, while stopping and the next movement still need their checks.

**Proposed file:** `chapter02-22-jog-timing.svg`.

## C2-23 — Reserve and confirm a pallet position

**Question:** When is a disc counted as placed?

Show a small pallet grid with one next position highlighted. Under it, draw Reserve → Move/place → Verified confirmation → Count advances. An alternative failed-placement branch should not advance the count. Add a repeated matching confirmation returning the same successful outcome without another increment.

Use one clear owner and placement ID pair and illustrate spacing from the configured start point. The pallet feature supplies a target and count; robot movement is shown in a separate application/skill lane.

**Takeaway:** Calculating or reserving a target does not itself place or count a part.

**Proposed file:** `chapter02-23-pallet-positions.svg`.

## C2-24 — One task from request to result

**Question:** What remains to be done after a request is accepted?

Show a readable left-to-right flow: Check request/parameters → Accepted → Reserve equipment/start checks → Run task → Finish actions and return reservations → Final result. Add a branch for a reservation/start failure after acceptance. Use words before enum labels and keep this distinct from the component-state diagram C2-04.

**Takeaway:** Acceptance and final success are different points in the task.

**Proposed file:** `chapter02-24-task-execution.svg`.

## C2-25 — Send once and wait for the matching result

**Question:** What does one sequence step do over several PLC cycles?

Draw rows for PickAt step, outgoing movement request, robot movement and returning result. Send the approach once on the first cycle, then show later cycles checking its execution ID. Advance from step 0 to step 10 only on the matching successful result. Include a differently identified old completion that cannot advance the step.

Avoid representing each repeated PLC call as another physical movement. A failure/refusal branch should lead to handling the problem rather than the normal next step.

**Takeaway:** Repeated checks follow one action; they do not resubmit it.

**Proposed file:** `chapter02-25-sequence-wait.svg`.

## C2-26 — Robot and gripper reserved for one pickup

**Question:** Who may use the equipment between a pickup's individual actions?

Use two reservation bands, Robot and Gripper, spanning approach, target, grip and withdrawal. Show that the robot can be stationary while its reservation still belongs to PICK. Add a competing request that is refused. End the bands only after the applicable finishing/release checks succeed.

An inset may show a larger task passing access to a child and receiving it back. Separate task reservations from movement permission. Acquisition order and partial acquisition failure can be shown in a small side example; do not imply instant atomic acquisition or release.

**Takeaway:** An idle moment within a task does not make its equipment available to unrelated work.

**Proposed file:** `chapter02-26-task-resources.svg`.

## C2-27 — Tasks in sequence or at the same time

**Question:** How can procedures combine smaller tasks?

Provide two panels. Sequential: Handling task → matching success → Move to WAIT. Concurrent: two independent device actions begin and join only after both succeed. Show separate equipment needs for each branch, and a failed branch preventing normal successful continuation.

Label these as application-defined procedure patterns. They must not appear as a completed demonstrator program or automatic scheduling supplied by an empty generic process block. The application still calls the participating instances.

**Takeaway:** The shared sequence functions support different workflows, but the programmer defines their order and conditions.

**Proposed file:** `chapter02-27-sequence-patterns.svg`.

## C2-28 — The PickAt path

**Question:** Which movements and checks make up a pickup?

Show target and approach in tool direction. Draw MoveJ to approach, MoveL to target, grip, object verification and MoveL withdrawal. Align labels with steps 0, 10, 20, 25, 30 and 40. Use a small bottom strip for matched movement/gripper results and final completion checks.

Indicate that approach direction describes travel towards the target. A direct target is BRF; a named point can be resolved from configured BRF/WRF/CRF before the skill uses it. Show object verification before lifting when required. Distances are explanatory values. Do not add an unconditional home movement or use an explicit joint endpoint for an offset approach.

**Takeaway:** Reaching the point, closing the gripper and confirming the part are separate parts of a pickup.

**Proposed file:** `chapter02-28-pickat-path.svg`.

## C2-29 — PickPlace with an optional middle point

**Question:** How does one skill transfer a part between two targets?

Draw pickup target/approach and placement target/approach with grip/release markers. Include the optional middle point in a dashed route, clearly labeled as an application-defined transfer target. Add a reservation band across the entire transfer.

Match the actual skill's movement choices when labeling path segments. Do not present PickPlace as internally launching standalone PickAt and PlaceAt instances; it has its own sequence. No route is implied to be automatically collision-free.

**Takeaway:** One sequence retains equipment and follows the part across pickup, transfer and release.

**Proposed file:** `chapter02-29-pickplace-path.svg`.

## C2-30 — Press, wait and retract

**Question:** Why is arrival at a pressing pose not the whole button operation?

Use lanes for robot pose, pressed feedback and validity, hold permission, and retract permission. Show approach/target, waiting for the required press signal, holding until retraction is allowed, and withdrawal. Optionally include the configured home step at the end.

Make external application inputs visually distinct from measured robot movement. Do not draw force feedback/control that the skill does not implement. A Charlie/button icon may connect the example to the demonstrator without asserting its full application wiring.

**Takeaway:** Process signals determine when the robot may leave the pressing position.

**Proposed file:** `chapter02-30-pressbutton-signals.svg`.

## C2-31 — A bounded sensor search

**Question:** How can the skill locate a part without assuming detection from the start?

Show search start, maximum end, sensor transition, captured position, interrupted movement, stop confirmation and permitted retraction. Add alternate outcomes for sensor already active before search and travel ending without detection. Both must remain distinct from successful detection.

Use a small comparison inset: FindObjectZ provides its calculated result; Unstack also stores a measured target before retracting. Keep these software checks separate from safety-rated stopping.

**Takeaway:** Detection belongs to a particular search and still needs position, stopping and retraction checks.

**Proposed file:** `chapter02-31-search-sequence.svg`.

## C2-32 — One camera measurement and its result

**Question:** Which measurement does a classification describe?

Draw DetectColor, Camera and Application classifier lanes. Show scene selection → measurement → response/execution ID → application classification with the matching ID → supported Light/Dark result. Add an old classification with another ID that is not accepted for this run.

Do not draw a fixed native brightness decoder inside DetectColor or claim general object/color recognition. The application is responsible for the classification supplied to the skill.

**Takeaway:** A valid classification must describe the requested camera measurement.

**Proposed file:** `chapter02-32-camera-result.svg`.

## C2-33 — The tool-change handshake

**Question:** Which parts of changing a tool are software requests and which need physical confirmation?

Use robot, tool and external-exchange lanes. The skill moves only its robot: safe point, approach, changer and withdrawal. Show old-tool stop, exchange request, mounted-tool evidence, native TCP request/confirmation and tool lifecycle steps. Track the requested tool ID. Do not draw a changer-axis interface or axis-zone request.

The retained `bRobotZoneRequested` output points to external robot-motion permission; it does not grant access itself. Avoid showing a mechanical exchange after a fixed delay. Missing mounting or TCP confirmation blocks progress. The earlier PNG is not embedded as the current sequence; the thesis uses a text placeholder until matching artwork is available.

**Takeaway:** Moving to the changer is not enough; mounting, permissions and TCP must agree.

**Proposed file:** `chapter02-33-tool-change.svg`.

## C2-34 — The application and CELL

**Question:** Does registering equipment in CELL arrange its PLC calls?

Draw Application above CELL, registered devices and process instances. Solid call arrows from Application reach all three groups. Separate status/request arrows connect CELL to devices/processes. Add required/optional device labels and a separate global-stop participation marker.

Use the demonstrator equipment names only as an illustrative arrangement, not a claim of finished cell setup. Do not add a second implicit call path from CELL into registered FB bodies.

**Takeaway:** CELL coordinates; the application still calls and connects the equipment.

**Proposed file:** `chapter02-34-cell-connections.svg`.

## C2-35 — Mode, process selection and Start

**Question:** Why are choosing a process and starting it different actions?

Show three deliberate choices: Mode → Selected process → Start request. Include None/Manual/Automatic, with process-start permission through CELL in Automatic only. Show an active process containing independent child actions without depicting multiple separate active cell processes.

Keep device-level manual permissions outside this selection graphic as application connections, not automatic effects of the displayed mode.

**Takeaway:** Selection prepares work; it does not start it or enforce every device permission.

**Proposed file:** `chapter02-35-cell-selection.svg`.

## C2-36 — From cell Start to process execution

**Question:** What does CELL do after a valid Start request?

Show readiness/mode/selection/current-standstill checks, conditional component Start and matching completion, then StartExecution and retention of the process execution ID. Include a direct route past component Start when that component is already active.

Distinguish the cell control-request result from the process's final result. Completing the Start operation must not look like completing a production mission. Prerequisites lost before dispatch should lead to a failed start, not a launched process.

**Takeaway:** Starting the process service and requesting one process run are separate steps.

**Proposed file:** `chapter02-36-cell-start.svg`.

## C2-37 — Stopping before a mode change

**Question:** What happens when Manual is selected during active work?

Use a timeline: requested mode recorded → pending launch cancelled/stop handling → active work settled and current motion feedback valid/stationary → requested mode applied. Show the stop latch and a separate reset/recovery decision before another production start.

Include an unknown-feedback branch that cannot confirm standstill. A control-request timeout may end its diagnostic result, but must not visually end physical stop supervision. Application-provided motion evidence remains explicit.

**Takeaway:** A mode change waits for confirmed conditions; neither a fault flag nor an elapsed timeout proves the robot has stopped.

**Proposed file:** `chapter02-37-cell-stop-mode.svg`.

## C2-38 — The lowest speed setting applies

**Question:** Which value results from cell, device and task speed settings?

Show three numeric inputs: Cell 80%, Device 100%, Task 60%. The minimum calculation returns 60%. Draw a separate application arrow taking that result to the movement path. Keep position, speed and acceleration limits outside the percentage calculation as additional checks.

Label values as explanatory examples. Do not imply the helper automatically writes every device override or provides a safety-rated speed limit.

**Takeaway:** CELL calculates a common limit, and the application must connect it to the equipment.

**Proposed file:** `chapter02-38-cell-speed.svg`.

## C2-39 — The small pickup application

**Question:** How does MAIN connect the three example blocks?

Place MAIN above UR_ALPHA, GRIPPER and PICK. Show GVL_SETTINGS and GVL_RUNTIME beside it. Distinguish settings-address links, interface connections, cyclic calls and returned status. Show the gripper both as PICK's equipment and as Alpha's registered tool, without duplicating the physical gripper.

Keep this a small teaching example. The complete demonstrator equipment and CELL wiring are outside this drawing.

**Takeaway:** Settings, connections and calls have different jobs in the same application.

**Proposed file:** `chapter02-39-application-connections.svg`.

## C2-40 — Preparing the pickup blocks for work

**Question:** What has to become ready before PICK can accept useful work?

Show setup/binding, configuration requests with matching results, communication readiness, individual feature starts, gripper readiness, confirmed tool/TCP selection, robot Start and PICK component Start. Use prerequisite connections rather than implying a fixed number of scans or that every feature waits for all preceding features.

Mark SelectTool as registration of an already confirmed TCP. Keep a separate TCP-change command outside this startup path.

**Takeaway:** An accepted setup or connected link is one part of preparing the equipment.

**Proposed file:** `chapter02-40-application-startup.svg`.

## C2-41 — One MAIN cycle

**Question:** Which feedback does PICK use for its next decision?

Draw the MAIN groups: cycle context and stop-latch handling → ServiceProfiles and ApplyInputs → CycleDevices (including Alpha and gripper ServiceCycle) → renewed stop information → lifecycle monitoring and rearm → ServiceProfiles and ApplyInputs again → startup → permit-loss handling → local requests → CycleSkills (including PICK.Cyclic) → runtime status and diagnostics. Profile checks derive standstill, positioning readiness and the configured SAFE-position indication.

Group Alpha's internal feature updates under its wrapper. A command issued late in the cycle receives its device/controller confirmation on subsequent updates; do not draw instant physical completion.

**Takeaway:** Devices are refreshed before the skill's next decision, with one assigned update path.

**Proposed file:** `chapter02-41-application-cycle.svg`.

## C2-42 — What permits a pickup?

**Question:** Why can a connected robot still be unable to pick?

Show hardware enable, activation, valid safety inputs and stop-latch state, door/cell readiness, remote/motion authority, skill/parameter confirmations, physical tool confirmation, selected/synchronized TCP, active robot/gripper services and startup-tracking health feeding the application permission. PICK component activity is an additional condition for the local Execute path.

Group the input facts by device and distinguish confirmations from commands. Include an example with a connected link but unconfirmed TCP, without inventing a complete safety circuit.

**Takeaway:** Several current equipment conditions must agree before a pickup is permitted.

**Proposed file:** `chapter02-42-application-permission.svg`.

## C2-43 — Following one pickup from input to result

**Question:** What should the application follow after Execute?

Use lanes for local input, MAIN, PICK, robot and gripper. Show the rising input, fresh request, receipt, retained execution ID, resource/start checks, movement/grip children and final result. Keep component startup outside the individual run.

Place receipt, active execution, sequence step and latest result in separate status boxes. Illustrative IDs must remain consistent throughout the drawing.

**Takeaway:** Acceptance starts tracking; the final result answers how that pickup ended.

**Proposed file:** `chapter02-43-application-pick-trace.svg`.

## C2-44 — Messages and tracked conditions

**Question:** How does a progress message differ from a condition the operator must follow?

Draw a runtime-message path to EventLogger and a diagnostic path to the component's bounded registry and event publication. On a diagnostic card, show identity, severity, Active/Resolved and Acknowledged/Unacknowledged as independent fields. Include recurrence as a new occurrence identity.

Add a small sixteen-entry boundary and overflow indication. Avoid depicting runtime Error logging alone as an automatic component fault.

**Takeaway:** Reporting an event, tracking its condition and acknowledging it are distinct operations.

**Proposed file:** `chapter02-44-diagnostic-paths.svg`.

## C2-45 — Keeping the original failure visible

**Question:** Where can the operator find the reason behind a failed pickup?

Follow an illustrative dynamics rejection from adapter/device to robot execution, PICK and application. Carry the request/execution identity and specific error reason along the arrows. Show a parent diagnostic linking to the originating component/diagnostic.

If a later stop or release also fails, draw it as an additional consequence while preserving the original cause. Do not invent an exact diagnostic code for the example.

**Takeaway:** A useful parent error keeps the originating reason accessible.

**Proposed file:** `chapter02-45-diagnostic-cause.svg`.

## C2-46 — From Stop request to confirmed standstill

**Question:** What allows the motion device to confirm stopping?

Show Stop submitted → matching request result and new stop sequence → valid stop feedback with verified standstill and finalized progress → stopped motion status with valid evidence → confirmed. Draw all confirmation requirements joining at the final decision.

Include feedback-loss and timeout branches that retain an unknown/unconfirmed outcome. Label the 30-second confirmation timeout as a failure-reporting limit, not a physical stopping-time guarantee.

**Takeaway:** Standstill is confirmed from matching results and valid equipment feedback.

**Proposed file:** `chapter02-46-stop-confirmation.svg`.

## C2-47 — Deciding what may happen after a stop

**Question:** Which action is needed before further work?

Show addressing the cause, confirming standstill, the equipment-specific controller/component recovery, application rearm eligibility and the decision between Resume and a new checked task. Put diagnostic acknowledgement on a separate branch recording that the occurrence was seen.

Treat recovery as condition-dependent; do not imply one universal button order for all controllers. Application rearm clears its own startup tracking after checks and does not perform every equipment reset.

**Takeaway:** Recovery prepares eligibility; further production is deliberately requested.

**Proposed file:** `chapter02-47-recovery-decisions.svg`.

## C2-48 — Why repeating a relative move changes the endpoint

**Question:** What happens if an interrupted displacement is blindly sent again?

Use a one-dimensional position sketch with a start at 0 mm, intended endpoint at 100 mm and interruption at 40 mm. A new relative +100 mm command would target 140 mm. Show the original endpoint separately from the new endpoint.

Label the values as a geometric illustration. Do not depict an automatically calculated continuation or assume an exact physical interruption measurement.

**Takeaway:** The interrupted task and current position must be considered before continuing.

**Proposed file:** `chapter02-48-relative-replay.svg`.

## C2-49 — Three kinds of HMI data

**Question:** Which changes are observations, edits and actual action requests?

Show PLC status (_S) flowing to a display, editable proposed parameters in a client draft and a control request (_C) flowing to PLC validation. Use a small pickup parameter editor and Execute button as a conceptual screen.

Show accepted run values separately from the draft. This is an explanatory UI, not a screenshot or assertion that every proposed layout already exists.

**Takeaway:** Reading status, preparing parameters and submitting work are separate interactions.

**Proposed file:** `chapter02-49-hmi-data.svg`.

## C2-50 — One screen action and its PLC answer

**Question:** Why must the client wait after a successful write?

Use client/PLC lanes: read current identity and request bounds → prepare payload with flags clear → trigger Execute → PLC copies and clears flags → matching receipt → follow execution. Use illustrative request 101 and execution 37 as in the text.

Include a connection-loss branch that reads the outstanding result before deciding whether another request is appropriate. Preserve ULINT identities and distinguish control-write completion from task completion.

**Takeaway:** A matching PLC answer, not the write callback, explains the request outcome.

**Proposed file:** `chapter02-50-hmi-request.svg`.

## C2-51 — Jog hold and heartbeat

**Question:** What keeps an HMI jog hold current?

Plot held direction, changing heartbeat, freshness, jog request and stopping progress. Show release and heartbeat loss as separate examples. Freshness requires age below 500 ms; subsequent stop processing has its own feedback and timing.

After loss, show a released state before a new press can arm the hold again. Place parameter/custom-frame/explicit-Stop request IDs beside the plot as a separate mechanism.

**Takeaway:** A live hold and fresh heartbeat authorize jogging; physical stopping still requires confirmation.

**Proposed file:** `chapter02-51-hmi-jog-hold.svg`.

## C2-52 — Acknowledging the displayed occurrence

**Question:** How does acknowledgement avoid selecting a changed diagnostic by accident?

Show reading component/instance/revision/session, selecting an occurrence, writing that payload with a fresh request ID and waiting for the matching acknowledgement response. Include a second branch where resolution or recurrence changes the list before the command arrives.

The stale branch refreshes and reselects. It does not acknowledge by row index or clear the condition as a side effect.

**Takeaway:** The command identifies the exact occurrence and list that the user saw.

**Proposed file:** `chapter02-52-hmi-acknowledgement.svg`.

## C2-53 — An overview with current and unknown states

**Question:** What should an operator see when information becomes unavailable?

Create a conceptual dashboard with distinct readiness, active execution, request feedback and diagnostic panels. Compare current no-error feedback with a disconnected/unknown source. Show a grey unknown label and last-update cue rather than a healthy zero.

Keep control permissions and denied-command reasons visible. Avoid treating an exported symbol or a connected screen as proof that every device is ready.

**Takeaway:** Missing information remains recognizable instead of looking like healthy equipment.

**Proposed file:** `chapter02-53-hmi-overview.svg`.

## C2-54 — PLC commands connected to a simulated station

**Question:** How do the two controller simulation paths reach RoboDK?

Show UR controller commands through Dashboard/URScript/RTDE to Python and RoboDK. Separately show Mecademic transport symbols through its ADS bridge. Return sampled joint/TCP and identified command feedback towards the PLC.

Add the optional runtime ADS helper for simulated grip/release/object state, explicitly separate from commands and permissions. Draw its mapping to the application's grouped device inputs as a required adaptation, not an already working link. Show station names and routes as configuration points; omit fixed deployment addresses.

**Takeaway:** Simulation connects at defined controller and feedback boundaries.

**Proposed file:** `chapter02-54-simulation-paths.svg`.

## C2-55 — From a station target to a loaded point

**Question:** When does a station edit become a PLC point?

Show RoboDK edit → preview → validated export with source-change check and backup → saved file → explicit successful PointManager load → live PLC collection → later pickup request. Draw the station file and PLC collection as separate stores.

Add BRF/WRF/CRF alignment and pose-unit notes. Tool/frame display can appear as small side panels, with controller TCP confirmation distinct. The extended point export retains joint data and mode for unchanged records; a changed pose/frame clears the old association. Do not imply that moving a Cartesian station target automatically measures new joints.

**Takeaway:** File exchange requires both compatible geometry and an explicit PLC load.

**Proposed file:** `chapter02-55-simulation-point-exchange.svg`.

## C2-56 — Where a new capability belongs

**Question:** Which parts are written and which common functions are reused?

Use three columns: adapter for controller translation/feedback, feature for shared service, skill for task steps. Below the skill show parameter checks, accepted values, resources, registered actions and interruption policy.

Use an alternative I/O gripper as a small example connected to PickAt's existing gripper interfaces. Show supported-command checks through device, adapter and transport, rather than implying inheritance alone implements a task.

**Takeaway:** Extensions fit the existing responsibilities and still supply their actual behavior.

**Proposed file:** `chapter02-56-extension-points.svg`.

## C2-57 — How a library change reaches the application

**Question:** Why does editing a source method not update every consumer immediately?

Draw source projects → dependency-ordered build/export → installed .library versions → application reference resolution → compatible consumer → matching client symbols. Include COMMON type changes flowing through dependent projects.

Keep the script's PlanOnly route separate from export/install. Show application activation/download as a later separate operation, not a side effect of installation. Do not imply this pipeline was executed during documentation work.

**Takeaway:** The application and clients need matching delivered libraries and types.

**Proposed file:** `chapter02-57-library-delivery.svg`.

## C2-58 — Checking a changed capability

**Question:** What does each development stage help establish?

Show a pickup with rows for parameter/sequence checks, simulated command and feedback behavior, and equipment commissioning. Columns can cover target/tool, request identity, resource access, grip/object feedback, stop/continuation and final result.

Use empty check cells or named questions rather than fabricated successful test marks. A successful animation must not automatically mark real object sensing or physical stop behavior as verified.

**Takeaway:** A complete task needs checks at several levels, including failure and interruption paths.

**Proposed file:** `chapter02-58-capability-checks.svg`.

## Inserting finished images

All C2-01–C2-58 positions now use normal figure environments with local images from `thesis/figures/chapter02/`. The placeholder command has been removed. Keep the existing captions and labels when updating an image. Editable SVG masters and PNG exports are also available in `DOCUMENTATION/figures/`.

The earlier [100-figure catalogue](figure-plan.md) remains a broad pool of ideas. This file is the production brief for the 58 figure positions in sections 2.1–2.13, with no remaining C2 placeholders.


## Joint point and MoveJ illustration details

In the point-management illustration, show the existing point editor with Cartesian fields, six stored/draft J1–J6 values labelled rad, and explicit joint availability. Place six measured values in a separate panel with feedback validity and reason. Show Capture current pose + joints, Save point and Cancel edit as distinct actions. Mark Capture as a stationary feedback operation.

In the motion illustration, show three meanings: Automatic reaches a Cartesian pose; Prefer stored reaches the same resolved Cartesian pose with an IK seed; Explicit joints uses six joint endpoints. An offset arrow moves only the Cartesian target. The seed remains a separate input to the IK block. Show an unsupported-adapter rejection branch. Mark paths as schematic and avoid implying collision clearance.

In the data-flow illustration, show PointManager record → copied target → frame/offset resolution → accepted command snapshot → adapter → native controller. Draw HMI edits beside the accepted snapshot with no arrow that modifies the active command. Label UR's final pose, qnear seed and correlated IK error separately. Do not show a joint-sign-to-Mecademic-configuration mapping.


## ROBITF_APP application diagram replacements

These four positions supersede diagrams tied to the earlier MAIN layout. Keep the existing labels. The old images are retained as source material but are not embedded as current application diagrams. No images were edited or generated during the recheck.

| Position | Replacement path relative to thesis | Content |
| --- | --- | --- |
| C2-39 | `figures/chapter02/robitf-app-connections.png` | MAIN connects GVL_Alpha, GVL_Tools, GVL_Skills, GVL_Processes and GVL_Cell. Show settings beside instances, the five contained procedures and the HMI registry. No GVL_RUNTIME status block. |
| C2-41 | `figures/chapter02/robitf-app-cycle.png` | Inputs → cycle context/permissions → devices → tools → skill inputs/skills → procedures/process → aggregate motion feedback → CELL → outputs. No local PICK controls, profile/rearm groups or old CycleDevices method. |
| C2-42 | `figures/chapter02/robitf-app-permissions.png` | Main cell input gate, process-phase interlocks, then the device/skill's own operational/tool/resource/feedback checks. Do not draw every check as one boolean expression in MAIN. Mention unresolved part-feedback mapping as an integration requirement. |
| C2-43 | `figures/chapter02/robitf-app-pick-trace.png` | A caller or production procedure sends a fresh request to GVL_Skills.S_A_Pick and follows its execution ID, child motion/grip actions and final result. Do not show a built-in local Execute edge group in MAIN. |

C2-40 remains a conceptual prerequisite diagram, not a claim about an automatic complete MAIN startup path. The reduced UR_ALPHA/GRIPPER/PICK examples elsewhere deliberately use short names; actual application paths are stated in section 2.10 and Chapter 3.


The [HMI registry figure plan](hmi-registry-figure-plan.md) adds five positions across section 2.12, Chapter 3 and Appendix B. It takes precedence for the current registry path and permission details.
