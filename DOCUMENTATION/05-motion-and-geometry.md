# 05 — Motion, geometry and authority

## Frames and target meaning

The library distinguishes robot-base (BRF), world (WRF), custom (CRF) and tool (TRF) frames. A pose is meaningful only with its frame and orientation convention. PLC Cartesian data uses millimetres and roll/pitch/yaw radians; native adapters convert to controller representations.

`FB_U_FrameManager.FrameInBase` returns identity for BRF, the inverse configured world/base transform for WRF, and the configured base/custom transform for CRF. It rejects unavailable transforms and absolute TRF conversion.

For relative TRF movement, `ResolveRelativeTarget` multiplies the current TCP transform by the displacement transform. In BRF/WRF/CRF, translation is rotated into base axes and orientation is applied about the current TCP. It does not orbit the TCP around the selected frame's origin. Finite-value and transform checks reject invalid geometry.

## Motion forms

`MoveL` requests Cartesian linear movement. `MoveJ` requests joint-interpolated movement to a Cartesian target. `MoveJJoints` specifies joint coordinates. Named HOME/SAFE requests load configured points and resolve to the device's named movement form; they are distinct from native axis homing.

A device command passes through admission, parameter construction, target/dynamics validation, adapter support and dispatch. Accepted device operations receive an execution ID and retain the resolved command snapshot.

`ST_StoredPoint` and `ST_Target` also carry six joint angles in radians, explicit availability and `E_JointTargetMode`. Automatic mode uses the Cartesian endpoint. PreferStored keeps that endpoint and uses the angles as an IK seed on UR. ExplicitJoints selects an absolute `MoveJJoints` endpoint. Unsupported hints and invalid joint references are rejected. See [Joint points, teaching and MoveJ](15-joint-point-exchange-status.md). A Cartesian endpoint alone does not specify every robot link's posture or establish clearance along the path.

## Dynamics and limits

Zero-valued velocity/acceleration can be filled from motion defaults during resolution. Explicit nonzero values remain subject to checks. The current application chooses linear defaults of 25 mm/s and 100 mm/s², and joint defaults of 0.1 rad/s and 0.2 rad/s².

UR transport settings are in native units: its defaults include 0.025 m/s linear velocity, 0.1 m/s² acceleration, 0.1 rad/s joint velocity and 0.2 rad/s² joint acceleration. These are separate from feature setter ranges and software joint bounds. A feature accepting a value does not prove transport will accept it.

The application binds `UR_COMM.pGlobalSpeedOverride` to its global percentage. CELL additionally supplies a minimum-of-cell/device/execution calculation, but that value needs application propagation. A percentage displayed by a client is not evidence that every adapter applies it identically.

## Motion leases and execution grants

`FB_F2_MotionManager.AcquireMotion` supports Skill, Jogging and ManualCommand owners. It requires active manager service, valid current-cycle evidence, no inhibit and a nonzero owner. A new lease requires confirmed stationary evidence. Competing owners are rejected; the same matching owner may retrieve its existing token.

Execution resource grants carry resource, reservation, caller, execution and context identity. They coordinate workflow ownership. Motion tokens govern device motion admission. Device resource bridges connect these mechanisms; neither should be fabricated by application code.

Stopping can inhibit new commands while an existing reservation is retained. Release requires the applicable physical/child termination checks, not merely a terminal software label.

Source checks: frame manager `FrameInBase`/`ResolveRelativeTarget`; motion device `ResolveCommand`/`SubmitExecutionCommand`; motion manager `AcquireMotion`; current settings. See [source reference](source-reference.md).
