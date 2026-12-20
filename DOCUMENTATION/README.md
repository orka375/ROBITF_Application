# ROBITF technical documentation

This documentation explains how `ROBITF_Library` works, what its current source implements, and how `ROBITF_Application` assembles it. It follows the [combined technical topic list](combined-technical-topics.md).

The [figure and graphics plan](figure-plan.md) proposes 100 illustrations, with priorities, chapter placement and intended content.

For the thesis rewrite, the [chapter 2 writing plan](thesis-chapter-02-writing-plan.md) develops the same 13 sections with examples and transitions. The [reference migration inventory](thesis-chapter-02-reference-migration.md) tracks references to the archived V1 chapter.

The [chapter 2 image brief](thesis-chapter-02-image-placeholders.md) covers 58 figure positions in the first prose draft of sections 2.1–2.13: 38 existing image inclusions and twenty new placeholders. Source checks are recorded for [2.4–2.6](thesis-chapter-02-sections-04-06-verification.md), [2.7–2.9](thesis-chapter-02-sections-07-09-verification.md) and [2.10–2.13](thesis-chapter-02-sections-10-13-verification.md). No compilation was performed for those additions.

The baseline is the local source inspected on 2026-12-19, including uncommitted changes. Statements about implementation describe source behavior; they do not establish a successful TwinCAT build or physical commissioning. [Source references and scope](source-reference.md) identify the evidence used.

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

The V1 demonstrator remains valid historical context. Its multi-device integration is not yet reproduced by the inspected V2 application. It is discussed briefly rather than used as the structure of this manual.
