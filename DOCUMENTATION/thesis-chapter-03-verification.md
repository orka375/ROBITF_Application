# Kapitel 3 und Anwendungsteil von Anhang B — Überarbeitung und Codeabgleich

**Later recheck:** [ROBITF_APP consistency review](robitf-app-text-recheck.md) records the renewed code checks and corrections in related thesis sections. It takes precedence for those updated statements.

Kapitel 3 ist vollständig in einfachem Englisch neu ausgearbeitet. Es führt vom Demonstrator über einen PickPlace-Lauf auf Alpha zur Zellkoordination und zum Engineering-Ablauf. Der Anwendungsteil von Anhang B enthält die zugehörigen aktuellen Symbole und kurzen Beispiele. Die englischen Texte erklären Funktionen und Abläufe ohne Versionsvergleiche oder Prüfberichtssprache.

**Keine Kompilierung, PDF-Erzeugung, Testausführung, Simulation, Library-Installation oder Hardwareaktion wurde durchgeführt.** Es wurden nur Dokumentationsdateien geändert. Die Prüfung ersetzt keinen TwinCAT-Build oder Gerätelauf.

## Maßgeblicher Quellstand

Während der Arbeit wurde die Anwendung weiter umgebaut. Das Projekt liegt unter `ROBITF_Application/ROBITF_APP/ROBITF_APP.sln`. Der abschließende Text folgt dem neueren Stand mit `GVL_Alpha`, `GVL_Tools`, `GVL_Skills`, `GVL_Cell` und `GVL_Processes`. MAIN enthält die expliziten Konfigurations- und Aufrufgruppen. `GVL_Processes.P_DEMO` verwendet `FB_Process_Demo` mit fünf enthaltenen Prozeduren.

Die zwischenzeitlich entfernten Quellen aus `ROBITF_Application_Cell` sind kein fehlender Prozess des abschließenden Geräteprojekts: Der Prozess liegt jetzt unter `ROBITF_Application/.../POUs/Processes`. Frühere Aussagen zu einer Alpha-Spezialisierung mit zwingender Gelenkreferenz, den flachen GVL_SETTINGS/GVL_RUNTIME-Pfaden, einem lokalen PICK-Request-Helfer oder dem leeren Zellablauf wurden nicht in den abschließenden Text übernommen.

Das physische Demonstrator-Setup und der Materialfluss bleiben erhalten. Die Quellen belegen die vorhandenen Verbindungen und Sequenzen; ein erfolgreicher Gesamtbuild oder physischer Zelllauf wird nicht behauptet. Das JSON-Protokoll hält sowohl die während der Arbeit geänderten Quellen als auch die abschließenden Fingerabdrücke fest.

## Überarbeitete Teile

| Teil | Inhalt |
| --- | --- |
| Equipment und Ablauf | Die fünf Geräte, der Weg einer Scheibe und die fünf Prozeduren. |
| Anwendung vorbereiten | Aktuelle GVL-Instanzen, Setup/Konfiguration, separate Komponentenstarts und wiederholte Aufrufe. |
| PickPlace verbinden | Roboterbefehle, Ressourcen, Feedback, aktive Tool-Identität und Gimatic-Verbindungen. |
| Punkte und Bewegungen | Pick/Place, BRF/WRF/CRF, TCP, Werkzeug-Zminus-Anfahrt, getrennte lineare/Gelenkdynamik. |
| HMI und Teach | Punktedit/aktiver Bestand/Datei, optionale Gelenkerfassung, veröffentlichte Parameter und gesonderte Ausführungsfreigabe. |
| Ein Transfer | Annahmebeleg, Execution-ID, konkrete MoveJ-/MoveL-Reihenfolge, Greiferrückmeldung und Endergebnis. |
| Zellprozess | Rezeptkopie, Startbedingungen, Fetch/Delta parallel, danach Load/Handover/Palletize, Ressourcen und Materialzustand. |
| Engineering | Einfaches Fixture-Beispiel und Grenzen der Simulationsnachweise. |
| Anhang B, Anwendungsteil | Aktuelle Pfade, Aufruf-/Parameter-/Request-Beispiele, HMI-Konfiguration, Zielauflösung, Dispatch und Prozesssymbole. |

Der Stäubli-/SlowPull-Erweiterungsteil des Anhangs ab `Complete Stäubli application configuration` ist bytegleich erhalten. Er bleibt zusammen mit Kapitel 5 zu migrieren.

## Technische Präzisierungen

- **Instanzen:** Alpha ist `GVL_Alpha.UR_ALPHA : FB_A4_Robot_UR`, der Greifer `GVL_Tools.TOOL_GIMATIC : FB_A5_Gripper_Gimatic`, PickPlace `GVL_Skills.S_A_PP : FB_E4_PickPlace`.
- **Aufrufe:** MAIN ruft Geräte, Tools, Skills, Prozeduren/Prozess und CELL ausdrücklich auf. Die Geräte verwenden hier den expliziten Servicepfad für ihre enthaltenen Features. Registrierung und Owner-Verbindung sind keine automatische zyklische Ausführung.
- **Parameter:** `Configure_Skills` weist `S_A_PP_pp` einmal an `S_A_PP.Param` zu. Ein später geänderter Draft muss vor der nächsten Anfrage erneut zugewiesen werden. Das HMI-Schreiben des Drafts bewirkt diese Kopie nicht automatisch. Der Skill übernimmt danach seine eigene Kopie bei Annahme.
- **Anfahrt:** Die aktuellen PickPlace-Parameter verwenden Werkzeug-Zminus und 50 mm. Der Anfahrpunkt liegt daher 50 mm entlang positivem Werkzeug-Z vom Ziel entfernt. Das bedeutet nicht automatisch „oberhalb in BRF“.
- **Geschwindigkeit:** Die langsamen linearen Schritte verwenden 40 mm/s. Die Gelenkanfahrt verwendet mit Vorgabe null die Gerätedefaults; Alpha hat 1,6 rad/s und 2 rad/s² konfiguriert.
- **Bewegungsfolge:** Die letzten Bewegungen zu Pick und Place sind MoveL. Reise- und Rückzugsbewegungen sind MoveJ. Der optionale Middle-Punkt ist ausgeschaltet; am Ende folgt nicht automatisch HOME oder WAIT.
- **Gelenkdaten:** Gespeicherte Gelenkführung ist verfügbar, aber nicht pauschal für jeden Alpha-Skill vorgeschrieben. Modus, gültige Daten, Gelenkgrenzen und Adapterunterstützung bestimmen die Verwendung.
- **Toolsensoren:** Die aktuellen Tool-Settings schalten Grip-/Release-Sensoren ausdrücklich ab. Teilrückmeldung ist eine eigene Einstellung und muss zur tatsächlichen Bereitstellung passen. Ein ungültiger vorhandener Sensor wird nicht als fehlend behandelt. Erfolgreiche native Befehle bleiben nötig; sensorloser Erfolg ist keine unabhängige Werkstückmessung.
- **HMI:** `BindHmi` veröffentlicht PickPlace und `GVL_Skills.S_A_PP_pp`, erlaubt Parameterbearbeitung im Descriptor, setzt manuelle Ausführung aber auf FALSE. Zusätzlich müssen Live-Control/Caller-Einstellungen freigegeben sein. Die Beispiele benennen diese zusätzlichen Konfigurationsschritte ausdrücklich.
- **HMI-Registry:** Die Anwendung veröffentlicht `GVL_Cell.HMI_REGISTRY`. Der HMI-Client hat noch einen anderen Defaultpfad; der Anhang fordert die passende Clientkonfiguration statt eine fertige Verbindung zu behaupten.
- **Aufträge:** Annahme, aktueller Lauf und Ergebnis bleiben getrennt. Das PLC-Beispiel kopiert den Draft, sendet einmal eine neue Anfrage und verfolgt genau deren Execution-ID über `GetExecutionResultById`.
- **Zellfolge:** Der konkrete Prozess startet FetchDisc und DeltaToLoad zusammen und wartet mit `WaitForAll`. LoadDelta, Handover und AlphaPalletize folgen nacheinander. Ein alter Prioritätsscheduler oder fortlaufende Batch-Auswahl wird nicht behauptet.
- **Handover:** Die Prozedur reserviert fünf Geräte einschließlich Kamera. Charlie hält den Button; Delta und frische Landmark-Messung laufen parallel; Alpha räumt vor Charlies Rückzug den Übergabebereich.
- **Materialzustand:** AlphaPalletize bestätigt den Palettenplatz vor der Rückfahrt und hält `bPlacementCommitted`. Der Prozesszähler wird erst nach erfolgreichem Abschluss der gesamten Prozedur erhöht. Eine fehlgeschlagene Rückfahrt macht den Platz nicht leer.
- **Wiederanlauf:** `Feedback.bStateReconciled` ist eine ausdrücklich bereitzustellende Zustandsbestätigung. CELL Reset misst keine Scheibenpositionen und startet nicht automatisch eine neue Produktion.

Maßgeblich sind MAIN mit `Configure_*`, `UpdateSkillInputs`, `Cycle_*` und `BindHmi`, die genannten GVLs, `FB_Process_Demo` und seine Prozeduren sowie die Library-Methoden `OnValidateExecution`, `OnAcceptParameters`, `BuildTarget`, `MoveStep`, `GripStep`, `LoadSkillPoint`, `RegisterExecution`, `WaitForAll`, `DelegateExecutionResource` und die öffentlichen Result-/Stop-Schnittstellen. Für das HMI wurden RegistryClient, ExecutionManager, ParameterManager und deren Typen herangezogen.

## Bilder, Stil und Verweise

Elf neue Kapitelplatzhalter und zwei Anhangsplatzhalter stehen bei den betreffenden Erklärungen. Der vorhandene Use-Case-Entwurf bleibt als Planungsbild erhalten und wurde visuell gelesen. Der [separate Bildbrief](thesis-chapter-03-image-placeholders.md) beschreibt alle Grafiken, Dateinamen, Labels und fachlichen Grenzen. Eine vorhandene PNG ersetzt ihren Platzhalter automatisch.

Die Abschnitte führen von Equipment zu Vorbereitung, Zielen, Bedienung, Ausführung und Zellkoordination. Architekturdetails stehen hinter passenden Verweisen auf Kapitel 2. Die Anhangslistings sind ausgewählte Quellausschnitte oder ausdrücklich benannte Beispiele, keine vollständigen Programme.

Die statische Prüfung umfasst 47 aktive TeX-Dateien. In Kapitel 3 und im überarbeiteten Anwendungsteil von Anhang B bleiben keine offenen Verweise. Vier alte Architekturverweisstellen verbleiben in Kapitel 5 und im unveränderten SlowPull-Teil von Anhang B. Es gibt keine fehlenden Einbindungen, doppelten Labels, fehlenden Zitatquellen oder unausgeglichenen Umgebungen. Der Stäubli-/SlowPull-Teil ist über seinen unveränderten SHA-256-Fingerabdruck abgesichert.

Das [JSON-Protokoll](thesis-chapter-03-verification.json) enthält Quell-/Dokumentfingerabdrücke, Listings und die statischen Ergebnisse. Satzbild, Compilerkompatibilität und Gerätebetrieb bleiben den späteren Prüfungen vorbehalten.
