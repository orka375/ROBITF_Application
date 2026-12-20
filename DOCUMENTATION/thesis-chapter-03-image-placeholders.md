# Chapter 3 and application Appendix B — figure descriptions

The English text uses eleven new chapter placeholders and two appendix placeholders. One existing use-case graphic is retained. These figures explain the application through the disc, the tool and the operator's actions. They should be readable without knowing the internal class hierarchy.

Placeholder paths are relative to the thesis directory. Adding the named PNG automatically replaces the box. Keep editable source graphics alongside the PNGs. No images were generated during this rewrite.

The equipment layout remains the demonstrator layout. The current application uses device/tool/skill GVLs and `GVL_Processes.P_DEMO`, with five contained procedures. A source implementation does not establish a successful build or full-cell run. Do not draw the former priority scheduler or claim completed commissioning.

## C3-01 — Equipment and material route

- **File:** `figures/chapter03/c3-01-equipment.png`
- **Label:** `fig:application_equipment_layout`
- **Show:** A simple top view or annotated demonstrator photo with stock, Charlie, Foxtrott, Delta at LOAD/UNLOAD, Alpha, camera and pallet. Use one coloured arrow to follow a disc.
- **Purpose:** Connect familiar equipment names to the material route before introducing PLC names.
- **Accuracy:** Preserve the established physical arrangement. Use a photograph or checked mechanical plan for positions and mounting. A schematic does not establish dimensions or reach.

## C3-02 — Five process tasks

- **File:** `figures/chapter03/c3-02-material-flow.png`
- **Label:** `fig:application_material_flow`
- **Show:** Fetch → Delta to LOAD → load Delta → handover → palletize. Add a small disc icon at its location after each handling action. Distinguish the empty Delta positioning task from disc handling.
- **Purpose:** Give the reader the complete journey in one view.
- **Accuracy:** Show the five contained procedures of P_DEMO. Use current names; do not imply successful physical acceptance.

## C3-03 — Preparation and repeated PLC calls

- **File:** `figures/chapter03/c3-03-main-cycle.png`
- **Label:** `fig:application_main_cycle`
- **Show:** A one-time lane for settings/connections → Setup → configuration requests → checked results. A repeated lane for inputs → devices/tools → skill inputs/skills → procedures/process → CELL → outputs. Add a separate component-service start before task execution.
- **Purpose:** Explain why setup, component Start and a transfer request are different steps.
- **Accuracy:** This is a simplified grouping of the explicit calls in `MAIN`. Do not imply that all lifecycle work finishes in one scan or that the HMI registry schedules blocks. A separate note may identify the UR wrapper's integrated service calls in this arrangement.

## C3-04 — PickPlace equipment connections

- **File:** `figures/chapter03/c3-04-pickplace-connections.png`
- **Label:** `fig:application_pickplace_connections`
- **Show:** PickPlace in the centre; Alpha and GRIPPER beside it. Use three plain arrow labels for each device: commands, equipment access, feedback. Add the active-tool check from ROBOT_TOOL to Alpha, and show that the active tool must be GRIPPER.
- **Purpose:** Explain the eight short binding lines without a UML diagram.
- **Accuracy:** Alpha is `GVL_Alpha.UR_ALPHA` (`FB_A4_Robot_UR`), the gripper is `GVL_Tools.TOOL_GIMATIC` (`FB_A5_Gripper_Gimatic`), the skill is `GVL_Skills.S_A_PP` (`FB_E4_PickPlace`). Connections do not cause cyclic calls or transfer equipment access by themselves.

## C3-05 — Tool-relative approach geometry

- **File:** `figures/chapter03/c3-05-approach-geometry.png`
- **Label:** `fig:application_pickplace_geometry`
- **Show:** Pick and Place with the intended TCP and local tool axes. Mark the 50 mm distance. For the configured tool Zminus direction, draw travel from the approach point toward the target; place the approach point along positive tool Z from the target. Include a small separate base-axis marker.
- **Purpose:** Prevent “positive Z approach means above the part in BRF” misunderstandings.
- **Accuracy:** Tool orientation determines the actual direction. Approach geometry is not automatic collision checking.

## C3-06 — Teach, edit and save

- **File:** `figures/chapter03/c3-06-teach-and-save.png`
- **Label:** `fig:application_teach_save`
- **Show:** Jog → confirmed standstill → selected point edit → capture pose/joints → check frame/mode → save active collection → save point file. Distinguish edit, active collection and file as three boxes. Show that a changed pose/frame invalidates the old joint association.
- **Purpose:** Explain teaching and persistence without implying that every edit is already in the file.
- **Accuracy:** Capture requires valid current six-axis feedback at standstill. Stored joint guidance requires valid joint data and configured limits; do not suggest every Cartesian point automatically includes a posture. Account for optional automatic persistence as an alternative path, not a universal behaviour.

## C3-07 — HMI preparation

- **File:** `figures/chapter03/c3-07-hmi-preparation.png`
- **Label:** `fig:application_hmi_preparation`
- **Show:** Registry selection → component status; separately parameter load/edit/save → draft data; separately Execute → receipt/progress/result. Display published permissions and current PLC permission as conditions for the controls.
- **Purpose:** Separate “visible”, “editable” and “may execute”.
- **Accuracy:** Current BindHmi publishes the PickPlace draft and advertises editing, but disables manual execution. Live HMI caller/control settings and the registry root must also match. An enabled Execute control illustrates an explicit configuration addition. Do not present it as a live screenshot of the current defaults.

## C3-08 — PickPlace route and movement types

- **File:** `figures/chapter03/c3-08-pickplace-route.png`
- **Label:** `fig:application_pickplace_route`
- **Show:** MoveJ to pickup approach → MoveL to Pick → grip → MoveJ withdrawal → optional middle → MoveJ to placement approach → MoveL to Place → release → MoveJ withdrawal. Use numbered stages and two distinct line styles for MoveJ/MoveL.
- **Purpose:** Make the physical sequence and its limits visible.
- **Accuracy:** Withdrawal is MoveJ. Do not draw a guaranteed straight withdrawal or collision-free arc. End at the placement approach, not automatically HOME or WAIT. Optional middle is disabled in the example settings.

## C3-09 — Request and result timeline

- **File:** `figures/chapter03/c3-09-request-result.png`
- **Label:** `fig:application_request_result`
- **Show:** Caller sends one fresh request ID → acceptance/rejection. Accepted branch gives an execution ID, then equipment acquisition, movements/gripper actions and terminal result. Match a later result to that execution ID. Include a small rejected branch with a reason.
- **Purpose:** Explain why acceptance cannot release the next production step.
- **Accuracy:** Illustrative IDs only. Preserve complete ULINT values. Accepted work may still fail before motion or during cleanup; an unrelated old success is not this run's result.

## C3-10 — Shared equipment

- **File:** `figures/chapter03/c3-10-shared-equipment.png`
- **Label:** `fig:application_shared_equipment`
- **Show:** A matrix of the five procedures against Charlie, Foxtrott, Delta, Alpha and camera. Handover reserves all five, including the camera. Show FetchDisc and DeltaToLoad together, followed sequentially by LoadDelta, Handover and AlphaPalletize.
- **Purpose:** Explain why the process needs both physical starting conditions and equipment reservations.
- **Accuracy:** Use the current OnDefineResources declarations. This process has a fixed sequence, not priority scheduling. Non-overlapping equipment does not establish non-intersecting paths.

## C3-11 — Placement succeeded, return failed

- **File:** `figures/chapter03/c3-11-material-state.png`
- **Label:** `fig:application_material_state`
- **Show:** A reserved pallet slot → confirmed placement/occupied slot → return move fails. Keep the disc on the pallet and branch to physical reconciliation rather than repeating placement. Optionally show the equivalent pickup/withdrawal example in a small second panel.
- **Purpose:** Explain why material state follows the confirmed handling action rather than only the final task result.
- **Accuracy:** The procedure commits the pallet slot before return and retains bPlacementCommitted; the process increments nPalletized only after the whole procedure succeeds. A sensorless native result alone does not independently prove physical placement, and reconciliation remains application/operator work.

## Existing engineering use-case graphic

- **File:** `pictures/03_usecase_robotinterface.png`
- **Label:** `fig:requirements_usecase_model`
- **Status:** Retained and visually checked as a planned integration model.
- **Meaning:** Engineering roles, PLC/library, HMI, physical controllers and simulation. The recipe and process arrows represent the engineering workflow; they do not establish commissioned physical operation or enabled HMI defaults.

## B3-01 — PickPlace HMI registration

- **File:** `figures/chapter03/b3-01-hmi-binding.png`
- **Label:** `fig:appendix_hmi_registration`
- **Show:** Registry descriptor with `GVL_Skills.S_A_PP`, schema `PICK_PLACE`, parameter path `GVL_Skills.S_A_PP_pp`, editing/manual permissions. Link status/control structures separately from the parameter editor.
- **Purpose:** Provide an implementation companion to the operator-facing C3-07.
- **Accuracy:** The parameter path and advertised editing permission are existing BindHmi settings; enabled manual execution is an explicit addition. Show live HMI caller/control permission as a separate gate. The runtime ADS alias and registry root must match this application; avoid the removed selected-skill slot model.

## B3-02 — Execution and stop trace

- **File:** `figures/chapter03/b3-02-execution-trace.png`
- **Label:** `fig:appendix_application_execution_trace`
- **Show:** Parent skill → device action → native controller command, with the identities attached to each layer. Add result feedback and a separate stop lane with request, stop sequence, current motion validity and standstill evidence.
- **Purpose:** Give the reader a compact watch-window/debugging map.
- **Accuracy:** Execution ID and native command ID are distinct. A receipt or timeout does not confirm standstill. Application approval for paused motion is separate from Resume, diagnostic acknowledgement and safety reset.


The [HMI registry figure plan](hmi-registry-figure-plan.md) adds five positions across section 2.12, Chapter 3 and Appendix B. It takes precedence for the current registry path and permission details.
