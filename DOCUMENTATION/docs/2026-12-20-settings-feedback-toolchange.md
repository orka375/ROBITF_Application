# Settings, tool feedback and robot-only ChangeTool

The base settings no longer contain `bAutoConfigure`,
`nMaxAutoRecoveryAttempts` or `tAutoRecoveryRetryDelay`. Bound settings are
validated and applied through the component configuration lifecycle without an
additional auto-configure switch. This does not automatically start a component.
Communication retains its specific `bEnableAutomaticErrorRecovery` setting and
error policy. It submits at most one automatic reset per new fault event, without
a delay or implicit retry loop. Further recovery requires an explicit request.

## Tool capabilities

`ST_Settings_Tool` exposes three independent flags, also editable in the HMI:

| Setting | Meaning |
| --- | --- |
| `bHasGripFeedback` | The tool has a grip-position sensor. |
| `bHasReleaseFeedback` | The tool has a release-position sensor. |
| `bHasPartFeedback` | The application supplies an independent workpiece sensor. |

All default to `TRUE` to preserve commissioned sensor checks. Set each absent
sensor to `FALSE`; absence is never inferred from a temporarily invalid signal.
The tool exposes these settings through `HasGripFeedback()`,
`HasReleaseFeedback()` and `HasPartFeedback()` after configuration.

PickAt, DropAt, PlaceAt and PickPlace check only installed sensors. An installed
opposite-position sensor must also agree with the requested state. Workpiece
evidence is required only if the workpiece sensor exists (and, for PickAt, the
operation requests object evidence). Valid/ready/stopped status, active-tool
identity and successful execution completion remain prerequisites. In particular,
sensorless robot grippers still wait for native command success; command receipt
alone does not bypass dispatch or execution.

## ChangeTool

ChangeTool reserves and moves only its robot. Axis interfaces, axis points,
axis velocities, axis motion permits and axis-zone requests have been removed.
The sequence moves to the safe point, approaches the changer, completes the
existing physical tool/TCP handshake and withdraws. Application bindings and the
HMI parameter schema use only robot points and robot motion parameters.
The cell's general robot safety and zone arbitration remain in force.

Component calls in MAIN remain manually scheduled by the application author.
No additional cyclic calls were inserted for this change.
