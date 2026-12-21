# ROBITF technical documentation

The [thesis content update](thesis-content-expansion.md) corrects tool-change, sensor and recovery passages, rewrites the extension case as a proposed current-contract integration, and adds a compact API/settings appendix. Direct calls, identities, point-file compatibility, diagnostics and evidence traceability are expanded. The static check replaces the earlier four-reference migration status. No compilation or PDF generation was performed.

The [HMI registry documentation update](hmi-registry-documentation-verification.md) expands section 2.12, Chapter 3 and Appendix B against the current library, application and client. Its [figure plan](hmi-registry-figure-plan.md) adds five placeholders. It supersedes earlier registry-path statements. No compilation was performed.

The latest [ROBITF_APP consistency check](robitf-app-text-recheck.md) supersedes earlier application descriptions. A ready-to-use [AI prompt](ai-prompt-api-and-settings-documentation.md) specifies the API/settings appendix and full Markdown reference.

This documentation explains how `ROBITF_Library` works, what its current source implements, and how `ROBITF_Application` assembles it. It follows the [combined technical topic list](combined-technical-topics.md).

The [Library and App error-code reference](fehlercodes.md) lists numerical diagnostics with their messages and PLC source locations.

The [figure and graphics plan](figure-plan.md) proposes 100 illustrations, with priorities, chapter placement and intended content.

For the thesis rewrite, the [chapter 2 writing plan](thesis-chapter-02-writing-plan.md) develops the same 13 sections with examples and transitions. The [reference migration inventory](thesis-chapter-02-reference-migration.md) tracks references to the archived V1 chapter.

The [chapter 2 image brief](thesis-chapter-02-image-placeholders.md) covers 58 figure positions (54 embedded images and four updated application placeholders) in sections 2.1–2.13. The [full chapter review](thesis-chapter-02-full-review.md) records the consolidated explanations, simpler wording and renewed source checks, including stored joints and named-point frame conversion. It supersedes the earlier section checks for the revised prose. No compilation or PDF generation was performed for this review.

The [remaining-chapters review](thesis-remaining-chapters-review.md) records subsequent checks of the other thesis chapters and appendices. It distinguishes corrected statements from the application and extension examples that still need migration. It also covers the separate `ROBITF_Application_Cell` project and the limited scope of existing validation records.

The later [chapter 3 verification](thesis-chapter-03-verification.md) documents the rewritten application chapter and application part of Appendix B. Its [image brief](thesis-chapter-03-image-placeholders.md) covers thirteen new placeholders and the retained use-case graphic. It supersedes the earlier migration findings for those sections and follows the current GVL application, including `GVL_Processes.P_DEMO` and its five procedures. Chapter 5 and the extension part of Appendix B remain to be migrated.

The original thirteen Markdown chapters use the local source baseline from 2026-12-19, including uncommitted changes. Later thesis checks have their own source fingerprints. Statements about implementation describe source behavior; they do not establish a successful TwinCAT build or physical commissioning. [Source references and scope](source-reference.md) identify the evidence used.

| Chapter | Contents | Topic-list coverage |
| --- | --- | --- |
| [01 Architecture](01-architecture.md) | Responsibilities, projects, components and contracts | 01–04, 12 |
| [02 Component runtime](02-component-runtime.md) | Lifecycle, participants, cycle ownership, setup | 05–07, 13 |
| [03 Settings and requests](03-settings-and-requests.md) | Pointer binding, snapshots, correlation and histories | 08–09 |
| [04 Communication and adapters](04-communication-and-adapters.md) | Transport, freshness, command translation, vendor support | 10–13 |
| [05 Motion and geometry](05-motion-and-geometry.md) | Frames, commands, dynamics, posture and authority | 14–18 |
| [06 Tools and reusable features](06-tools-and-features.md) | TCP, grippers, points, jogging and pallets | 19–21, 26 |
| [07 Execution](07-execution.md) | Workload lifecycle, sequences, resources, child execution | 22–23, 25–26 |
| [08 Skill capabilities](08-skill-capabilities.md) | Manipulation, sensing, camera and tool-change skills | 24 |
| [09 Cell coordination](09-cell-coordination.md) | Registration, mode, global operations and limits | 27, 32 |
| [10 Application](10-application.md) | Current UR/gripper/PickAt assembly and request walkthrough | 28–32 |
| [11 Diagnostics and recovery](11-diagnostics-and-recovery.md) | Logging, causes, stopping, reset and continuation | 33–36 |
| [12 HMI and external clients](12-hmi-and-clients.md) | Status, command mailboxes, IDs, acknowledgement | 37 |
| [13 Simulation and extension](13-simulation-and-extension.md) | Simulation, exchange, extension, build and limitations | 38–42 |

Start with chapters 01–03 for the framework. Chapters 05–08 explain capabilities. Chapter 10 traces the current application through the same mechanisms.

The demonstrator equipment and material flow remain valid. The latest Chapter 3 rewrite follows the devices, skills and concrete process in `ROBITF_Application`; the earlier separate `ROBITF_Application_Cell` sources are no longer the active process location. The original Markdown chapters retain their stated source baseline until individually updated.
