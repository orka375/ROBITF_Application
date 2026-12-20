# 01 — Architecture and responsibilities

ROBITF is a PLC middleware framework. The application decides what work to request; reusable devices and skills validate and supervise that work; adapters translate requests for physical controllers. A robot controller remains responsible for native motion execution.

![ROBITF architecture](figures/architecture-01-system-flow.png)

## Library projects

| Project | Responsibility |
| --- | --- |
| `COMMON` | Shared interfaces, enums, structures, geometry and conversion functions |
| `CORE` | Component lifecycle, requests, transitions, diagnostics and resource primitives |
| `FEATURES` | Communication, motion ownership, safety-input evaluation, jogging, points and pallets |
| `DEVICES` | Generic equipment behavior: device, motion device, axis, robot, manipulator, camera, tool and gripper |
| `ADAPTER` | Native communication and transport implementations, UR convenience robot and concrete grippers |
| `EXECUTION` | Executable/sequence bases, skill/procedure/process roles and concrete standard skills |
| `CELL` | Registration and global coordination of externally owned devices/processes |

Types and interfaces cross these boundaries. A skill can depend on motion, resource and feedback interfaces of the same robot without depending on UR socket implementation details. The three references serve different purposes: commanding an operation, reserving authority and observing evidence.

## Components, features and executable roles

`FB_0_Component` implements `I_Component` and supplies lifecycle, identity, diagnostics and request handling. Devices and features specialize this common behavior. A composed feature has its own identity and state: starting a robot does not make every independent feature operation complete automatically.

The current execution hierarchy is:

![Execution inheritance hierarchy](figures/architecture-02-execution-hierarchy.png)

The three E3 blocks currently add role declarations rather than different scheduling engines. Concrete procedures and processes must supply workflow behavior. Their presence does not provide a ready-made production process.

The current UR wrapper is named `FB_A4_Robot_UR` and extends `FB_D4_Manipulator`. Use actual declarations when locating objects; the naming convention's intended inheritance numbering is not a substitute for inspecting `EXTENDS`.

## Ownership relationships

Structural ownership identifies where an instance belongs. Cyclic ownership identifies who calls it. Execution authority identifies who may issue work now. A dependency reference grants access to an interface; it does not automatically grant scheduling or motion authority.

In the application, `MAIN` cycles the UR wrapper, gripper and PickAt separately. The UR wrapper internally services transport, communication and device features. Calling a feature independently as well would create a second execution path.

## Scope of capabilities

The library contains vendor paths for UR, Mecademic, Beckhoff, XENAX and Baumer. Support differs by device and adapter; chapter 04 lists the native command declarations and explains why higher-layer validation can narrow them further.

The inspected application integrates one UR robot, one robot-output gripper and one PickAt skill. It does not integrate every available adapter or a complete CELL process. AMR navigation, arbitrary kinematics, force control and general collision-free planning are not established by this source inspection.

ROBITF's standard-control permission and stopping logic is separate from independent machine safety functions.

Source checks: project files; component/device declarations; `FB_E3_Skill`, `FB_E3_Procedure`, `FB_E3_Process`; `FB_A4_Robot_UR`; application `MAIN`. See [source reference](source-reference.md).
