# 07 — Executions, sequences and resources

## Workload admission

`FB_E1_Executable.StartExecution` first applies request correlation. It rejects active/unfinished cleanup, an unconfigured or inactive service, invalid caller/context pairs, exhausted identity space, invalid parameters or failed snapshot creation. Acceptance allocates an execution ID and enters execution state `ACCEPTED`.

Resource acquisition and `OnStart` follow in cyclic processing. Therefore an accepted receipt can still lead to a startup failure. Only after these checks does the workload enter `EXECUTING` and call its actual behavior.

![Workload admission and execution](figures/execution-01-workload-admission.png)

The execution states include `PAUSING`, `PAUSED`, `RESUMING`, `ABORTING`, `FAILING` and `RECOVERING`, as well as terminal outcomes. These are execution states, distinct from the component states described in chapter 02.

`ST_Settings_Execution` defaults acceptance, pause, resume and abort deadlines to 30 seconds. Its execution timeout defaults to zero; concrete skill step timeouts still impose their own bounds. These timers should not be conflated with communication or component lifecycle deadlines.

## Sequences and child work

`FB_E2_Sequence` adds numbered steps, first-scan detection, step time, attempts, checkpoints and up to sixteen registered children. A step can submit a child once, register its receipt and wait for its identified result on later scans.

`NewRequest`, `RegisterExecution` and `WaitForExecution` form the common pattern. Register rejected submissions too: the sequence base can then apply failure handling consistently. Do not replace correlated child status with a global Done flag.

`WaitForAll`, `AnyExecutionFailed` and active/resolved-child queries support coordinating more than one child. This permits application-defined sequential and concurrent workflows. It does not supply a general queue or automatically create production tasks.

The E3 Skill, Procedure and Process classes inherit this mechanism unchanged. A concrete workflow supplies its own `OnExecute` and child selection. Procedures/processes remain externally scheduled unless a verified owner explicitly services them.

## Resource authority

An executable declares resources in `OnDefineResources`. Acquisition considers stable resource-ID order and passes root/child execution context to each resource. Failure enters execution failure handling rather than allowing ordinary work without its required grants.

`FB_U_Resource` validates reservation and granted caller/execution identities. Delegation transfers current authority to a child and stores the parent chain, with a maximum depth of eight. It rejects ownership cycles. Releasing a delegated grant restores the preceding owner; releasing the root returns the resource to FREE.

Device resource bridges impose additional motion/actuator conditions. A generic reservation record cannot establish standstill. The workflow must retain authority while dependent operations remain unresolved and handle failed release/rollback explicitly.

## Extending execution

Use the base's validation/snapshot hooks for run data, resource definitions for equipment needs, and sequence helpers for child work. The base `OnExecute` explicitly fails with “No execution implementation provided”; merely instantiating an E3 role is not a usable application process.

Archived descriptions of `FB_StandardOperation` and runtime-owned skills do not identify the current public implementation. In the current skills, robot/gripper/camera operations are submitted through capability interfaces and registered as child executions.

Source checks: executable `StartExecution`/`OnLifecycleObserved`/`AcquireResources`; sequence declaration and method inventory; E3 declarations; resource delegation/release. See [source reference](source-reference.md).
