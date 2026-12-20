# Thesis corrections and content expansion

The thesis now addresses the findings from the [documentation coverage review](thesis-documentation-coverage-review.md). Text uses simple English. Changes are confined to thesis sources and documentation. No compiler, PDF generator, simulator, library installer or hardware operation was run. This task made no PLC or HMI code edits.

## Corrected explanations

- Section 2.8 describes robot-only ChangeTool, old-tool stopping, physical mounting evidence, native TCP confirmation and withdrawal. The current `bRobotZoneRequested` output remains; a changer-axis interface and axis-zone request do not. The mismatching old diagram is replaced by a text placeholder at the same label, and its production brief is updated. Existing image files are retained.
- Section 2.11 replaces the old application startup-rearm description with CELL Reset, component recovery and the process's explicit starting-state confirmation. Automatic communication reset is explained as at most one submission per eligible new fault event, with no implicit retry loop or production restart.
- Sections 2.6/2.8 and Appendix A distinguish installed grip/release/part sensors, valid evidence, absent sensors and successful sensorless actuation. Chapter 3's disclosed part-feedback integration point remains visible.
- Chapter 5 and the extension part of Appendix B no longer teach obsolete classes, pointer command reports, borrowed tokens or robot-owned skill scheduling. They develop a proposed Stäubli/SlowPull integration using the current component, native adapter, sequence, resource and HMI registry contracts. The implementation/commissioning boundary is printed in the text, not hidden in comments. This documentation task does not claim to have implemented that port.
- The four old architecture references are removed through that rewrite. Introduction, terminology, conclusion and implementation checklists use the resulting scope consistently.

## Added reference material

- Section 2.2 explains explicit versus direct calls, feature-call responsibility, task-derived context, the one-task rule, duplicate suppression, minimum period and derived-body `SUPER^()` forwarding.
- Setup now explains automatic identities, explicit IDs, instance-path names, `OWNER`, separate identity/HMI registries, restart stability and Online Change considerations.
- New Appendix E collects public method contracts and protected extension hooks; important settings, library defaults and application choices; settings-use boundaries; deadlines; bounded histories/capacities; logging/reporting examples; and diagnostic troubleshooting.
- The settings comparison identifies concrete application constraints rather than silently correcting code: Alpha's dynamics exceed its retained native limits, its joint-bound enforcement is disabled, and PickPlace part feedback remains unmapped with its capability default enabled.
- Appendix C documents the exact 19-column `mm_rad_v3` schema, an illustrative record, units/frame/mode values, candidate loading, legacy metre-to-millimetre conversion, and the distinction between PLC and Python acceptance of `mm_rad_v2`.
- Chapter 6 adds current design rationale and an evidence table. Offline checks, adapted compiler-check copies, partial simulation and missing physical acceptance remain separate. No stronger requirements verdict is inferred.
- Simulation source paths and the application-source bibliography path match the present workspace layout. A local bibliography entry identifies the offline diagnostic/joint records.

The complete external Markdown API catalogue described in the separate API prompt is outside this thesis-editing task. Appendix E is a compact reference, not an exhaustive library manual.

## Verification and concurrent changes

The [verification record](thesis-content-expansion-verification.json) records before/after source fingerprints and static results. The active thesis now includes 49 TeX files. Static checks found no missing inputs, unresolved references, duplicate explicit labels, missing citation keys, unbalanced environments or unbalanced prose braces. The point-file example has the same 19 columns as its header. The removed old APIs/settings are absent from active thesis text. These checks do not establish LaTeX layout or successful compilation.

PLC/HMI/configuration fingerprints were captured before editing. Some of those files changed independently during the task, including MAIN and HMI client files. They were neither written nor reverted by this task. The record lists that external drift rather than claiming the entire code workspace stayed unchanged. The current MAIN registry/parameter/call bindings and execution client's CELL routing were reread; the process-view description was updated to retain CELL ownership of production controls.

Remaining implementation work is explicit in the thesis: the proposed Stäubli/SlowPull port, commissioned I/O/tool/TCP and compatible motion configuration, and reproducible build/simulation/hardware evidence. A later PDF layout check remains necessary, as requested; no PDF was generated here.
