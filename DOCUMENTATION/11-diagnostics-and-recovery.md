# 11 — Diagnostics, stopping and recovery

## Messages and conditions

Runtime `Trace`, `Info`, `Warning`, `Error` and `WriteTagged` publish EventLogger information. A runtime Error message does not itself create a retained component fault.

Component diagnostic methods register identifiable conditions. `ReportDiagnostic` and `ReportDetailedDiagnostic` escalate Critical unconditionally; Error requests fault handling unless `OnRecoverableDiagnostic` handles it. Info/Warning can remain active without that automatic fault reaction.

The messenger retains a bounded sixteen-entry registry with activation, resolution, acknowledgement and recurrence identity. A resolved condition and an acknowledged condition are different states. The registry is a current/recent snapshot rather than a permanent audit archive.

`ReportDetailedDiagnostic` carries native identity and cause references. A parent can preserve the originating child diagnostic, rather than making a generic parent error the only explanation.

## Rejections are invocation results

Actions expose structured errors through synchronous outputs, receipts and retained results. Read `eCode`, numeric detail and message together. The code commonly records the first failed prerequisite and forwards lower-layer details. A rollback/release problem is a separate consequence, not a reason to erase the initiating error.

For example, a motion request can pass application permission, fail native dynamics validation and return that native reason to the skill. Reading an old `bLastAccepted` or looking up an earlier reused ID is insufficient to explain the new attempt.

The [Library and App error-code reference](fehlercodes.md) maps EventLogger diagnostics and numeric result codes to their PLC sources. The [diagnostic branch inventory](docs/diagnostic-branch-inventory.csv) provides additional API and branch context.

## What proves a stop

`FB_D2_MotionDevice.PollStop` requires a matching communication request result and a new matching stop sequence. Successful stop confirmation also requires valid stop feedback, standstill verification, finalized stop progress, stopped motion status and valid motion evidence.

Thus neither request acceptance, native transmission nor a software FAULTED state proves physical standstill. Disconnected/stale feedback makes motion unknown. The device has a separate 30-second stop-confirmation timeout; expiry reports a fault, not a successful stop.

Stopping can retain a functional inhibit after physical termination. A deliberate recovery/rearm path determines when new work becomes eligible. Do not equate releasing a jog button with unconditional clearance for another workflow.

## Reset and recovery

| Action | Meaning |
| --- | --- |
| Acknowledge diagnostic | Record that the operator/client saw that instance |
| Resolve diagnostic | Record that the corresponding condition cleared |
| Reset communication | Reset/reconcile transport state under its own rules |
| Reset controller fault | Request a native controller action |
| Component Reset/Recover | Progress the component recovery lifecycle |
| Application lifecycle rearm | Re-enable application startup tracking after checks |
| Resume/new execution | Explicitly authorize subsequent production work |

These operations have different prerequisites. None should be substituted for another by setting a status field directly.

Interrupted motion retains command and execution context. A relative displacement cannot safely be replayed as though no movement occurred. PickAt's paused-motion approval targets the identified robot child/native command and requires explicit application path/part/process validation. Fresh evidence and Resume remain separate requirements.

Software stopping and these checks support operational coordination. Independent machine protection and its reset conditions remain outside the standard-control framework.

Source checks: component report methods; Messenger acknowledgement; motion-device `PollStop`; PickAt approval; application rearm/control methods. See [source reference](source-reference.md).
