# Thesis 2.4–2.6 — Quellabgleich und Textprüfung

Die drei Abschnitte sind auf Englisch im vereinbarten einfachen Stil ausgearbeitet. Als Anlagenkontext dient der Demonstrator; das reduzierte Alpha-/Gripper-/PickAt-Beispiel erklärt einzelne Zusammenhänge. Daraus wird kein abgeschlossener Gesamtaufbau von MAIN abgeleitet.

**Keine Kompilierung, keine PDF-Erzeugung und keine Vorschauausgabe wurden durchgeführt.** Die Prüfungen betreffen Quellen, Text, Dateiverweise und die Struktur der LaTeX-Dateien. Eine abschließende Layoutprüfung bleibt für das Ende vorgesehen.

## Inhalt und maßgebliche Quellen

| Abschnitt | Aussagen / Beispiele | Geprüfte Quellstellen |
| --- | --- | --- |
| [2.4 Communication and native adapters](../../Masterproject2/00_Documentation/thesis/content/02_architecture/04_communication_and_adapters.tex) | Request-/Feedback-Weg, Annahme versus Abschluss, passende Command-ID, native Vorbereitung/Start, Freshness | `FB_F2_Communication.SubmitCommand`, `ServiceCycle`, `ProcessCommand`, `ProcessFeedbackFreshness`, `SupportsCommand`; `FB_F3_UnitCommunication.CommandCompletionConfirmed` |
| 2.4 | UR-Kanäle und unterstützte Operationen | UR-Transport-/Dashboard-/Script-/RTDE-Deklarationen; Adapter `HW_SupportsCommand` für UR, Mecademic, Beckhoff, XENAX und Baumer; `FB_D3_Axis.ValidateCommand`; UR `Encode` |
| [2.5 Motion, geometry and authority](../../Masterproject2/00_Documentation/thesis/content/02_architecture/05_motion_and_geometry.tex) | Absolute BRF/WRF/CRF-Ziele, relative TRF-Bewegung, TCP als Rotationszentrum, gültiger Stillstand vor relativer Auflösung | `FB_U_FrameManager.FrameInBase`, `ResolveRelativeTarget`; MotionDevice `ResolveAbsoluteTarget`, `ResolveRelativeTarget` |
| 2.5 | Default-Dynamics, mm/s → m/s, native Grenzen, getrennte Beschleunigungsprüfung | MotionDevice `ResolveCommand`, `CheckMotionParameters`; UR `Encode`; UR-Transport `BuildScript`; Settings-DUTs |
| 2.5 | Motion-Zugriff und Freigabe erst nach Stillstandsprüfung | `FB_F2_MotionManager.AcquireMotion`, `ReleaseMotion` |
| [2.6 Tools and reusable features](../../Masterproject2/00_Documentation/thesis/content/02_architecture/06_tools_and_features.tex) | Tool-Auswahl, Commissioning-Acknowledgement versus nativer TCP-Befehl, Bare-Flange-Fall, ausstehende TCP-Bestätigung | Manipulator `SelectTool`, `SynchronizeTCP`, `TCPIsSynchronized`, `ServiceCycle`, `ValidateCommand` |
| 2.6 | Greiferfeedback und unabhängige Objektbestätigung | `FB_E4_PickAt.ObjectConfirmed` sowie seine Grip-/Objektprüfungen in `OnExecute` |
| 2.6 | Zehn Punktplätze, Editierkopie, SaveEditedPoint versus Dateispeicherung, gesperrtes Laden bei Edit/Dirty/FileBusy | PointManager-Deklaration, `BeginEdit`, `Save`, `SaveEditedPoint`, `LoadAllFromFile`, `ParseLoadBuffer`, `ServiceFiles`; MotionDevice `TouchupEditedPoint` |
| 2.6 | Translation/Orientierung/Gelenk-Jog, Heartbeat und 500-ms-Freshness | Jog `PrepareCartesianStep`, `PrepareJointStep`, `ServiceCycle` |
| 2.6 | Eingangsbedingungen; Palettenposition reservieren und bestätigte Platzierung einmal zählen | Safety `AddCondition`, `Update`; PalletManager `NextPosition`, `ReservePosition`, `ConfirmPlacement` |

## Inhaltliche Korrektur

**Ergänzung nach Nutzerentscheidung:** Die Thesisabschnitte zu MoveJ und PointManager beschreiben inzwischen die gewünschte Speicherung von Gelenkwinkeln und HMI-Konfigurationswahl als **geplante Erweiterung**. Die nachfolgende Quellfeststellung bleibt der Ausgangsstand. Der [Implementierungsprompt](ai-prompt-taught-joints-and-movej.md) definiert die nötigen Code- und HMI-Änderungen. Die Erweiterung wurde in diesem Arbeitsschritt nicht implementiert.

`ST_StoredPoint` speichert ID, Name, Pose-Art, Referenzrahmen und sechs kartesische Positions-/Orientierungswerte. `ST_Target` enthält Rahmen und Pose. Beide enthalten im geprüften Quellstand keine mitgelernten Gelenkwinkel. Explizite Gelenkbewegungen verwenden separate Gelenkdaten. Die gewünschte Ergänzung im Thesistext ist deshalb als geplant formuliert, nicht als bereits vorhandene Fähigkeit.

## Beispiele und Bilder

- 10 mm im Basis-/Werkzeugrahmen bei um 90 Grad gedrehtem Werkzeug.
- 25 mm/s = 0.025 m/s; 50 mm/s überschreiten ein beispielhaftes 0.025-m/s-Limit.
- Pick und Jog konkurrieren um dieselbe Bewegungserlaubnis.
- Geschlossener Greifer ist nicht gleich bestätigtes Werkstück.
- Editierkopie, aktive Punkte und Datei sind verschiedene Stände.
- Palettenreservierung zählt noch keine Platzierung; wiederholte passende Bestätigung zählt nicht doppelt.

Diese Beispiele sind erklärende Situationen, keine gemessenen Testläufe oder Empfehlungen für reale Bewegungsparameter. Dreizehn neue Bildplatzhalter sind in der [Bilddatei](thesis-chapter-02-image-placeholders.md) als C2-11 bis C2-23 beschrieben.

[Maschinenlesbares Prüfprotokoll](thesis-chapter-02-sections-04-06-verification.json): Quellfingerabdrücke und methodengenaue Zuordnung zum geprüften Arbeitsbaum. Die endgültigen Bildassets werden später eingefügt; diese Bearbeitung benötigt keine Grafikdateien.
