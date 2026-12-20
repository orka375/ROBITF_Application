# HMI registry — figure briefs

Five new placeholders supplement section 2.12, Chapter 3 and Appendix B. Paths are relative to the thesis directory. The corresponding PNG replaces its placeholder automatically. No images were generated or edited during this task.

Use simple English labels and the same equipment colours as the existing diagrams. Catalogue information, live status and command permission must remain distinguishable. Never imply that registration starts a component or that selecting a tool mounts it.

| ID / position | File and label | What to show |
| --- | --- | --- |
| HR-01 / 2.12 | `figures/hmi-registry/registry-lifecycle.png`; `fig:hmi_registry_lifecycle` | Reset → registry/path binding → initial component Setup → tool/process relationships → Publish → header ready/error check. Show a separate equipment lifecycle lane. Registry publication failure does not turn successful component Setup into a failure. |
| HR-02 / 2.12 | `figures/hmi-registry/registry-relationships.png`; `fig:hmi_registry_relationships` | Alpha with MOTION, SAFETY, PM, JOG and UR communication; registered tools and associated skills. Add a separate process/procedure branch. Use owner/unit grouping and relationship arrows. Static links do not represent current mounting, executing children or resource ownership. |
| HR-03 / 2.12 | `figures/hmi-registry/registry-client-context.png`; `fig:hmi_registry_client_context` | Header → snapshot → header validation; device/execution manager targets; selected-component identity check. On registry access failure remove old targets. On individual identity loss invalidate that selection. Unknown is not ready. No arrow should imply that client invalidation stops physical motion. |
| HR-04 / Chapter 3 | `figures/hmi-registry/operator-selection.png`; `fig:application_hmi_registry_navigation` | Devices/Geräte → Unit Alpha → robot or tool → Overview/Details/registered feature. Show PointManager as a concrete feature instance. Selection is browser-local. Add an execution-overview path with unit filter and a separate CELL process-control path. A tool selection is a display selection. |
| HR-05 / Appendix B | `figures/hmi-registry/registry-symbols.png`; `fig:appendix_hmi_registry_symbols` | `ADS.PLC1.GVL_HMI.Registry.HMI_REGISTRY_S` with header, component entries and relationships. Follow `sPlcPath` and `sParameterPath` into the selected component's live status/control and draft symbols. PLC1 is the ADS runtime alias. Include expected identity, schema and permission checks between discovery and commands. |

## Existing figures affected by the explanation

- C3-07 and B3-01 remain valid as parameter/control separation diagrams. Their registry is now `GVL_HMI.Registry`. PickPlace advertises editing but manual execution remains FALSE; live component permission is an additional condition.
- C2-53 remains a conceptual readiness/unknown-status view. It does not represent a flat runtime-status GVL.
- C2-39's pending application replacement must show `GVL_HMI.Registry` as the discovery catalogue. Device and process GVLs remain separate.

## Suggested style

Prefer a small equipment tree and a three-step selection example over a screenshot containing code. Use solid arrows for catalogue paths, a different style for live reads and a third style for explicit commands. Show failures with an unavailable label rather than a green empty list. Illustrative IDs are examples, not recorded live observations.
