# 02 — Component runtime

## Lifecycle and workload are separate

A component lifecycle describes availability of a service. An execution describes one workload accepted by that service. For a skill, component state `EXECUTING` means that its service is active and can accept `StartExecution`; it does not mean that a pick is in progress.

The base component progresses from `UNAVAILABLE` through `INITIALIZING` to `NOT_READY`. Valid configuration and readiness checks allow `READY`. An accepted Start requests `STARTING`, followed by `EXECUTING` when transition conditions allow it.

Stop leads through `STOPPING`; `ConfirmStopped()` is required before `STOPPED`. Fault processing enters `FAULTED`. In the base path, Reset moves `FAULTED` or `STOPPED` to `RECOVERY_REQUIRED`; Recover initiates `RECOVERING`. Successful recovery and stop confirmation return to `NOT_READY`. Readiness is evaluated again. This path does not automatically restart work.

Executable behavior adds pause and execution-specific handling through the same component framework. Do not use the simplified base path as a complete state diagram for every derived block.

## Transition contributions

`FB_U_TransitionManager` stores up to 16 `I_StateParticipant` references. It aggregates votes with this priority:

| Votes | Result |
| --- | --- |
| Any Deny | Deny |
| No Deny, at least one Wait | Wait |
| All Allow | Allow |

The first denial is retained. An unknown decision is converted into a denial, and a denial without text receives a diagnostic. A later Allow cannot erase a blocker.

Participants update observations and contribute transition and state hooks. The host owns the state machine. A feature's local lifecycle remains separate from its contribution to the host.

## Cycle context

`FB_0_Component.Cyclic` requires valid setup, a nonzero new cycle ID, the component's own ID in `nHostId`, and positive `tCycleTime`. It also rejects reentrant entry. Duplicate or invalid contexts return without normal lifecycle processing.

The cycle stores its context, updates participants, processes the active request/fault, observes derived lifecycle behavior, dispatches state execution and publishes HMI status. Base lifecycle requests have a 30-second timeout in this implementation. This timer is independent of execution and native-command timeouts.

`nHostId` is the component being serviced. It is not necessarily the configured `nCycleOwnerId`: in the application, owner 1 services robot 100 using host ID 100.

## UR service order

`FB_A4_Robot_UR.ServiceCycle` first validates its own context, calls `UR_TRANSPORT` with the communication output, copies transport feedback to `UR_COMM`, services communication with its own host ID, and then services the inherited device behavior.

The motion-device service consumes communication status, unit/motion feedback and independent motion evidence. It supplies that evidence to `MOTION`, services configured features and file work, handles commands/stops and runs the component lifecycle. Disconnection invalidates motion feedback and clears any inferred stopped flag.

This order makes controller observations available before device permission and execution decisions. It is an explicit calling contract, not an effect of interface binding.

## Setup and lifetime

Setup establishes identity and ownership. Feature/participant registration and dependency binding establish the structure used by later cycles. A successful setup report proves neither connection nor readiness.

Keep settings, interface targets and registered signal storage in long-lived application/FB memory. Rebinding or Online Change can affect those addresses. References must remain valid for the entire period of use.

Source checks: `FB_0_Component.Cyclic`, `FB_U_TransitionManager.Evaluate`, `FB_A4_Robot_UR.ServiceCycle`, `FB_D2_MotionDevice.ServiceCycle`. See [source reference](source-reference.md).
