# 03 — Settings, snapshots and requests

## Application-owned settings

The application holds typed settings records; the library holds pointers to them. The UR application binds `SET_UR_ALPHA` through `UR_ALPHA.SET_UR`. The wrapper derives its inherited robot settings view and binds both communication and transport to the same `COMM` subrecord.

Each inheritance layer binds its immediate parent view. Motion-device settings also contain separate `MOTION`, `SAFETY`, `PM` and `JOG` records. Consequently, enabling automatic configuration on the outer robot settings does not automatically change every feature's `bAutoConfigure`.

```iecst
// Excerpt of the current application's binding pattern.
UR_ALPHA.SET_UR := ADR(GVL_SETTINGS.SET_UR_ALPHA);
GRIPPER.SET_GR := ADR(GVL_SETTINGS.SET_GRIPPER);
PICK.SET_E := ADR(GVL_SETTINGS.SET_PICK);
```

These bindings do not copy all settings each scan. Bound fields are read by their consumers. Not every change takes effect at the same moment: active connection state, native TCP transactions and execution snapshots have their own boundaries.

## Draft values and accepted work

`PICK.Param` is a draft input. `FB_E4_PickAt.OnAcceptParameters` copies it into `_runParam`, captures dependency references and builds the accepted targets. It also snapshots whether object evidence is required. Live application permission and object feedback remain observations used during execution.

Changing the application's draft target while a pick is running therefore does not redirect its accepted target. Losing live permission can still interrupt it. This distinction lets an operator prepare the next run without changing the current run's command meaning.

## Request identities

| Identity | Purpose |
| --- | --- |
| Component ID | Stable identity within the application's component namespace |
| Caller ID | Client/application authority requesting work |
| Component request ID | Correlation of Config/Start/Stop/Reset/Recover |
| Execution request ID (`ULINT`) | Correlation of workload submission/control |
| Execution ID | One accepted run of an executable/device operation |
| Context ID | Shared root/child resource and workflow context |
| Native command ID | One controller-facing command |
| Stop sequence | A distinct stop transaction and its evidence |

`ST_ExecutionRequest` contains `nRequestId`, `nCallerId`, `nCallerExecutionId` and `nContextId`. Root calls supply zero caller-execution/context together. Child calls supply both. `StartExecution` rejects a mismatched pair.

An accepted root execution receives a context derived from component identity and a local counter. This provides identity within the live PLC namespace; it is not a persistence/restart reconstruction mechanism.

## Acceptance and completion

An accepted receipt means the receiver admitted the request. Later cycles acquire resources, run actions and publish terminal status. Check the matching execution ID and result before continuing dependent work.

The executable stores bounded histories: 16 result/status entries and 64 receipts, with 32 caller tracking slots. Request replay handling retains the meaning of stored calls and rejects incompatible reuse. Exhausted identifiers are rejected rather than wrapped into previously used identities.

For a newly rejected invocation, read its returned `stError` or synchronous diagnostic output. Looking up a reused historical ID can still return the genuine earlier accepted operation.

Source checks: UR `BindSettings`; executable declaration and `StartExecution`; PickAt `OnAcceptParameters`; application initialization. See [source reference](source-reference.md).
