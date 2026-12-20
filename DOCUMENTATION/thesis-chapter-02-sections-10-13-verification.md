# Thesis 2.10–2.13 — Quellabgleich und Textprüfung

Die vier Abschnitte sind auf Englisch im bisherigen einfachen Stil ausgearbeitet. Alpha, Gripper und PICK erklären die Anwendungskopplung; der Demonstrator liefert den Anlagenkontext. Der Lesetext enthält keine Versionsvergleiche und keine Formulierungen über eine durchgeführte Codeinspektion. Der vollständige Anlagenaufbau wird nicht als bereits fertige MAIN-Integration dargestellt.

**Keine Kompilierung, PDF-Erzeugung, Library-Exporte, Installationen, Downloads oder Live-Tests wurden durchgeführt.** Die Prüfung betrifft Quelltexte, zwei kurze ST-Ausschnitte, LaTeX-Textstruktur, Verweise und Bildbeschreibungen. Das Layout wird erst beim abschließenden Build geprüft.

## Geprüfte Inhalte

| Abschnitt | Aussage / Beispiel | Maßgebliche Quellen |
| --- | --- | --- |
| [2.10 Anwendung](../../Masterproject2/00_Documentation/thesis/content/02_architecture/10_application.tex) | Drei Instanzen, Settings-/Interfacebindung, Toolregistrierung, Komponenten-IDs und 10-ms-Task | Anwendung `MAIN.InitializeApplication`, MAIN-Deklaration; `GVL_SETTINGS`, `GVL_RUNTIME`, `PlcTask.TcTTO` |
| 2.10 | Setup-Annahme getrennt von Lifecycle-Ergebnis; einzelne Dienste und TCP-Auswahl vor Pickup-Bereitschaft | `InitializeApplication`, `TrackLifecycle`, `MonitorLifecycleRequests`, `ServiceLifecycle`, `StartReadyComponent` |
| 2.10 | Gerätegruppen, Stop-Latch/-Nachweise, zweimalige Input-/Freigabezuordnung und anschließende Skill-Gruppe | MAIN-Body; `ApplyInputs`, `CycleDevices`, `ReadStopEvidence`, `CycleSkills` |
| 2.10 | Frische lokale Anfrage, Receipt/Execution-ID, getrennte Statusfelder, Caller-Prüfung, Permit-Loss-Stop und Rearm | `ServicePickRequests`, `ServicePermitLoss`, `ServiceLifecycleRearm`, `CanRearmComponent`, `UpdateStatus`; `ST_RUNTIME_STATUS` |
| [2.11 Diagnose](../../Masterproject2/00_Documentation/thesis/content/02_architecture/11_diagnostics_and_recovery.tex) | Runtime-Log getrennt von behaltenem Diagnosezustand; Schweregrad und Fault-Reaktion | Component `ReportDiagnostic`, `ReportDetailedDiagnostic`; Messenger `Error`, `WriteLog`, `RaiseDetailed` |
| 2.11 | 16 Einträge, Active/Resolved und Acknowledged getrennt, eigene Identität bei Wiederauftreten, Ursache und Überlauf | Messenger `RaiseDetailed`, `Acknowledge`, `AcknowledgeInstance`, `ResolveEntry`, `GetHmiStatus` |
| 2.11 | Passender Stop-Auftrag und neue Stop-Sequenz, gültige Standstill-/Motion-Nachweise, 30-s-Timeout meldet Fehler | MotionDevice `PollStop`, `ServiceCycle`; Communication `ProcessFeedbackFreshness` |
| 2.11 | Komponentenerholung, Anwendungs-Rearm und Fortsetzung getrennt | Component `Reset`, `Recover`, `ConfirmRecovered`; Anwendung `ServiceLifecycleRearm`; PickAt `ApprovePausedMotion` |
| [2.12 HMI](../../Masterproject2/00_Documentation/thesis/content/02_architecture/12_hmi_and_clients.tex) | Status/Control-Strukturen, Draft, Trigger, passende Receipt und Execution, frische IDs und ULINT | HMI-DUTs; Component/Executable `HMI_ReadControl`; Executable `HMI_ExecutionRequestFloor`, `HMI_OwnsExecution`; HMI `RequestManager.js`, `DraftManager.js`, `ExecutionManager.js` |
| 2.12 | Jog-Hold braucht gültigen Heartbeat, Freigaben und eine Richtung; Freigabe nach Unterbrechung | Jog `ServiceCycle`, `HMI_ReadControl`; HMI `RequestManager.js` |
| 2.12 | Diagnosequittierung über Instanz/Revision/Session und passende Antwort; Unknown bei fehlenden/veralteten Daten | Messenger `AcknowledgeInstance`; Component `HMI_ReadControl`; Anwendung `ServiceDiagnostics`; HMI `DiagnosticsManager.js`, `RequestManager.js` |
| 2.12 | OPC-UA-Markierungen und Access-Attribute; Live-Verbindung und passende Symbole bleiben erforderlich | MAIN-Deklaration, `GVL_RUNTIME`, `ST_RUNTIME_STATUS`, HMI-Symbolzugriff |
| [2.13 Simulation und Erweiterung](../../Masterproject2/00_Documentation/thesis/content/02_architecture/13_simulation_and_extension.tex) | UR-Netzwerksimulation, getrennte Mecademic-ADS-Brücke, gesampelte Rückmeldungen, begrenzter Befehlsumfang | `sim.py` (`parse_script`, `Simulator.sample`, `main`); `meca_ads.py`; `config.yaml` |
| 2.13 | Simulierter Gripper/Objektzustand und auf Feedbackfelder beschränkte Runtime-ADS-Schreibzugriffe; nötige Anpassung an gruppierte Anwendungsinputs | `sim.py`; `runtime_ads.py` (`snapshot`, `write_feedback`); `config.yaml`; `GVL_RUNTIME`, `ST_CELL_DEVICE_INPUT` |
| 2.13 | Manuelle Point-Datei-/Stationssynchronisierung, Backup/Änderungsprüfung, gesondertes PLC-Laden, BRF/WRF/CRF, Posekonvention | `point_sync.py`, `point_store.py`, `plc_pose.py`, `frame_ads.py`, `tool_sync.py`; PointManager `LoadAllFromFile`, `ParseLoadBuffer`, `SaveAllToFile` |
| 2.13 | Adapter-/Feature-/Skill-Verantwortungen und eigener Aufgabeninhalt | Communication `SupportsCommand`, `SubmitCommand`, `ProcessCommand`; UR-Adapter `HW_SupportsCommand`, `Encode`; Executable `OnExecute`, `StartExecution`, `AcquireResources`; Sequence `RegisterExecution`, `WaitForExecution` |
| 2.13 | Quellprojekt, Export, Installation, Consumer-Auflösung und Client-Symbole; keine Aktivierung durch Updater | `RUNTIME.plcproj`; `Update-ROBLIB-v3.ps1`; `docs/library-update.md` |

## Präzisierungen gegenüber den älteren Grundlagen

- Während der Arbeit wurde MAIN um Geräte, Tools und Skills erweitert. Der abschließende Abgleich verwendet die gruppierten Geräte-/Skill-Aufrufe, `ServicePermitLoss`, den Stop-Latch und die gerätebezogenen Eingänge. Das reduzierte Alpha/Gripper/PICK-Beispiel bleibt eine didaktische Auswahl. Der benannte Zielpunkt lautet im abschließenden Settings-Stand `Pick`.
- Die Simulationsquellen enthalten einen Runtime-ADS-Feedbackhelfer mit flachen Signalnamen. Die Anwendung verwendet inzwischen `IN_UR_ALPHA`/`IN_UR_SIM` mit `ST_CELL_DEVICE_INPUT`. Eine passende Zuordnung ist noch nötig; es wird keine fertige Verbindung zwischen diesen beiden Ständen behauptet. Der Text übernimmt keine Deployment-Adressen.
- Die Point-Synchronizer-Implementierung unterstützt BRF, WRF und CRF; die ältere Kurzbeschreibung in `POINT_SYNC.md` nennt noch ausschließlich BRF. Maßgeblich für den neuen Text sind `point_sync.py`, `point_store.py` und `frame_ads.py`.
- PointManager und `ST_StoredPoint` enthalten inzwischen optionale Gelenkdaten. Der Python-Exporter behandelt Joint-Referenzen jedoch noch als gesonderte Formatgrenze: Sein Export wird ohne ausdrückliche Drop-Option abgelehnt. Der Text verspricht deshalb keinen verlustfreien Austausch dieser Felder über jeden Exportweg. Die zuvor als geplant beschriebene Gelenkerweiterung in 2.5/2.6 sollte im späteren Gesamtdurchlauf erneut abgeglichen werden.
- Die HMI verwendet getrennte Verfahren für einmalige Requests und den fortlaufenden Jog-Hold. Der PLC-Heartbeat ist bei einem Alter unter 500 ms gültig; daraus wird keine physische Stoppzeit abgeleitet.
- Quittieren ändert nicht den Active/Resolved-Zustand. Die Revision gilt für den aktuellen Diagnosesnapshot; auch eine Änderung an der Liste kann einen erneuten Lesevorgang nötig machen.
- `SelectTool` im Anwendungsstart bestätigt die bereits bereitgestellte TCP-Konfiguration. Es wird nicht als SetTCP-Übertragung beschrieben.
- Die 30 Sekunden betreffen den MotionDevice-Stop-Bestätigungsfehler. Ein FAULTED-Zustand oder Timeout wird nicht als Stillstandsbeleg verwendet.

## Beispiele und Abbildungen

Zwei kurze ST-Ausschnitte zeigen die drei Roboterverbindungen von PICK und die Übernahme der Execution-ID aus der StartExecution-Receipt. Beide werden gegen `InitializeApplication` beziehungsweise `ServicePickRequests` geprüft. Das Request-Listing setzt die vorherige Vorbereitung und Freigabe voraus.

Request 101, Execution 37 sowie die relativen Wege 100/40/140 mm sind ausdrücklich illustrative Werte. Die relativen Wege erklären den veränderten Endpunkt bei erneutem Senden; sie sind keine gemessene Stoppstrecke.

Die zwanzig neuen Platzhalter C2-39 bis C2-58 sind im [Bildplan](thesis-chapter-02-image-placeholders.md) beschrieben. Kapitel 2 enthält damit 58 Abbildungspositionen: 38 bereits vorhandene Bildeinbindungen in 2.1–2.9 und zwanzig neue Platzhalter in 2.10–2.13. Die Definition des Platzhalterbefehls liegt im Kapitel-Wrapper `content/02_architecture.tex`; die bisher eingebundenen Bilder bleiben erhalten. Es wurden keine fertigen Bilder oder Screenshots erzeugt.

Das [maschinenlesbare Prüfprotokoll](thesis-chapter-02-sections-10-13-verification.json) hält Quellen, Methoden/Funktionen, Fingerabdrücke und die Textprüfungen fest. Im Rahmen dieser Dokumentationsarbeit wurden keine Änderungen an PLC-, HMI- oder Simulationscode vorgenommen. Parallel geänderte Quellen wurden für die betroffenen Erklärungen erneut abgeglichen; das Protokoll bezeichnet den abschließend gelesenen Stand.
