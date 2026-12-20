# 13 — Simulation, extension and delivery

## Simulation role

`ROBITF_Library/Simulation/UR_RoboDK` contains Python/RoboDK support. The UR path emulates a controller endpoint for Dashboard, PLC-generated URScript and RTDE; the Mecademic path uses an ADS bridge. The simulator models selected controller behavior and feeds PLC observations while RoboDK animates movement.

The supporting guide describes UR listeners on 29999, 30002 and 30004, sampled joints/TCP and command registers. This is a protocol subset, not a firmware-equivalent controller. Sampling, dynamics, stop timing, sensor behavior and physical grip reliability have different limits from real equipment.

Several simulation guides still name V1 `MAIN.Configure_UR_SIM`, tool arrays and adapter symbols. Those paths must not be copied into the current RUNTIME application, which declares `UR_ALPHA`, `GRIPPER` and `PICK`. Simulation support in the repository and a verified current-application simulation configuration are separate claims.

## Point, frame and tool exchange

The exchange utilities manage saved files, RoboDK targets and optional ADS bridges. A file export does not replace the PLC's in-memory point collection until its load path runs. Likewise, a visible RoboDK tool does not establish a synchronized native TCP.

Use matching millimetre/radian pose conventions and calibrated BRF/WRF/CRF transforms. TRF relative movement is different from a stored absolute target. Frame mirroring can leave visible but stale station data after a source loss; visibility does not establish freshness.

These are supporting workflow descriptions from the simulation sources/guides, not a newly recorded end-to-end run.

## Adding functionality

For a new adapter, implement native preparation/publication and feedback behind the common communication contract. Advertise only commands the complete device/adapter/transport path can execute. Return correlated failures and independent current stop evidence. Keep transport reset, native controller reset and work resubmission distinct.

For a new feature/device, preserve lifecycle participation, settings binding and a single cycle owner. Use narrow capability interfaces rather than exposing vendor implementation details to every skill.

For a new skill/procedure, implement validation and accepted snapshots, declare resources, submit/register children and advance on matched successful completion. Supply explicit interruption/continuation policy. The base E3 role is infrastructure; its inherited default workload implementation fails until behavior is provided.

The thesis's Stäubli and SlowPull examples explain useful extension roles, but their V1 signatures/skill registration must be rewritten before reuse with V2.

## Library delivery

Source PLC projects, exported `.library` files and the versions installed/resolved by the application are separate artifacts. The current application uses library placeholders, so editing library source does not itself update the consumer's resolved binary.

`Update-ROBLIB-v3.ps1` and its guide describe project discovery, dependency ordering, export and installation. `-PlanOnly` inspects the plan; version bump/export/install are distinct from PLC activation/download. EventLogger event definitions and matching interface/DUT versions also belong to the consuming configuration.

After interface/DUT changes, rebuild compatible libraries and consumers and regenerate client symbols as required. No export, installation or activation was performed while writing this documentation.

## Capability evidence and open boundaries

| Area | What this documentation establishes |
| --- | --- |
| Component, motion, execution and diagnostic mechanisms | Source paths and contracts inspected in the current local files |
| Standard E4 skills | Implemented sequences and interface prerequisites; current application integrates PickAt |
| CELL | Library project and coordination source; absent from inspected application integration |
| V1 demonstrator | Valid historical setup; V2 multi-device/process integration pending |
| Simulation | Repository bridge/exchange mechanisms and documented limits; no new live acceptance result |
| Hardware/build readiness | Not established by source inspection or this writing task |

Future work such as general trajectory blending, broader kinematics, force control and perception-driven route planning needs explicit capabilities and validation. Existing camera/explicit-target contracts can provide inputs to such work; they do not establish autonomous approach planning.

A useful validation record identifies source/binary versions and captures request, execution/native IDs, current feedback and result. Stale completion, zero-distance moves, competing owners, invalid geometry, stop loss/timeouts and partial resource failure deserve targeted scenarios. Historical test totals should retain their original baseline rather than being presented as present test evidence.

Source checks: simulation file inventory and guides; executable/adapter extension points; project references; library-update guide. See [source reference](source-reference.md).
