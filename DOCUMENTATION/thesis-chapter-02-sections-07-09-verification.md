# Thesis 2.7–2.9 — Quellabgleich und Textprüfung

Die Abschnitte sind in einfachem Englisch ausgearbeitet. Der Demonstrator liefert den Anlagenkontext; Alpha, Gripper und PICK erklären einzelne Abläufe. Die Texte behaupten keinen fertigen Gesamtaufbau von MAIN und enthalten keine Versionsvergleiche oder Aussagen über eine Codeinspektion im Lesetext.

**Keine Kompilierung, keine PDF-Erzeugung und keine Layout-Vorschau wurden durchgeführt.** Die Prüfungen betreffen aktuelle Quellen, den Codeausschnitt, LaTeX-Textstruktur, Verweise und Bildbeschreibungen. Die endgültige Layoutprüfung bleibt für das Ende vorgesehen.

## Geprüfte Inhalte

| Abschnitt | Aussage / Beispiel | Maßgebliche Quellstellen |
| --- | --- | --- |
| [2.7 Executions](../../Masterproject2/00_Documentation/thesis/content/02_architecture/07_execution.tex) | Annahme, späterer Ressourcen-/Startfehler, Ausführung und Beenden | Executable `StartExecution`, `AcquireResources`, `ReleaseResources`, `OnLifecycleObserved` |
| 2.7 | Einmal senden, Receipt registrieren, passendes erfolgreiches Ergebnis abwarten, Stepwechsel | Sequence `RegisterExecution`, `WaitForExecution`, `WaitForAll`, `SetStep` |
| 2.7 | PickAt benötigt Roboter und Gripper; Reservierungen bleiben über die Bewegungsschritte hinaus relevant | PickAt `OnDefineResources`; Executable- und Device-Ressourcenwege; `FB_U_Resource.DelegateResource`, `ReleaseResource` |
| 2.7 | E3-Rollen liefern gemeinsame Sequenzbasis; Anwendung definiert Workflow und Aufrufe | Deklarationen von `FB_E3_Skill`, `FB_E3_Procedure`, `FB_E3_Process` |
| [2.8 Skills](../../Masterproject2/00_Documentation/thesis/content/02_architecture/08_skill_capabilities.tex) | PickAt: BRF, Snapshot, Approach-Richtung, Schrittfolge, Joint-/Linear-Dynamics, Objektprüfung | PickAt `BuildTargets`, `OnAcceptParameters`, `OnStart`, `SubmitMove`, `OnExecute` |
| 2.8 | PlaceAt/DropAt unterscheiden sich im Rückzug; PickPlace hat eigene Folge und optionalen Middle-Point | Jeweiliges `OnExecute`, Ressourcenanforderungen |
| 2.8 | PressButton wartet auf Prozesssignale, Search-Skills auf gültige Detektion/Stillstand/Retract | PressButton `OnExecute`; FindObjectZ/Unstack `OnExecute`, `SearchStep` |
| 2.8 | DetectColor benötigt zur Measurement-ID passende Anwendungsklassifikation | DetectColor-Deklaration und `OnExecute` |
| 2.8 | Landmark: Fotopose/Stillstand, Kalibrierung/Geometrie, Custom-Frame-Publikation | Landmark `OnExecute`, `ComputeFrame` |
| 2.8 | Toolwechsel braucht externe Montage-/Zonenfreigaben und passende TCP-Bestätigung | ChangeTool-Deklaration, `OnExecute` |
| 2.8 | Pausenfortsetzung braucht explizite Prüfung/Freigabe und gesondertes Resume | PickAt `ApprovePausedMotion`; Sequence-Pause-/Resume-Prüfungen |
| [2.9 CELL](../../Masterproject2/00_Documentation/thesis/content/02_architecture/09_cell_coordination.tex) | Registrierung ruft Geräte nicht auf; Required/Optional, GlobalStop getrennt | CELL `RegisterDevice`, `RegisterProcess`, `Cyclic`, `PollComponents` |
| 2.9 | Start braucht Auswahl, Automatic, Readiness, gültigen Stillstand; Komponenten-Start und Run getrennt | `CanStart`, `RequestStart`, `DriveStart`, `PollCellRequest` |
| 2.9 | Stop, Mode-Wechsel, Continue und Reset mit separaten Bedingungen; Timeout beendet nicht physische Überwachung | `SetMode`, `RequestStop`, `DriveStop`, `RequestContinue`, `RequestReset`, `DriveReset`, `PollCellRequest` |
| 2.9 | Effektiver Override ist Minimum aus Cell/Device/Execution; Propagation ist Anwendungsaufgabe | `GetEffectiveSpeedOverride` |
| 2.7–2.9 | Alpha/Gripper/PICK als kleines Beispiel, getrennte zyklische Aufrufe, Anwendungsfreigabe und explizite Fortsetzung | Anwendung `MAIN`, `InitializeApplication`, `ApplyInputs`, `ServicePickRequests`, `ServicePickPermitLoss`; `GVL_SETTINGS`, `GVL_RUNTIME` |

## Wichtige Präzisierungen

- Ein angenommener Auftrag kann beim Ressourcen-/Startschritt scheitern. Es wird keine automatische Warteschlange für blockierte Ausführungen behauptet.
- `WaitForAll` steht für erfolgreiche Abschlüsse; bloß beendete oder fehlgeschlagene Kinder werden nicht als Erfolg beschrieben.
- PickPlace enthält seine eigenen Schritte; es wird nicht als Aufruf separater PickAt-/PlaceAt-Instanzen dargestellt.
- PickAt hat einen eigenen Objektprüfschritt vor dem Rückzug. Approach- und Retract-Bewegungen bleiben dem tatsächlichen Skill zugeordnet.
- Die geplante Gelenkspeicherung aus 2.5/2.6 wird nicht als bereits vorhandene Skill-Eigenschaft vorausgesetzt.
- CELL startet einen ausgewählten Prozess über dessen Komponenten-/Execution-Wege. Ein erfolgreicher Startauftrag ist kein fertiger Produktionsauftrag.
- CELL-Mode und effektiver Override ersetzen nicht die Anwendungskopplung an Gerätefreigaben und Bewegungswerte.
- Reset kann Komponenten-Reset anfordern, führt aber nicht automatisch jede gesonderte Recover-Phase aus.
- Die Anwendung verbindet und bedient Alpha, Gripper und PICK. Die CELL-Erklärung beschreibt die Bibliotheksfunktion und wird nicht als bereits fertig verdrahteter Gesamtprozess in MAIN dargestellt.

## Beispiele und Bilder

Ein kurzes ST-Listing zeigt die beiden tatsächlichen `RequireResource`-Aufrufe von PickAt. Die Schrittübersicht verwendet seine echten Schrittzahlen 0, 10, 20, 25, 30 und 40. Das 50-mm-Approach-Beispiel und die Prozentwerte 80/100/60 sind erklärende Werte, keine Bewegungsparameterempfehlung oder Laufzeitmessung.

Fünfzehn neue Bildplatzhalter C2-24 bis C2-38 sind im [Bildplan](thesis-chapter-02-image-placeholders.md) beschrieben. Insgesamt enthalten die ausformulierten Abschnitte 38 Platzhalter.

[Maschinenlesbares Prüfprotokoll](thesis-chapter-02-sections-07-09-verification.json): Quellfingerabdrücke, Methoden und Prüfungen des Listings/der Textstruktur. Keine Code-, HMI- oder Laufzeitänderungen wurden für diese Ausarbeitung vorgenommen.
