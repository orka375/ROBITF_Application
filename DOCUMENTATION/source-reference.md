# Source reference and verification scope

This first documentation edition was checked against selected local library/application source on 2026-12-19. The source includes working-tree changes; a repository HEAD alone does not identify the inspected contents.

Checks consist of reading declarations and selected method implementations, following the current application call path, and checking documented symbol/link existence. This is not exhaustive semantic verification of every branch. No TwinCAT compilation, library export/install, PLC activation, hardware operation or live simulation test was performed.

The accompanying [source baseline](source-baseline.json) records file fingerprints for the source entries below. Fingerprints identify the writing baseline; they are not test results.

## Current implementation entry points

| File | Inspected contract / navigation entry points |
| --- | --- |
| [FB_0_Component](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Component/FB_0_Component.TcPOU>) | `Cyclic`, `ReportDiagnostic`, `ReportDetailedDiagnostic`, `HMI_NewRequest` |
| [FB_U_StateMachine](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/StateMachine/FB_U_StateMachine.TcPOU>) | `IsLegal` |
| [FB_U_TransitionManager](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/StateMachine/FB_U_TransitionManager.TcPOU>) | `Evaluate` |
| [FB_U_RequestManager](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Request/FB_U_RequestManager.TcPOU>) | `Submit`, `GetResult` |
| [FB_U_Resource](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Resource/FB_U_Resource.TcPOU>) | `DelegateResource`, `ReleaseResource` |
| [FB_U_Messenger](<../../ROBITF_Library/TwinCAT Project1/CORE/POUs/Diagnostics/FB_U_Messenger.TcPOU>) | `RaiseDetailed`, `AcknowledgeInstance` |
| [FB_A4_Robot_UR](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Robot/FB_A4_Robot_UR.TcPOU>) | `BindSettings`, `Initialize`, `ServiceCycle` |
| [FB_D2_MotionDevice](<../../ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Motion/FB_D2_MotionDevice.TcPOU>) | `ResolveCommand`, `SubmitExecutionCommand`, `PollStop`, `ServiceCycle` |
| [FB_D3_Axis](<../../ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Motion/FB_D3_Axis.TcPOU>) | `ValidateCommand` |
| [FB_D4_Manipulator](<../../ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Motion/FB_D4_Manipulator.TcPOU>) | `SelectTool`, `TCPIsSynchronized`, `ValidateCommand` |
| [FB_U_FrameManager](<../../ROBITF_Library/TwinCAT Project1/DEVICES/POUs/Motion/FB_U_FrameManager.TcPOU>) | `FrameInBase`, `ResolveRelativeTarget` |
| [FB_F2_MotionManager](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Motion/FB_F2_MotionManager.TcPOU>) | `AcquireMotion` |
| [FB_F2_PointManager](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Points/FB_F2_PointManager.TcPOU>) | `ServiceFiles` |
| [FB_F2_Jog](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Jog/FB_F2_Jog.TcPOU>) | `ServiceCycle`, `PrepareCartesianStep`, `HMI_ReadControl` |
| [FB_F2_RobotSafety](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Safety/FB_F2_RobotSafety.TcPOU>) | `AddCondition` |
| [FB_F2_PalletManager](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Points/FB_F2_PalletManager.TcPOU>) | `ReservePosition`, `ConfirmPlacement` |
| [FB_F2_Communication](<../../ROBITF_Library/TwinCAT Project1/FEATURES/POUs/Communication/FB_F2_Communication.TcPOU>) | `ServiceCycle`, `SupportsCommand` |
| [FB_A5_Comm_UR](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Robot/FB_A5_Comm_UR.TcPOU>) | `HW_SupportsCommand` |
| [FB_A5_Comm_Mecademic](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Robot/FB_A5_Comm_Mecademic.TcPOU>) | `HW_SupportsCommand` |
| [FB_A5_Comm_Beckhoff](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Axis/FB_A5_Comm_Beckhoff.TcPOU>) | `HW_SupportsCommand` |
| [FB_A6_Comm_Xenax](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Axis/FB_A6_Comm_Xenax.TcPOU>) | `HW_SupportsCommand` |
| [FB_A4_Comm_Baumer](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/POUs/Camera/FB_A4_Comm_Baumer.TcPOU>) | `HW_SupportsCommand` |
| [FB_E1_Executable](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Base/FB_E1_Executable.TcPOU>) | `StartExecution`, `OnLifecycleObserved`, `AcquireResources` |
| [FB_E2_Sequence](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Base/FB_E2_Sequence.TcPOU>) | `RegisterExecution`, `WaitForExecution` |
| [FB_E3_Skill](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E3_Skill.TcPOU>) | Declaration/inheritance |
| [FB_E3_Procedure](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Procedures/FB_E3_Procedure.TcPOU>) | Declaration/inheritance |
| [FB_E3_Process](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Processes/FB_E3_Process.TcPOU>) | Declaration/inheritance |
| [FB_1_Cell](<../../ROBITF_Library/TwinCAT Project1/CELL/POUs/FB_1_Cell.TcPOU>) | `Cyclic`, `RequestStart`, `GetEffectiveSpeedOverride` |
| [FB_E4_ChangeTool](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_ChangeTool.TcPOU>) | `OnExecute` |
| [FB_E4_DetectColor](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_DetectColor.TcPOU>) | `OnExecute` |
| [FB_E4_DropAt](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_DropAt.TcPOU>) | `OnExecute` |
| [FB_E4_FindObjectZ](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_FindObjectZ.TcPOU>) | `OnExecute` |
| [FB_E4_Landmark](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_Landmark.TcPOU>) | `OnExecute` |
| [FB_E4_PickAt](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_PickAt.TcPOU>) | `OnExecute`, `BuildTargets`, `OnAcceptParameters`, `SubmitMove`, `ApprovePausedMotion` |
| [FB_E4_PickPlace](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_PickPlace.TcPOU>) | `OnExecute` |
| [FB_E4_PlaceAt](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_PlaceAt.TcPOU>) | `OnExecute` |
| [FB_E4_PressButton](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_PressButton.TcPOU>) | `OnExecute` |
| [FB_E4_Unstack](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/POUs/Skills/FB_E4_Unstack.TcPOU>) | `OnExecute` |
| [ST_ExecutionRequest](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Execution/ST_ExecutionRequest.TcDUT>) | Type declaration |
| [E_ExecutionState](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Execution/E_ExecutionState.TcDUT>) | Type declaration |
| [ST_ManipulationParameters](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Execution/ST_ManipulationParameters.TcDUT>) | Type declaration |
| [ST_CommandParam](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Commander/ST_CommandParam.TcDUT>) | Type declaration |
| [ST_Settings_Comm_UR](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Settings/ST_Settings_Comm_UR.TcDUT>) | Type declaration |
| [ST_Settings_Execution](<../../ROBITF_Library/TwinCAT Project1/COMMON/DUTs/Settings/ST_Settings_Execution.TcDUT>) | Type declaration |
| [ADAPTER](<../../ROBITF_Library/TwinCAT Project1/ADAPTER/ADAPTER.plcproj>) | Project availability/references |
| [CELL](<../../ROBITF_Library/TwinCAT Project1/CELL/CELL.plcproj>) | Project availability/references |
| [COMMON](<../../ROBITF_Library/TwinCAT Project1/COMMON/COMMON.plcproj>) | Project availability/references |
| [CORE](<../../ROBITF_Library/TwinCAT Project1/CORE/CORE.plcproj>) | Project availability/references |
| [DEVICES](<../../ROBITF_Library/TwinCAT Project1/DEVICES/DEVICES.plcproj>) | Project availability/references |
| [EXECUTION](<../../ROBITF_Library/TwinCAT Project1/EXECUTION/EXECUTION.plcproj>) | Project availability/references |
| [FEATURES](<../../ROBITF_Library/TwinCAT Project1/FEATURES/FEATURES.plcproj>) | Project availability/references |
| [MAIN](<../Application Project1/RUNTIME/POUs/MAIN.TcPOU>) | Application wiring, inputs, control or project/task configuration |
| [GVL_SETTINGS](<../Application Project1/RUNTIME/GVLs/GVL_SETTINGS.TcGVL>) | Application wiring, inputs, control or project/task configuration |
| [GVL_RUNTIME](<../Application Project1/RUNTIME/GVLs/GVL_RUNTIME.TcGVL>) | Application wiring, inputs, control or project/task configuration |
| [ST_RUNTIME_STATUS](<../Application Project1/RUNTIME/DUTs/ST_RUNTIME_STATUS.TcDUT>) | Application wiring, inputs, control or project/task configuration |
| [PlcTask](<../Application Project1/RUNTIME/PlcTask.TcTTO>) | Application wiring, inputs, control or project/task configuration |
| [RUNTIME](<../Application Project1/RUNTIME/RUNTIME.plcproj>) | Application wiring, inputs, control or project/task configuration |

## Supporting documentation

- [Combined technical topics and historical source register](combined-technical-topics.md): thesis and current/archived library documents.
- [Simulation sources and guides](../../ROBITF_Library/Simulation/UR_RoboDK/): supporting bridge/exchange descriptions; legacy symbol routing requires reconciliation.
- [Library update guide](../../ROBITF_Library/docs/library-update.md): export/install workflow.

## Known differences resolved in this edition

- Component service activation and individual workload execution have separate status and entry points.
- Current E3 skill/procedure/process blocks share the sequence engine and supply no concrete production workflow.
- Current orientation jog uses joint-interpolated targets and angular dynamics.
- DetectColor expects classification supplied by the application and matched to measurement execution identity.
- CELL project metadata exists, but the current application does not integrate CELL.
- PickAt requires BRF at its target-building boundary even though the device frame manager supports additional frames.
- Tool commissioning acknowledgement is distinct from native TCP transmission.
- Existing simulation guides still contain V1 instance paths.

## Documentation boundaries

This edition explains the main mechanisms and capabilities across all 42 topics. It is not an exhaustive method-by-method API reference. Exact native telegram layouts, every vendor posture conversion, detailed external HMI screens and fully rewritten Stäubli/SlowPull examples need dedicated follow-up validation before being published as runnable integration examples.
