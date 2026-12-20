# Optional Grip/Release feedback

Every tool configuration exposes `bHasGripFeedback` and `bHasReleaseFeedback`
through `ST_Settings_Tool`, including derived robot gripper settings. Both default
to TRUE, preserving the existing sensor checks. Set the corresponding flag to
FALSE when that physical sensor is absent, then apply the tool configuration.
`I_Tool.HasGripFeedback()` and `HasReleaseFeedback()` report the applied settings.

For a target with feedback, completion requires its sensor and, if installed,
the opposite sensor to be inactive. An installed sensor that fails to confirm
the target still causes the existing timeout.

For a target without feedback, successful native acknowledgement is treated as
execution and fulfillment of the request. Robot grippers still await their
correlated successful output command result. PLC grippers confirm that the
commissioned retained output has the requested level before completion. A
receipt accepting a queued robot command alone does not prove native success.

The completed target is also reported by `GetSkillGripperStatus()` and the HMI.
Before successful completion, an absent sensor does not establish a Grip or
Release state. A new pending or failed request does not establish an assumed
state. A completed sensorless target determines both Grip and Release status,
so a stale opposite sensor cannot make both states TRUE.

`bToolFeedbackValid`, TCP readiness, actuator standstill, permissions and resource
ownership retain their existing meaning and prerequisites. Missing physical
target sensors are configured explicitly; invalid installed feedback is not
automatically treated as absent.

Validation: `python tools/test_tool_feedback.py` evaluates the production ST
Boolean expressions for sensor combinations, acknowledgement and output polarity.
`python tools/check_diagnostic_declarations.py` checks interface signatures.
These checks do not compile or execute the PLC state machine.
