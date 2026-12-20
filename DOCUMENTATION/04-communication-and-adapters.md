# 04 — Communication and native adapters

## From a device request to controller feedback

The common communication layer supervises connection, configuration, feedback freshness, commands and recovery. A native adapter implements controller-specific hooks; transport performs protocol/driver work.

The UR wrapper exchanges `UR_COMM.stNativeOut` and transport `stFeedback`. Communication then calls hardware-update/read hooks, evaluates freshness and reads native command status. Native status is invalidated when the controller is disconnected or feedback is stale.

When a matching native command reports failure, the communication cycle retains its native reason before lifecycle/error reactions run. This preserves the cause rather than replacing it with a later generic loss-of-readiness message.

Connection alone is insufficient for dispatch. Configuration, fresh feedback, native controller readiness, authority and recovery state also constrain command acceptance.

## Declared native command support

The following table is taken from `HW_SupportsCommand`. It describes adapter declarations, not a hardware acceptance record.

| Adapter | Declared commands |
| --- | --- |
| UR | `MoveJJoints`, `MoveJ`, `MoveL`, `SetTCP`, `SetDO`, `ReadDI`, `SetToolDO`, `ConfigureToolOutput` |
| Mecademic | `MoveJJoints`, `MoveJ`, `MoveL`, `SetTCP`, `Homing` |
| Beckhoff axis | `MoveL`, `MoveJ`, `MoveJJoints`, `MoveLRelativ`, `MoveJRelativ`, `Homing` |
| XENAX | Inherits the Beckhoff adapter support query; native reference action uses `JS_MC_Reference` |
| Baumer camera | `Measure`, `SwitchScene` |

The effective public capability is the intersection of device validation, target resolution, adapter support, native encoding and runtime permission. For example, `FB_D3_Axis.ValidateCommand` accepts only `MoveL`, `MoveLRelativ` and `Homing`, despite its adapter's broader query.

Relative robot movement can be resolved above the adapter into an absolute target; the absence of a relative opcode in the UR table does not by itself eliminate public relative motion. Conversely, an enum member does not prove that every device supports it.

## Feedback dimensions

| Observation | Question answered |
| --- | --- |
| Connection | Can the transport exchange data? |
| Controller status | Is the native controller operational/ready? |
| Command status | What happened to the identified command? |
| Motion status/evidence | Is movement observed, and is standstill supported by current evidence? |
| Stop status | What happened to the identified stop transaction? |
| Recovery status | Is unresolved work or an error plan blocking continuation? |

A stale native completion cannot complete a new command. Likewise, a component fault state does not establish that physical motion has ended.

The library includes these vendor implementations; the current application binds the UR path only. The thesis's Stäubli/uniVAL example remains extension material, not evidence of an adapter delivered in this inspected library tree.

Source checks: communication `ServiceCycle`/`SupportsCommand`; five adapters' `HW_SupportsCommand`; axis `ValidateCommand`; UR wrapper. See [source reference](source-reference.md).
