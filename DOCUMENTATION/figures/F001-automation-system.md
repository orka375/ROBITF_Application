# F01 — ROBITF in the automation system

Visual style: **D — Icon atlas**. Production priority: **A** (a separate classification).

Editable master: [SVG](F001-automation-system.svg). Preview: [PNG](F001-automation-system.png).

## Caption

ROBITF connects application intent to native controller execution. The application
selects work and cycles its library instances; reusable execution, device, feature
and adapter behavior validates, coordinates and translates requests. The native
controller executes motion and I/O on the equipment. Separate arrows distinguish
requests/actions from feedback/observations. The HMI/client exchanges shown are
logical PLC interface contracts: they can target exported library mailboxes as
well as application controls. They do not require every HMI request to pass
through a separate application forwarding method. Independent machine protection
remains a separate responsibility. This conceptual view does not specify physical
wiring, project dependencies or PLC scan order, and does not establish a tested
deployment. Direct application-to-device requests are included in the aggregated
application-to-library boundary.

## Authoring notes

- Placement: chapter 01, after its opening paragraph.
- Purpose: F01 in `../figure-plan.md`.
- Existing family colors are retained for equipment (blue), communication/native
  interface (teal) and shared framework (slate). Application purple and HMI rose
  are scoped to these system roles. Icons and labels supplement color.
- The library is deliberately aggregated; F02/F03/F04 explain internal structure.
- The controller/equipment pair represents a physical path. Simulation is treated
  separately in F94 rather than implying current V2 simulation integration.
- The protection note is a responsibility boundary, not a safety-system design
  or a statement about a particular protective implementation.
- Source inspection only; no build, runtime capture or hardware validation.

## Source checks

Paths below are relative to the repository root. Inspected on 2026-12-19.

| Source | Relevant evidence |
| --- | --- |
| `ROBITF_Application/DOCUMENTATION/01-architecture.md` | Application, reusable middleware, native controller and independent protection responsibilities |
| `ROBITF_Application/DOCUMENTATION/12-hmi-and-clients.md` | Status, drafts, request mailboxes and matching responses; intended exports do not prove a live client |
| `ROBITF_Application/Application Project1/RUNTIME/POUs/MAIN.TcPOU` | `UR_ALPHA`, `GRIPPER`, `PICK`; application service calls, permission refresh, request processing, `PICK.Cyclic`, status/diagnostic publication |
| `ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Robot/FB_A4_Robot_UR.TcPOU` | `ServiceCycle`: `UR_TRANSPORT(stRequest := UR_COMM.stNativeOut)`, transport feedback copied to communication, communication cycle, inherited device cycle |

The SVG is the source of truth for geometry and text. Its accessible title and
description summarize the figure. The PNG is a browser-rendered derivative.
