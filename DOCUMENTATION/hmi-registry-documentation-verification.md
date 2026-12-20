# HMI registry documentation — source checks

Section 2.12, the operator workflow in Chapter 3 and the engineering reference in Appendix B now explain the current registry implementation. Related application references use `GVL_HMI.Registry`. The text uses simple English, small examples and five new image placeholders. Their descriptions are in the [figure plan](hmi-registry-figure-plan.md).

**No compilation, PDF generation, test execution, simulation, library installation, online mapping or hardware action was performed. No PLC/HMI source was changed.** Existing records were treated as context, not as checks performed during this task.

## Checked source paths

- `FB_0_Component.Setup` and `PublishHmi`: initial Setup submits the component descriptor when the registry is bound. An already configured instance returns without republishing. Registry failures do not change Setup success into a machine-lifecycle failure.
- `I_HmiRegistry`: exposes Register and Relate. Reset and Publish are operations of the concrete `FB_U_HmiRegistry`.
- `FB_U_HmiRegistry`: Reset/session creation, registration validation, five relationship kinds, owner/unit resolution, publication, sealing and header diagnostics. Capacities are 256 components and 512 relationships.
- Motion feature Setup, the UR wrapper and manipulator tool registration: composed paths and actual tool relationships. Explicit process/procedure links are supplied during application setup.
- `MAIN.BindHmi` and `InitializeApplication`, plus `GVL_HMI`: binding precedes Setup; publication follows the configuration methods. MAIN does not currently use the Publish BOOL to determine its setup flag, so the reference requires checking header readiness/error separately.
- `RegistryClient.js`: current default ADS entry, catalogue header/snapshot consistency checks, string session, descriptor validation, type/schema mapping and target invalidation. Desktop attachment starts the client.
- Device and execution managers: browser-local identity-checked contexts, unit filtering, sequence capability, advertised manual permission and current PLC permission. Process control remains with CELL.
- Parameter manager and diagnostics: idle/context/permission checks, read-back after saving and registry-based diagnostic targets.

## Current application distinctions retained

PickAt and PickPlace advertise parameter editing and disable manual execution in their descriptors. They do not inherit an older local PICK manual policy. Live HMI caller/control permission is a separate requirement. CELL currently configures caller 9000, which is not a universal skill caller. Saving the published PickPlace draft still needs the correct application transfer to Param before a later execution.

The default client registry path now matches the application. Earlier references to `GVL_Cell.HMI_REGISTRY` and claims that the client default belongs to another current layout were removed from the active affected text. The implementation note's older names and permissions were used as context and checked against the current application.

The implementation note and Desktop view changed during the task and were read again. The additional saved-mapping and CellSpeedManager paths were checked from source. A short explanation distinguishes saved server configuration from live commissioning and identifies the CELL speed request as a UDINT mailbox operation with a matched reply and no automatic retry. Neither helper was executed.

## Placement and scope

- **2.12:** discovery, relationships, publication, consistent client reads, unknown views and separate permissions. Existing request, jog, acknowledgement and unknown-status explanations remain.
- **Chapter 3:** selecting unit/tool/view, PointManager access, execution overview/filter, reconnecting a selection and the actual PickPlace draft/permission workflow.
- **Appendix B:** registry binding example, four operation contracts, descriptor/header fields, relationships, alternate runtime example, extension hooks, engineering checks and failure cases.

The Stäubli/SlowPull portion of Appendix B is retained byte-for-byte. No new API appendix or complete Markdown API catalogue was created; those remain the separate reference-documentation task.

The [JSON record](hmi-registry-documentation-verification.json) contains before/after hashes, 28 reference-file hashes, source-drift checks, excerpt comparisons and static document results. The remaining older architecture references in extension material are reported separately from the updated HMI text. Layout, compiler compatibility and live HMI commissioning remain unverified by this documentation task.
