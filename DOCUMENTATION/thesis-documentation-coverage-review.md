# Documentation-to-thesis coverage review

**Subsequent work:** [The thesis content update](thesis-content-expansion.md) addresses the corrections and expansions below. This review preserves the findings against the earlier input snapshot; it is not the current remaining-work list.

The thesis covers most of the documentation's core concepts. It does **not** need another general architecture chapter. The main work is to correct a few inconsistent descriptions, finish the extension chapter, and expand the reference material that a TwinCAT user needs to apply the architecture.

This is a topic-level comparison of `ROBITF_Application/DOCUMENTATION` with the active thesis rooted at `Masterproject2/00_Documentation/thesis/robotinterface.tex`. The inventory contains the 69 Markdown files present before this review, including `docs/Archiv` and its `vis` subfolder. Archived conversations were used for topic discovery and design rationale, not as specifications of implemented APIs. Figure briefs were checked for their technical subjects; this is not a visual audit of every PNG/SVG. Generated JSON, CSV and scripts were inventoried as supporting artifacts, not treated as additional thesis prose.

The active inclusion graph contains 47 TeX files. Three discussion drafts and the archived Chapter 2 are outside that graph and do not count as text present in the thesis. Existing review notes were cross-checked against the current TeX; their claims that a change was completed were not accepted on their own. Selected library and application sources were checked to resolve the direct-call, identity, tool-feedback, ChangeTool and recovery questions. This is not a complete current-code verification of every assertion in the notes.

No thesis, PLC or HMI source was changed. No compilation, PDF generation, simulation, library installation or hardware operation was performed. A [machine-readable inventory](thesis-documentation-coverage-inventory.json) records the input fingerprints and static findings. The [file-by-file checklist](thesis-documentation-file-coverage.md) maps every input Markdown file to its thesis treatment.

## Corrections to make first

### 1. Chapter 5 and the extension part of Appendix B still teach older APIs

**Priority: high. Classification: outdated instructions, rather than a missing topic.**

The need is already recorded in [the remaining-chapters review](thesis-remaining-chapters-review.md). It is still present in the actual text:

- Chapter 5 uses `FB_2_UNIT_MANIP`, `FB_2_COMM_STAUBLI`, `CYCLIC_MANIP`, `ITF_CUSTOM_COMM`, `Execute()` and pointer command reports.
- SlowPull uses `BorrowMotionAuthorization`, robot skill slots and the earlier HMI selected-skill reference model.
- Appendix B retains those patterns and removed base settings such as `bAutoConfigure`, `nMaxAutoRecoveryAttempts` and `tAutoRecoveryRetryDelay`.
- The migration warning at the start of `05_extending.tex` and the corresponding Appendix B warnings are TeX comments. A thesis reader will not see them.

Evidence: [robot specialization](../../Masterproject2/00_Documentation/thesis/content/05_extending/02_robot_specialization.tex), [SlowPull](../../Masterproject2/00_Documentation/thesis/content/05_extending/03_slowpull_skill.tex), [Appendix B](../../Masterproject2/00_Documentation/thesis/content/appendix_application_reference.tex), starting at `Complete Stäubli application configuration` (line 473 at review time).

**Required change:** either develop one coherent current adapter/skill example, or visibly present the existing example as an earlier design and explain the work needed to port it. A current SlowPull explanation should follow parameter acceptance, resource declaration/delegation, one PickAt child receipt, matching completion, subsequent movement and interruption cleanup. Updating class names alone would not fix the execution model. The adapter example must explain the current device/communication/transport boundaries and correlated command and stop feedback.

Four unresolved references remain in these extension sections: three uses of `sec:architecture_commands` and one of `sec:architecture_results`. Repair them with the surrounding examples; do not use aliases that make an old API appear current.

### 2. ChangeTool still includes a removed changer axis

**Priority: high. Classification: contradiction with the later implementation note.**

[The settings/feedback/ChangeTool note](docs/2026-12-20-settings-feedback-toolchange.md) says that ChangeTool reserves and moves only its robot; axis interfaces, points, velocities, permissions and axis-zone requests were removed. The current skill's resource definition also requires only its robot resource.

In contrast, [Section 2.8](../../Masterproject2/00_Documentation/thesis/content/02_architecture/08_skill_capabilities.tex), line 158, still says: “ChangeTool coordinates the robot, a changer axis and the tool blocks.” The later paragraph still attributes movement-zone requests to the skill.

**Required change:** describe the robot-only route, physical exchange evidence and TCP handshake. Preserve the distinction between an external mounting confirmation and a successful TCP command. Check the C2-33 caption/figure brief against the new description. General cell zone arbitration can still exist, but should not be described as a removed axis API of ChangeTool.

### 3. The architecture chapter retains an obsolete application-rearm path

**Priority: high. Classification: residual application description.**

[The application recheck](robitf-app-text-recheck.md) explicitly removes the earlier startup tracking, lifecycle monitoring and rearm groups from the current application description. Section 2.10 and Chapter 3 now follow the GVL/process application.

However, [Section 2.11](../../Masterproject2/00_Documentation/thesis/content/02_architecture/11_diagnostics_and_recovery.tex), lines 130–135, still states that “In the application, rearm checks…” and then clears a startup-tracking failure. The current MAIN has no corresponding rearm/lifecycle-monitoring methods. The recovery table also lists application rearm without explaining whether it is a generic option or an implemented application action.

**Required change:** replace the concrete claim with the actual CELL/component/process recovery and starting-state confirmation used by ROBITF_APP. If rearm is retained as a general architectural term, label it as an application-specific policy, not a supplied control of this application. Appendix D's reference to a separate cell application should also be updated or identified as historical context.

### 4. Optional tool sensors are covered in Chapter 3 but not consistently in Chapter 2

**Priority: medium. Classification: partial coverage and inconsistent qualification.**

[The optional-feedback note](docs/2026-12-20-tool-feedback.md) and [the later combined update](docs/2026-12-20-settings-feedback-toolchange.md) distinguish three capabilities: `bHasGripFeedback`, `bHasReleaseFeedback` and `bHasPartFeedback`. All default to TRUE. An invalid installed sensor must not be treated as an absent sensor. Sensorless robot actuation still needs correlated native success.

Chapter 3 already explains this accurately, including the unmapped PickPlace part inputs, and Appendix B explicitly names `bHasPartFeedback`. This is **not a wholly missing subject**.

The missing part is a reusable explanation in [Section 2.6](../../Masterproject2/00_Documentation/thesis/content/02_architecture/06_tools_and_features.tex), and consistent qualification of the gripper/object prerequisites in Section 2.8 and Appendix A. The two position-sensor setting names do not occur in the active thesis text.

**Useful expansion:** add a small table with the three flags, defaults, installed-sensor requirements and absent-sensor completion rules. Explain how an installed opposite-position sensor must agree. Distinguish a successful configured sensorless operation from an independent measurement of a held part. Link the skill descriptions to this table rather than repeating it.

Do not report the example application's part-feedback integration point as undisclosed: Sections 2.10 and 3 and Appendix B already identify it.

## Material that deserves expansion

### 5. Direct FB calls are only mentioned briefly

**Priority: medium. Classification: substantially underexplained.**

[The manual-component-call note](docs/2026-12-20-manual-component-calls.md) introduces an additional public calling model. Appendix B currently gives it one short paragraph at lines 57–61. The detailed runtime explanation in [Section 2.2](../../Masterproject2/00_Documentation/thesis/content/02_architecture/02_component_runtime.tex) teaches the explicit `ST_CycleContext` arrangement.

The explicit service-call account remains valid for the current application's chosen arrangement. The gap is the absence of an explanation of the other supported model and its different treatment of composed features.

**Add to Section 2.2 and Appendix A/B:**

- Direct `MyComponent()` calls use task-derived context; the user does not supply a cycle counter, host ID or cycle time.
- In this model the application must arrange the software-feature/communication calls too. The parent does not additionally cycle those components as it does on the explicit service path. Transport helpers remain adapter internals.
- Do not mix direct and explicit calls for one instance.
- One instance belongs to one calling PLC task; duplicate direct calls in one task round are suppressed.
- Custom derived FB bodies must preserve forwarding through `SUPER^()`.
- TIME-based supervision assumes a task period of at least 1 ms; fractional milliseconds are accumulated internally.

A short comparison table and one checked call-order example would be enough. Avoid presenting a speculative startup program as runnable code.

### 6. Automatic identity, OWNER references and their persistence limits are missing

**Priority: medium. Classification: missing mechanism.**

The same manual-call note describes automatic IDs/names from the instance path, optional `OWNER : I_Component`, derived default HMI paths and a separate identity registry. The current component and identity-registry sources contain these mechanisms. Section 2.2 currently describes Setup as assigning explicit identity values, while the HMI reference focuses on the HMI discovery registry.

**Add a short subsection near Setup:** explain zero-ID/empty-name auto resolution, continued support for explicit identity, owner-reference consistency checks and the difference between the identity registry and the HMI registry. Explain that generated IDs are stable within a runtime session but may change after restart if registration order changes. Stored associations should use an appropriate stable key or explicit IDs. Include the 1024-entry bound and rename/Online Change implications in the reference, not the main narrative.

This is particularly useful because users could otherwise confuse automatic identity with automatic scheduling or HMI discovery.

### 7. Automatic communication recovery needs its actual policy stated

**Priority: medium. Classification: missing specific rule within an otherwise covered topic.**

The [later settings update](docs/2026-12-20-settings-feedback-toolchange.md) removes base auto-configuration/retry settings and retains communication-specific `bEnableAutomaticErrorRecovery`. Its policy is at most one automatic reset submission per new fault event, subject to the configured error/recovery policy, without an implicit delay/retry loop. The current communication implementation contains that gate.

Sections 2.11 and 6 explain Reset, Recover, acknowledgement and deliberate restart, but do not explain this automatic-reset policy. The setting name is absent from active thesis prose.

**Add:** a short policy paragraph in 2.11 and one settings-reference row. Explicitly separate automatic reset submission, successful recovery and permission for further production. Remove the obsolete retry fields when Chapter 5/Appendix B are migrated. Do not import the archived proposal's configurable retry manager as an already implemented mechanism.

### 8. The compact API/settings reference requested in the notes has not been created

**Priority: medium. Classification: missing planned deliverable, not missing every API concept.**

[The API/settings prompt](ai-prompt-api-and-settings-documentation.md) requests `API/` pages and a new thesis appendix `appendix_api_settings_reference.tex`. Neither existed among the reviewed inputs; `robotinterface.tex` includes only the existing appendices A–D.

The thesis already has useful application and HMI-registry examples in Appendix B. What it lacks is a compact lookup reference covering important public methods and settings across Alpha, Gimatic, PickAt/PickPlace, PointManager, PalletManager, CELL and P_DEMO.

**Recommended scope for the thesis:** common lifecycle/request method signatures, required bindings, return meaning, important settings and operational prerequisites. Use tables with:

`Field | type/unit | library default | application value | dependency | when effective`

The last column is essential: accepted run parameters are copied, some settings are applied during configuration, connection endpoints have connection boundaries, and some defaults are read for a later command. Section 2.3 explains the principle but not enough concrete cases to serve as an integration reference. Keep the exhaustive method catalogue in external Markdown; the thesis does not need to reproduce the entire library.

The embedded prompts are source material for this review, not instructions to carry out those implementation/documentation projects in this task.

### 9. Timeouts, bounded histories and capacities need a small reference table

**Priority: medium. Classification: scattered or incomplete reference coverage.**

The runtime, execution, rejection-diagnostic and cell notes distinguish component, command acceptance/start/execution, pause/resume/abort, stop-confirmation, recovery, cell-operation and jog-heartbeat timing. The thesis explains several individual cases, especially the 500 ms heartbeat and 30 s device stop-confirmation timeout, but does not give the reader one place to compare them.

Likewise, the notes describe bounded result/receipt histories, caller tracking, participants, child registrations, delegation depth, points and registry capacity. The thesis covers some limits explicitly and others only as “bounded.”

**Add to a reference appendix:** timer purpose, setting/source, default, completion condition and timeout consequence. List the important storage limits and what eviction/exhaustion means. Recheck exact constants before writing the table. Explain why absence from retained result history is not proof that work never ran. Keep implementation capacities out of the introductory narrative.

### 10. Point-file interoperability is conceptually covered but lacks a precise format reference

**Priority: medium for a user manual; lower for the main thesis narrative.**

[The joint-point status note](15-joint-point-exchange-status.md) documents `mm_rad_v3`, the semicolon-separated header, joint availability/mode values, legacy inputs and rejection rules. Sections 2.5/2.6/2.13, Chapter 3 and Appendix C already explain joint modes, teaching, invalidation, file reload and preservation of unchanged point associations.

**Add to Appendix C:** the exact current header, one illustrative record, units and validity/mode values, legacy load defaults and the rule that candidate loading validates before replacing the live database. Explain separately which older schema the PLC and Python reader accept. `mm_rad_v3` does not appear in active thesis text.

Optional further details: zero joint angles are legitimate data; validity is not inferred from nonzero angles; multiple turns retain their meaning. Explicitly valid manually entered IK seeds need not be measured pose/joint pairs. These details belong in the reference rather than expanding the movement introduction.

### 11. Diagnostics would benefit from one practical programming/troubleshooting example

**Priority: medium. Classification: practical detail omitted, concepts covered.**

[The Messenger guide](docs/2026-12-17-diagnostics-and-messenger.md) contains exact logging calls, source/group selection, `COMMAND_TRACE`, diagnostic reporting/resolution and EventLogger setup. [The rejection guide](docs/2026-12-19-rejection-diagnostics.md) explains synchronous invocation diagnostics and the distinction from historical results.

Sections 2.11/2.12 already cover runtime logs versus retained diagnostics, severity, causes, recurrence and correlated acknowledgement. Keep that explanation.

**Add to Appendix B or the API reference:** one event-based `MESSENGER.Info` example, one report/resolve diagnostic example, and a compact troubleshooting table. Include missing event catalog/dependency, disabled trace visibility, publication failure and the correct synchronous output for a newly rejected invocation. An old saved result for a reused ID may still describe the earlier real operation.

Do not copy the diagnostic guide's historical implementation/test totals into the thesis as current coverage numbers.

### 12. Validation evidence needs better traceability, not stronger success claims

**Priority: medium. Classification: optional evidence organization, not an absent evaluation chapter.**

Chapter 7 already distinguishes source availability, partial simulation, adapted compiler-check copies and physical acceptance. It correctly leaves several requirements unverified. Chapter 4 also describes the failed/partial pickup evidence. These are represented.

The joint-point and diagnostic notes contain more specific offline test categories than the thesis currently exposes. A compact evidence table would make the assessment easier to audit:

`Capability | evidence type | exact record/revision | observed result | limitation`

For example, separate codec/parser tests, HMI request tests, selected ST-expression evaluations, compiler checks, the partial PickAt run and physical acceptance. Reference the original reports and retain their revision/conditions. Do not rerun or add totals without a new task and matching baseline. Performance/RAM/ADS-load measurements remain absent evidence; the diagnostic notes explicitly identify them as unmeasured.

## Useful but optional additions

| Subject from the notes | Thesis treatment | Recommendation |
| --- | --- | --- |
| FB naming categories and inheritance numbers | Concrete names occur, but the convention is not explained. | A small glossary/reference box would help navigation. Follow actual `EXTENDS`; the naming note itself contains older examples. |
| One-way project dependencies | Seven project responsibilities are explained; dependency rationale is brief. | Add a small checked dependency diagram or paragraph if architecture justification needs strengthening. |
| Why inheritance, composition and capability interfaces are combined | The resulting design is explained; the tradeoff is less developed. | Add a short rationale in Chapter 6 using current classes. The three commented-out discussion drafts do not count as printed coverage and should not simply be re-enabled. |
| Recovery choices and operator guidance | Reset/Recover/Resume and material reconciliation are already covered. | A phase-based operator decision table could make the workflow more usable. Do not present the archived generic recovery planner as delivered. |
| Stop-function catalogue | Chapter 6 covers normal/protective/emergency stops and categories. | Add adapter-specific program/motion/stop effects only if verified; the archived long catalogue does not all belong in this thesis. This review does not revalidate normative clauses. |
| External SCADA handshake | HMI/client contracts and process controls cover the reusable ideas; a live SCADA integration is out of scope. | A short future supervisory request example is optional, not a missing required chapter. |

## Material already represented adequately

- Responsibilities of application, middleware, native controller and independent machine protection: Sections 2.1 and 2.4.
- Component availability versus an individual execution; ordinary transition votes and interruption handling: Sections 2.2 and 2.7.
- Application-owned settings, accepted snapshots, live feedback, receipt/result correlation and stale-result hazards: Section 2.3 and Appendix B.
- Frames, relative-motion interpretation, unit boundaries, MoveL/MoveJ/MoveJJoints and stored joint modes: Sections 2.5/2.6.
- Reservation versus motion authority, delegation, child correlation and resource cleanup: Sections 2.5/2.7.
- The ten standard skills at an overview level: Section 2.8, subject to the ChangeTool/sensor corrections above.
- CELL registration, mode, selection, process start, stop/reset and effective-speed calculation: Section 2.9 and Chapter 3.
- The current process and five procedures, parallel fetch/Delta preparation, five-device handover and placement commit before return: Chapter 3 and Appendix B. Do not restore the obsolete claim that the process is missing or that a priority scheduler drives it.
- HMI registry discovery, relationship metadata, publication/sealing, identity validation, editing/manual-execution separation, full ULINT IDs, heartbeat and acknowledgement: Section 2.12, Chapter 3 and Appendix B.
- Simulation roles, UR versus Mecademic paths, mapping limitations, point/frame/tool boundaries and lack of full-cell acceptance evidence: Chapter 4 and Appendix C.
- Library source/export/install/consumer distinction: Section 2.13. Exact updater switches can remain in the external guide.
- Camera-derived explicit targets and the separate need for calibrated geometry and route planning: Chapter 6.

## Archived notes that should not be copied into the thesis as current behavior

The archive includes proposed `SetSafeState`, `RetryLastCommand`, staged configuration revisions, generic recovery managers, command queues, AMR/feeder/door/light/battery capabilities and native PLC VIS layouts. A design discussion is not evidence that those exact APIs exist. Their useful principles—single cycle ownership, narrow interfaces, uncertainty, deliberate recovery and no blind replay—are mostly already represented.

The native VIS style specification and its adapter/manager notes concern another visualization path. Pixel coordinates, fonts and page layouts are not omissions from the current TwinCAT HMI explanation. The unanswered communication-FB question and the reference-export request contain no additional implemented mechanism to incorporate.

The 100-figure catalogue and the later chapter/HMI figure briefs are authoring material. Every proposed image does not need a separate paragraph or thesis figure. The important checks are whether a technical idea is explained and whether the finished figure agrees with it. ChangeTool and call-order illustrations should be revisited after the associated text changes.

Several older notes are themselves obsolete: the small three-instance application, pending CELL integration, planned rather than implemented joint storage, the former separate cell project and earlier HMI registry paths. The later rechecks and actual active text take precedence. A coverage review must not turn these historical statements into new thesis requirements.

## Recommended editing order

1. Correct ChangeTool, the residual rearm paragraph and optional-sensor qualifications.
2. Resolve the status of Chapter 5/Appendix B and their four old references.
3. Expand Section 2.2 for direct calls and automatic identities, while retaining the actual explicit calling arrangement of ROBITF_APP.
4. Add compact API/settings, timing/capacity, diagnostics and point-file reference tables. Keep the full catalogue outside the thesis.
5. If useful for the academic argument, add a concise design-tradeoff discussion and evidence-to-requirement table.

The largest benefit comes from making the existing explanations consistent and usable. Most archived material does not justify enlarging the main chapters.

## Static verification and selected source evidence

The final static inclusion/reference check found 47 active TeX files, no missing input files, no duplicate explicit labels and the four unresolved extension references listed in finding 1. Listing-option labels and labels supplied to the figure macros were included in that check. This does not establish successful LaTeX compilation or correct layout.

Selected implementation checks used:

- [Component base](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Component/FB_0_Component.TcPOU>): `OWNER`, the FB body, identity resolution, `PrepareDirectCycle` and `RunDirectCycle`.
- [Task-derived context](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Component/F_ComponentCycleContext.TcPOU>) and [identity registry](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Component/FB_U_ComponentIdentityRegistry.TcPOU>): task timing/counters and the bounded auto-ID table.
- [Tool settings](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Settings/ST_Settings_Tool.TcDUT>): the three sensor flags and their TRUE defaults.
- [ChangeTool](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_ChangeTool.TcPOU>): its current input/resource declarations and robot resource requirement.
- [Communication](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Communication/FB_F2_Communication.TcPOU>): the one-submission-per-fault automatic-recovery gate.
- [Current application MAIN](<../ROBITF_APP/ROBITF_APP/RUNTIME/POUs/MAIN.TcPOU>): comparison with the obsolete rearm/lifecycle-monitoring description.

No inference of physical success or current exhaustive test coverage is made from these source checks.
