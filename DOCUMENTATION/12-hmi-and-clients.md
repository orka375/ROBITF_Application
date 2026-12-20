# 12 — HMI and external-client contracts

The PLC exposes status and request structures. A client reads snapshots, edits draft parameters and submits authorized commands. It should not reproduce the PLC lifecycle or infer command success from a write completing.

## Mailboxes

Component `HMI_COMPONENT_S/C` carries lifecycle status/control. `HMI_EXECUTABLE_V2_S/C` carries execution controls and results. Features such as Jog and PointManager add typed mailboxes. `HMI_MESSENGER_S/C` carries diagnostics and acknowledgement.

Status includes acceptance and diagnostic correlation. A client must match the returned request identity to its attempt before showing success/failure. Request IDs must be fresh in the receiver's domain; executable IDs remain `ULINT` and must not be truncated to the component mailbox's width.

Jog parameter, Stop and custom-frame commands pass `HMI_NewRequest`. Jog hold authorization also uses a heartbeat. Supplying one does not replace the other. Client release/disconnection handling must cooperate with the PLC timeout/hold mechanism.

Executable control checks ownership of the active run. Selecting another item on a screen cannot transfer the existing run's authority.

## Diagnostic acknowledgement

Acknowledgement uses a fresh snapshot's component ID, diagnostic instance ID, revision and session pair. `FB_U_Messenger.AcknowledgeInstance` rejects zero instances, stale revisions, mismatched/zero sessions and entries no longer retained.

The client submits payload before triggering acknowledgement, then waits for the matching request response. On rejection, refresh/reselect the intended diagnostic rather than replaying a stale slot index.

## Application exports

The current application marks robot, gripper, PickAt and runtime diagnostic/status data for OPC UA export. GVL status is read-only where declared; its acknowledgement command structure is read/write. Attributes indicate the intended symbol surface, not proof of a configured live server or external connection.

ADS/OPC UA clients must use symbols/types from the matching application build. Changed DUT fields or string widths can invalidate cached schemas and bindings. The library/application sources do not establish a working version of every external HMI control.

The separate TwinCAT HMI repository and archived native PLC VIS are different implementations. The latter's style/layout proposals are not a description of the present application HMI. This manual covers the PLC contract; detailed screen construction belongs to the HMI's own documentation.

Source checks: component HMI methods; executable HMI declaration; Jog `HMI_ReadControl`/`ServiceCycle`; Messenger `AcknowledgeInstance`; application export attributes/`ServiceDiagnostics`. See [source reference](source-reference.md).
