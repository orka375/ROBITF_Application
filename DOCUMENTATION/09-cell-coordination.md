# 09 — Cell coordination

`FB_1_Cell` coordinates registered devices and processes. The application owns and cycles those instances. CELL polls their interfaces and sends requests; registration does not cause CELL to execute their FB bodies.

## Registration and global state

The library defines space for 32 devices and 16 processes. Devices can be required for readiness or optional for overview purposes, with separate selection of global-stop participation. Registration is sealed on the first valid cell cycle.

The cell initializes configured global mode and speed on that first valid cycle. Modes distinguish None, Manual and Automatic. Process selection and process start are separate actions; changing a selection does not execute it.

CELL presents aggregate state and flags. These summarize multiple components; they do not replace each component's lifecycle or native motion state.

## Starting and controlling work

`RequestStart` polls components, evaluates `CanStart`, creates an operation ticket and starts a dispatch phase when admitted. It does not synchronously complete the selected process.

The cell supervises start, stop, pause/continue, reset and deferred mode work. Its cyclic path handles stop before reset, and ordinary start/pause work only when the stop latch permits it. Unexpected activity, required-device errors or invalid motion evidence can initiate stopping.

CELL uses application-provided `bMotionFeedbackValid` and `bMotionActive`. A device's software stopped/faulted state is not enough to fabricate these inputs.

`GetEffectiveSpeedOverride` returns the minimum of cell, device and execution percentages. It returns zero if settings/registration are unavailable or supplied percentages are invalid. This is a calculation; the application still needs to connect the result to the relevant motion path.

Operation tickets expose request outcome and timeout independently of physical monitoring. A completed start ticket means dispatch/start work completed, not that production finished. A failed/timed-out stop ticket does not establish standstill.

## Current application boundary

`CELL.plcproj` exists in the current library tree, so the older guide's statement that project metadata has not yet been added is outdated. The inspected RUNTIME project does not reference CELL and `MAIN` does not instantiate a cell/process. Library availability and application integration therefore differ.

The V1 demonstrator's Alpha/Charlie/Delta/Foxtrott/camera setup remains correct V1 context. Its five-task stock-to-pallet workflow illustrates why a process needs recipes, eligibility, resource grants and reconciled workpiece state. It is not the current V2 application's implemented process.

Source checks: CELL project, `FB_1_Cell.Cyclic`/`RequestStart`/`GetEffectiveSpeedOverride`; application project references and declarations. See [source reference](source-reference.md).
