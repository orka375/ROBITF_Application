# 06 — Tools and reusable features

## Tool identity and TCP

A registered tool is available for selection. `TOOL` identifies the configured selection; active-tool state records the accepted selection. Neither reference alone proves what is physically mounted.

`SelectTool()` acknowledges a commissioned physical mounting and controller TCP. It requires robot `READY`, confirmed stop, no pending TCP operation and `bPhysicalToolConfirmed`. A nonzero tool must report `TCPReady()`. This method does not send a native SetTCP command.

`SynchronizeTCP` and the reserved `SetToolTCPCommand` path perform correlated native configuration. TCP synchronization remains false while pending or when the configured/active reference no longer matches. Manipulator command validation blocks ordinary commands when synchronization is missing.

`TOOL = 0` explicitly represents the bare flange. `SelectTool` can acknowledge it under the same commissioning prerequisites; the application must actually establish a zero-offset controller TCP. A configured nonzero tool is not silently converted to a bare flange. Gripper outputs still require an appropriate confirmed tool.

The current application always binds its gripper as `TOOL`, so library support for a bare flange does not select tool-free operation in that application.

## Gripper and part evidence

The robot-output gripper binds to the robot command path. The application supplies grip/release and actuator-stop feedback. The gripper output reservation and native command identity are managed by V2, rather than manually assigned motion tokens.

Grip position and part presence answer different questions. PickAt can require independent valid object evidence; the application currently enables that requirement. A closed gripper alone is insufficient to establish a successful pickup.

## PointManager

`FB_F2_PointManager` stores ten point slots and an independent edit record. Its APIs cover creation, selection, named/ID lookup, editing, touchup, snapshot exchange and save/load. Device helpers convert live pose into the point frame before teaching/movement.

The file service is asynchronous and serviced separately from ordinary lifecycle work. It uses candidate storage for loading and exposes database readiness, edit state, unsaved changes and persistence failures. Editing a record, saving a file and reloading the live collection are separate operations.

The existing point editor supports six stored joint angles in radians, explicit seed validity, three movement modes and a separate measured-joint display. Capture requests copy a coherent stationary pose/joint record into the active edit. Save and Cancel remain explicit. Pose-only teaching invalidates old joint data. The PointManager file schema preserves joint metadata; legacy Cartesian records load with unavailable joints and automatic mode.

The application owns directory/filename settings. A live path change must respect pending file transactions and unsaved work. PointManager is a bounded point store, not a collision or reachability validator.

## Jogging

Jog consumes manual directions or HMI hold state, requests motion authority and issues supervised movement. Cartesian translation uses `MoveLRelativ` with linear dynamics. In the current code, orientation-only Rx/Ry/Rz steps switch to `MoveJRelativ` and use angular velocity/acceleration. This differs from older review material that described all six directions using linear dynamics.

HMI jogging requires authorized control and a changing heartbeat. Freshness expires at 500 ms in `ServiceCycle`; a released hold rearms the HMI jog path. Parameter/Stop/custom-frame commands use request-ID admission separately from the hold heartbeat. Losing hold/permission or changing direction invokes interruption handling rather than granting a new owner automatically.

## Safety-input feature and pallets

`FB_F2_RobotSafety` evaluates stop inputs and up to sixteen registered persistent BOOL signals with required values. It publishes permission and failed-condition information. This standard PLC feature consumes safety-related indications; independent protection remains outside it.

`FB_F2_PalletManager` reserves a calculated position by owner/placement ID. Matching repeated reservations return the same target. `ConfirmPlacement` advances the count only with a matching reservation, active lifecycle, verified placement and remaining capacity. Repeating the same completed confirmation does not increment twice. This feature manages positions/counts, not robot trajectories.

Source checks: manipulator `SelectTool`/`TCPIsSynchronized`/`ValidateCommand`; PointManager declaration; Jog `ServiceCycle`/`PrepareCartesianStep`; Safety declaration; PalletManager reservation/confirmation. See [source reference](source-reference.md).
