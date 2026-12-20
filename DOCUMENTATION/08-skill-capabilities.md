# 08 — Standard skill capabilities

The current EXECUTION project contains ten concrete E4 skills. They coordinate capability interfaces and correlated child executions. Their presence establishes implemented source paths, not that all are integrated in the current application or physically validated.

| Skill | Purpose and principal conditions |
| --- | --- |
| `FB_E4_PickAt` | Approach, move to target, grip, retract; robot/gripper resources, application permission and optional required object evidence |
| `FB_E4_PlaceAt` | Approach, place/release, retract; checks grip/part state as the sequence progresses |
| `FB_E4_DropAt` | Placement/release behavior with its own target and initial grip/part prerequisites |
| `FB_E4_PickPlace` | Combined pick and place with optional middle point and retained robot/gripper ownership |
| `FB_E4_PressButton` | Approach/press, wait for condition and retract permission, retract and optional home |
| `FB_E4_FindObjectZ` | Bounded sensor-guided search with captured result and retraction |
| `FB_E4_Unstack` | Bounded search and storage of the measured target through the robot point service |
| `FB_E4_DetectColor` | Scene/measurement sequence followed by correlated application classification |
| `FB_E4_ChangeTool` | Coordinates robot/changer-axis movement, physical exchange evidence and tool/TCP lifecycle |
| `FB_E4_Landmark` | Correlated camera acquisition and calibrated landmark/custom-frame geometry |

## PickAt as a worked sequence

At admission, PickAt snapshots parameters and dependencies and builds its target and approach. `BuildTargets` accepts an explicit target or loads `sTargetPoint`. The current implementation requires a BRF target and finite pose/offset, positive bounded dynamics, nonnegative approach distance and positive step timeout.

That BRF restriction is narrower than the general device frame resolver. Convert or prepare a suitable target before admission rather than assuming every supported device frame is also a supported skill input.

The run uses these steps:

1. Submit a joint-interpolated approach and wait for its execution result.
2. Submit a linear move to the target and wait.
3. Submit gripper work and verify completion/feedback.
4. Retract through the remaining skill sequence while retaining relevant grip/object checks.
5. Complete through inherited child/resource cleanup.

`SubmitMove` uses `fApproachJointVelocity` and `fApproachJointAcceleration` for the joint approach; zero selects device defaults. Linear movement uses the slow velocity and linear acceleration. The joint approach preserves the target joint seed and mode through offsets. Linear legs explicitly use automatic Cartesian semantics. An explicit joint endpoint cannot be used as a Cartesian approach target. Editing the draft does not alter `_runParam` during the run.

## Combined handling and process signals

PickPlace has separate pick/place targets and approaches. Its sequence optionally traverses a middle point, grips at pickup and releases at placement. It monitors the expected grip/part state outside designated actuation steps.

PressButton distinguishes reaching a pose, observing a pressed condition and receiving retract permission. It checks signal validity and hold permission; those conditions are supplied by the application. It does not implement force control.

FindObjectZ and Unstack use live sensor validity/detection/retract permission. Unstack rejects an already-active sensor before search, captures a valid search position and calls `SaveExecutionPoint` before retraction. These are software-supervised sensing sequences, not safety-rated sensor stops.

## Camera and physical exchange

DetectColor performs camera steps, then waits for `bClassificationValid` with `nClassificationExecutionId = nMeasurementExecutionId`. It accepts the supported Light/Dark enum values. The current skill explicitly leaves classification to the application; the older thesis's fixed brightness-telegram interpretation should not be copied into this API description.

Landmark checks permission, docking, calibration and unchanged active tool/TCP. It settles at a photo position with valid standstill before acquiring geometry. Its computation includes downward-tilt and plane bounds and rejects non-rigid transforms. It is a specific calibrated geometry path, not a generic vision localization engine.

ChangeTool stops the old tool, requests external exchange and waits for mounted-tool evidence before native TCP work. The application/changer supplies physical evidence; the skill does not infer a mechanical exchange from elapsed time.

## Interruption support

Interruption is capability-specific. PickAt's `ApprovePausedMotion` requires explicit application validation, a paused parent, a registered paused child and an allowed continuation mode. It calls the robot's correlated resume authorization; approval itself does not resume work. See [recovery](11-diagnostics-and-recovery.md).

Source checks: E4 declarations, `OnDefineResources`, `OnStart`, `OnExecute`; PickAt `BuildTargets`/`OnAcceptParameters`/`SubmitMove`/`ApprovePausedMotion`; Landmark `ComputeFrame`. See [source reference](source-reference.md).
