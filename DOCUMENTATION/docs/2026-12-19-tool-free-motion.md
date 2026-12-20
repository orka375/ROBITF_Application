# Motion without a mounted tool

`TOOL = 0` represents a bare robot flange. A registered tool may remain in the
registry without being mounted. A configured nonzero `TOOL` is never silently
treated as an empty flange merely because no active tool has been selected.

## Commissioned flange TCP

Before commissioning acknowledgement, independently verify that no tool is
mounted and that the actual controller TCP is the flange (zero offset). Set
`TOOL := 0` and supply `bPhysicalToolConfirmed := TRUE` only while this remains
true. With the robot READY and confirmed stopped, call `SelectTool()` and check
its result. It acknowledges the flange TCP; it does not transmit a SetTCP command.
`GetActiveToolId()` returns 0 and `TCPIsSynchronized()` returns TRUE.

For an owned execution resource at standstill, `ConfirmReservedTool(grant, 0)`
provides the equivalent acknowledgement. Its confirmation input includes the
actual flange TCP, just as it does for the commissioning path.

## Native TCP configuration

`SynchronizeTCP(commandId, motionToken)` with `TOOL = 0`, or
`SetToolTCPCommand(request, 0)` with an authorized resource grant, sends a zero
TCP offset through the existing correlated command path. Wait for successful
completion and TCP synchronization before submitting another movement.
`TCPCommandConfirmedForTool(0)` reports that correlated native confirmation.

Movement admission requires the same confirmed TCP state for a mounted tool and
for the bare flange. Missing confirmation, pending TCP configuration, or a tool
reference change blocks commands. Gripper output still requires a nonzero,
confirmed active tool. Existing motion limits, leases and stop interlocks apply.

The Application still binds GRIPPER to TOOL and has gripper-dependent startup
conditions. It must explicitly choose the bare-flange configuration for tool-free
operation; this library change does not switch a running application to that mode.
