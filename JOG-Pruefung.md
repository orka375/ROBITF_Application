# Jog-Prüfung: Application → HMI → SPS → sim.py → RoboDK

> Historischer Befund vor der Korrektur. Die anschließend umgesetzten Änderungen und aktuellen Prüfergebnisse stehen in [JOG-Nachpruefung.md](JOG-Nachpruefung.md).

## Ergebnis und Nachweisgrenze

Die Route ist implementiert, aber mit den vorhandenen Application-Startwerten nicht durchgängig ausführbar. Es gibt konkrete Blockaden beim Einschalten, bei der Dynamik, bei HMI-Parameteranforderungen und beim erneuten Joggen nach einem Bewegungsstopp.

Geprüft wurden die Application-Solution, das darin referenzierte ROBITF_HMI, die zugehörigen Bibliotheksquellen in ROBITF_Library und deren Simulation/UR_RoboDK/sim.py. Masterproject2 ist eine andere Implementierung und wurde nicht als Application-Ausführungspfad verwendet. Alle 66 Methoden von FB_F2_Jog wurden gelesen; die nachfolgende Matrix beschreibt ihre Voraussetzungen. Die aufgerufenen Methoden der darunterliegenden Bewegungs-, Kommunikations-, Frame- und Transportkette wurden mitgeprüft.

Dies ist eine Quellcodeprüfung mit ergänzenden Offline-Ausführungen. Es wurde kein Jog an eine laufende SPS oder eine echte RoboDK-Station gesendet. Die Application referenziert Bibliotheken über Wildcard-Platzhalter (`ADAPTER, * (Robitf)` usw.), nicht direkt über Quellprojekte. Deshalb beweist die Prüfung nicht, dass die auf einer SPS geladene Bibliotheksversion diesen Quellen entspricht. Am Funktionscode wurden keine Änderungen vorgenommen.

## Konkrete Befunde

### 1. Kaltstart verliert Power-on- und Brake-release-Anforderungen

`GVL_RUNTIME.bPowerOnRequest` und `bBrakeReleaseRequest` sind von Anfang an TRUE. `MAIN.ApplyInputs()` reicht beide unverändert weiter. Der UR-Transport verarbeitet sie mit `R_TRIG` vor dem Verbindungsaufbau. Die Ausgabe an das Dashboard setzt dagegen bereits verbundene, freie Kommunikation, gültiges Idle-Feedback, Remote-Bestätigung und Bewegungsfreigabe voraus.

Die einmalige Startflanke wird beim kalten Verbindungsaufbau verbraucht. Später werden die Anforderungen nicht wiederholt. `Simulator.State` startet mit `powered=False` und `brakes=False`. Ohne externe, später erzeugte Flanken bleibt das simulierte Gerät unpowered und `Operational()`/Jog-Freigabe aus. Werden beide Flanken gleichzeitig nachgeliefert, hat Power-on durch die ELSIF-Kette Vorrang; Brake-release muss zeitlich getrennt folgen.

Quellen: GVL_RUNTIME.TcGVL:11–12, MAIN.ApplyInputs; FB_A0_Transport_UR.TcPOU:81–83 und 372–382; sim.py:121 und Simulator.dashboard.

### 2. Jog-Dynamik überschreitet die gebundenen Transportgrenzen

`FB_A4_Robot_UR.BindSettings()` bindet `UR_TRANSPORT.SET_UR` an `SET_UR_ALPHA.COMM`. Die Application überschreibt dort die folgenden Maximalwerte nicht. Damit gelten die Defaults aus ST_Settings_Comm_UR. Bei `GlobalSpeedOverride=100` ergibt sich:

| Bewegung/Parameter | Application-Jog | Transportmaximum | Folge |
|---|---:|---:|---|
| MoveL-Geschwindigkeit, auch Rx/Ry/Rz | 200 mm/s → 0,2 m/s | 0,025 m/s = 25 mm/s | E313 |
| MoveL-Beschleunigung | 1000 mm/s² → 1 m/s² | 0,1 m/s² = 100 mm/s² | E314, sobald die Geschwindigkeit passt |
| Gelenkgeschwindigkeit | 1,6 rad/s | 0,1 rad/s | E311 |
| Gelenkbeschleunigung | 2 rad/s² | 0,2 rad/s² | E312, sobald die Geschwindigkeit passt |
| Align-TCP-Geschwindigkeit | 0,25 rad/s | 0,1 rad/s | E311 |
| Align-TCP-Beschleunigung | 2 rad/s² | 0,2 rad/s² | E312, sobald die Geschwindigkeit passt |

Die Setter im Jog akzeptieren diese Werte teilweise ausdrücklich: LinearVelocity bis 1000 mm/s, JointVelocity/AngularVelocity bis 2π rad/s. Eine Annahme im Jog ist daher kein Nachweis für eine Annahme im Transport. `BuildScript()` lehnt vor dem TCP-Versand ab; `sim.py` erhält dann keinen Bewegungsbefehl.

Ein reduzierter globaler Override skaliert nur die Geschwindigkeit, nicht die Beschleunigung. Er beseitigt diesen Konflikt deshalb nicht vollständig. Die Jog-HMI-Mailbox bietet außerdem keinen Beschleunigungsparameter an.

Quellen: GVL_SETTINGS.TcGVL:25 und 44–49; ST_Settings_Comm_UR; FB_A4_NativeUnitAdapter.HW_PrepareCommand; FB_A5_Comm_UR.Encode; FB_A0_Transport_UR.BuildScript.

### 3. HMI-Jog-Parameter und expliziter Stop bekommen keine frische Request-ID

`RequestManager.featureMailboxes.JOG` hat kein `request:true`. Die Vergabe in `feature()` wird somit für Jog übersprungen. `publish()` führt lediglich den ADS-Write aus; auch dort wird keine ID vergeben. Der Release-Pfad in `bindJog()` verwendet ebenfalls die unveränderte Mailbox-ID.

Die SPS ruft für `bStop`, `bApplyParameters` und `bSetCustomFrame` dagegen `HMI_NewRequest()` auf. ID 0 und wiederverwendete IDs werden mit 29001 abgelehnt. Parameter und Custom Frame können dadurch über die gezeigte HMI-Implementierung nicht zuverlässig angewendet werden. Mit initialer ID 0 wird bereits die erste Anforderung abgelehnt.

Offline mit dem tatsächlichen RequestManager und gemocktem ADS nachgewiesen: `feature(..., 'JOG', 'bApplyParameters', ..., {field:'fLinearVelocity', value:20})` schreibt `bApplyParameters=true`, `fLinearVelocity=20`, aber `nRequestId=0`.

Das Hold-to-run-Richtungssignal verwendet den Heartbeat und ist davon unabhängig. Beim Loslassen werden `bHeld` und die Richtung trotzdem FALSE geschrieben. Der Bewegungsabbruch über den zyklischen Hold-Pfad bleibt damit vorhanden, auch wenn der zusätzliche `bStop`-Mailboxbefehl abgelehnt wird.

Quellen: RequestManager.js:110, 414, 573–585 und 689–697; FB_F2_Jog.HMI_ReadControl; FB_0_Component.HMI_NewRequest.

### 4. Loslassen während laufender Bewegung sperrt weitere Jog-Befehle

Bei Hold-Verlust in Jog-Zustand 1 folgt Zustand 2 mit `StopMotion()`. Das Gerät setzt `_stopRequested=TRUE` und `MOTION.Inhibit('Functional stop pending')`. Nach bestätigtem Stop und Lease-Freigabe geht Jog über Zustand 3 wieder nach 0.

Die Gerätesperre bleibt jedoch bestehen: `PollStop()` setzt lediglich `_stopConfirmed`, aber löscht `_stopRequested` nicht. Der nächste Zyklus setzt `JOG.bRecoveryInhibit` wegen `_stopRequested`. `ClearFunctionalStop()` könnte die Sperre nach bestätigtem Stillstand aufheben, wird im untersuchten Pfad nur aus `ConfirmRecovered()` aufgerufen. Weder Jog noch die Application quittieren einen normalen Jog-Stop auf diesem Weg.

Damit braucht ein weiterer Jog nach einem unterbrochenen Schritt eine zusätzliche explizite Freigabe/Recovery. Ein vollständig fertiggefahrener Einzelschritt, der über Zustand 3 freigibt, löst diese funktionale Stopsperre nicht aus. Der Befund gilt deshalb besonders für Loslassen, Watchdogverlust oder Richtungswechsel während Zustand 1.

Quellen: FB_F2_Jog.ServiceCycle Zustände 1/2/3; FB_D2_MotionDevice.StopMotion, PollStop, ClearFunctionalStop, ConfirmRecovered und ServiceCycle.

### 5. Verweigerte Bewegungsreservierung bleibt im Jog ohne konkrete Diagnose

`_device.AcquireMotion(...)` kann unter anderem wegen einer bestehenden Ressourcenzuordnung, fehlendem Stillstand, Bewegungsbesitz, Inhibit oder ungültiger Evidence 0 zurückgeben. Die Methode liefert dazu `stDiagnostic`.

Jog erfasst diesen Ausgang nicht. Bei Token 0 wird kein `SubmitCommand()` ausgeführt, aber `_rearm` wird TRUE. Der Bediener muss loslassen und neu drücken; `sLastReject` und die Jog-Diagnose erhalten dabei nicht den tatsächlichen Ablehnungsgrund. `bOperational` allein deckt diese Besitz- und Stillstandsbedingungen nicht vollständig ab.

Quellen: FB_F2_Jog.TcPOU:377–395; FB_D2_MotionDevice.AcquireMotion; FB_F2_MotionManager.AcquireMotion.

### 6. Kartesische Rotationsgeschwindigkeit verwendet den Linearparameter

`PrepareCartesianStep()` verwendet für alle sechs kartesischen Achsen `Read_fLinearVelocity()` und `Read_fLinearAcceleration()`. Rx/Ry/Rz ändern zwar die Orientierung um `fAngularStep`, verwenden aber ebenfalls MoveL mit den linearen Dynamikparametern. `fAngularVelocity` wird für Align TCP Z verwendet, nicht für normale Rx/Ry/Rz-Schritte. Auch die behauptete zusätzliche Winkelbegrenzung im Kommentar wird in diesem UR-Pfad nicht separat übertragen; Robo.motion setzt bei MoveL nur lineare Geschwindigkeit/Beschleunigung.

Das erklärt, warum ein geänderter AngularVelocity-Wert bei normalem Orientierungs-Jog nicht wirkt und warum auch reine Rotationsschritte am linearen Transportlimit scheitern können.

## Durchgängige Aufruf- und Freigabekette

| Stufe | Methode/Aufruf | Voraussetzungen bzw. Ablehnungsgründe |
|---|---|---|
| Projektbindung | Application Project1.sln | Referenziert ../ROBITF_HMI/ROBHMI; SPS verwendet installierte Bibliotheksplatzhalter. |
| HMI-Ziel | DeviceRegistry → DeviceManager | `ADS.PLC1.MAIN.UR_ALPHA.JOG`, Jog-ID 105 aus Robot-ID 100 + 5; `jogHoldEnabled:true`. ADS-Ziel ist PLC1 / NetID 192.168.250.30.1.1 / Port 851, Schreiben konfiguriert erlaubt. Erreichbarkeit und live Symbolzugriff nicht gemessen. |
| Bedienung | UC_Jog → bindJog | Nur primärer linker Pointer, aktives sichtbares/angehängtes Control, keine zweite Jog-Sitzung, gültige Komponentenidentität, freie Mailboxen. Keine Auslösung durch bloßes Click-Toggle. |
| HMI-Freigabe | refresh → jogPermitted | ControlEnabled, FeatureAvailable, Operational, ActualValid und passende Capability müssen TRUE sein; keine parallelen Lifecycle-/Featureanforderungen. |
| Hold-Aufbau | heartbeat | Erst neutrale Mailbox, frischer neutraler Heartbeat, 120 ms warten, PLC-Watchdogbestätigung; danach ca. 100-ms-Takt. Bei >=350 ms seit Sendezeit, abweichendem Heartbeat oder Ownership endet der Hold. |
| Application | InitializeApplication / ServiceLifecycle | Setup/Config muss angenommen sein; Verbindung, Start von COMM/MOTION/SAFETY/PM/JOG/Gripper, bestätigtes ausgewähltes TCP und Roboterstart. Lifecyclefehler verhindern weitere Startanforderungen. |
| Zyklus | FB_A4_Robot_UR.ServiceCycle | Setup, richtige Host-ID, neuer Zyklus >0, positive Zykluszeit und gültige Settings-Bindungen. Reihenfolge: Transport → Kommunikation → Gerät → Jog. |
| Gerätefreigabe | FB_D2_MotionDevice.Operational | Settings, unveränderte Bindung, Features/Device enabled; COMM/MOTION/SAFETY EXECUTING, Controller connected/operational/ready, frisches synchronisiertes Feedback, Remote-Autorität, keine Fehler-/Recoverypläne, Power, gültige Motion-Evidence und Safety-Erlaubnis. |
| Jog-Eingang | ServiceCycle | Enable, Permission, kein RecoveryInhibit/Stop, Jog EXECUTING. Genau eine unterstützte Richtung, für Kartesisch gültiger Frame; HMI-Steuerung aktiv, Heartbeat <500 ms, zuvor neutrale Freigabe. |
| Vorbereitung | PrepareDirection → PrepareCartesianStep / PrepareJointStep / PrepareAlignment | Gültige Richtung, Schritte/Dynamik endlich und positiv innerhalb der Jog-Grenzen, frische Command-ID, passender Jog-Zustand. Gelenk-/Kartesisch-/Align-Zweig werden getrennt aufgebaut. |
| Besitz | AcquireMotion | Gerät operational/EXECUTING, bestätigter Stillstand, kein funktionaler Stop, keine fremde managed resource; MotionManager EXECUTING, keine Sperre, aktuelle Evidence, gültiger Owner, freie/eigene Lease, Tokenraum nicht erschöpft. |
| Geräteeinreichung | SubmitCommand | ApplicationPermit, Settings, keine konkurrierende Execution/Resource, gültiger Token, Stillstand, kein Pending, frische ID. Abgelehnte IDs werden verbraucht. |
| Ziel/Geometrie | CheckMotionParameters → ResolveCommand / ValidateCommand / F_CheckMotionLimits | Relative Schritte aus gültigem Stillstandsfeedback in absolute BRF-Ziele umrechnen; TCP synchronisiert/physisch bestätigt; erlaubte Geschwindigkeiten/Kommandos; Gelenkgrenzen prüfen. Application begrenzt Joint 3 auf ±160°, übrige auf etwa ±360°. Kartesische Erreichbarkeit wird dadurch nicht bewiesen. |
| Frame | ResolveRelativeTarget / FrameInBase | BRF direkt; WRF benötigt Installation/World-Konfiguration, CRF bestätigten Custom Frame, TRF verwendet aktuelle TCP-Transformation. Pose und Delta müssen endlich bleiben. |
| Kommunikationsannahme | SubmitCommand → CheckCommandAdmission | Konfiguriert, EXECUTING, verbunden, bereit, DispatchPermitted, Command unterstützt, kein aktiver/unaufgelöster Vorgänger, kein Linkwechsel und neue ID. Unit-Admission prüft zusätzlich MotionAuthority. |
| Native Vorbereitung | ProcessCommand → HW_PrepareCommand | Transport gebunden, passende nicht schon gemeldete ID; Override endlich in 1..100%; Skalierung nur der Geschwindigkeit. Encode prüft Einheiten und Bereiche. |
| UR-Encoding | FB_A5_Comm_UR.Encode | Gelenke in rad; MoveL-Dynamik mm→m; BRF-Pose über F_UR_RpyToRotation von mm/RPY in m/Rotationsvektor. Keine doppelte Umrechnung in der Simulation. |
| Native Veröffentlichung | HW_StartCommand → PublishNative | Passende vorbereitete ID und frische Native-Sequenz; Command-ID ist getrennt vom Wire-Token. |
| Transportannahme | FB_A0_Transport_UR | Frisches gültiges RTDE, Remote-Bestätigung, Power, MotionPermitted, exklusive Programmkontrolle, kein Fehler/Stop/Recovery, verifiziertes Idle; ID >0, Wire-Sequenz <=2³¹−1 und noch nicht gemeldet. |
| Skriptaufbau | BuildScript → ClearScript / AppendLine | Dynamikgrenzen aus obiger Tabelle; Jointziel ±2π, kartesische Koordinaten je ±2 m, Rotationsvektorkomponenten je ±π; Skriptbuffer frei und ausreichend. |
| TCP-Versand | SendBuffered → FB_A0_UR_Script | Interface enabled, gültige IP, aufgebautes Skript, kein Busy/Error; Verbinden → Senden → Schließen auf Port 30002, eigene Timeouts. Versand allein ist keine Ausführungsbestätigung. |
| Simulationsempfang | Simulator.script → parse_script | Vollständiges Programm bis `end` oder EOF; Lese-Timeout 2 s, Größenprüfung, unterstütztes numerisches URScript, genau sechs Zielwerte, Register 24 >0. Register 24 enthält hier den Native-Wire-Token, Register 25 den Opcode. |
| Simulationannahme | execute → work | Kein anderer Worker; RoboDK verbunden, Remote, Power, Bremsen gelöst, kein Stop/Sicherheitsfehler. Fehler wird als Register-Status 4 gemeldet. |
| RoboDK-Auslösung | call_robot → Robo.motion | Aufruf seriell unter Lock; Gelenke rad→deg, MoveL-Dynamik m→mm; BRF-Ziel mit inverser aktiver PoseFrame in Stationsreferenz umrechnen; `MoveJ(..., blocking=False)` bzw. `MoveL(...)`. RoboDK kann unerreichbare Ziele ablehnen. |
| Ausführungsende | work → busy / at_target | Busy muss enden und Ziel erreicht sein; Toleranz Gelenke 0,001 rad, kartesisch 1 mm / 0,002 rad; Simulations-Timeout 120 s. Stop/Remote-/Safety-/Verbindungsverlust liefert Fehler. |
| Rückweg | sample → RTDE → F_UR_CommandFeedback → GetCommandResult | Nur erfolgreich gesampelte Daten aktualisieren den Feedback-Zeitstempel. Token, Opcode und Status müssen passen; FINALIZED/SUCCESS braucht bestätigtes Ende/Idle. Jog prüft zusätzlich seine Command-ID, verwaltet Timeout und gibt erst bei Stillstand die Lease frei. |

Die IP `192.168.250.200` stimmt zwischen Application-COMM und `config.yaml / ur5e.listen_host` überein. Die Ports 29999/30002/30004 stimmen ebenfalls überein. Als RoboDK-Robotername verlangt diese Konfiguration `UR5e`. Das tatsächliche Vorhandensein des Namens, Netzwerkinterfaces und der Station wurde nicht live verifiziert. README-Verweise auf `MAIN.UR_SIM` gehören teilweise zum anderen Beispiel und sind kein Beleg für die Application-Symbolbindung.

## Jog-Zustandsprüfung

| Interner Zustand | Verhalten | Mögliche Blockade |
|---|---|---|
| 0 | Idle; auf neue Hold-Flanke vorbereiten, Lease erwerben und Befehl einreichen. | Rearm noch gesetzt, letzter Hold noch TRUE, ungeeignete Richtung/Frame, ungültige Dynamik/ID oder Lease=0. Bei Lease=0 fehlt der konkrete Diagnoseausgang. |
| 1 | Auf passendes CommandResult warten. | Timeout standardmäßig 30 s; Fehler/Aborted führt nach 2; Hold-/Freigabeverlust ebenfalls nach 2. Erfolg nach 3 oder bei Continuous nach 4. |
| 2 | Genau einen korrelierten Stop anfordern und neue Stop-Sequenz/Stillstand abwarten. | Stop abgelehnt, Request-ID-Raum erschöpft, ABORTED oder Stop-Timeout standardmäßig 10 s. Keine automatische Freigabe bei fehlendem Stillstand. |
| 3 | Bei gültiger stationärer Evidence Lease freigeben und nach 0. | Ungültige Evidence oder abgelehnte Lease-Freigabe halten den Zustand. Die funktionale Gerätestopsperre aus Zustand 2 bleibt bestehen. |
| 4 | Continuous: erst bei erneut bestätigtem Stillstand nächsten endlichen Schritt mit neuer ID senden. | Freigabe/Hold/Lease verloren →3. Ungültige nächste ID oder fehlgeschlagene Vorbereitung bleiben ohne erfasste Vorbereitungsdiagnose in 4; es gibt hier keinen eigenen Warte-Timeout. |
| sonst | Fehler melden, funktionalen Stop einleiten. | Keine erfolgreiche Ausführung aus unbekanntem Zustand. |

Continuous Jog besteht hier aus einzelnen vollständig abgeschlossenen Schritten mit Stillstandsprüfung. Es ist kein nativer kontinuierlicher Geschwindigkeitsbefehl. Für einen neuen Hold ist nach Abbruch/Einzelschritt die Neutralstellung erforderlich. Der initiale Wert `_rearm=TRUE` ist damit sinnvoll und wird durch den neutralen HMI-Handshake aufgehoben.

Lifecycle: UNAVAILABLE → INITIALIZING → NOT_READY → READY → STARTING → EXECUTING ist der normale Startweg. Nur EXECUTING erlaubt Jog. STOPPING/FAULTED setzen Rearm und bei laufender Bewegung Zustand 2. STOPPED/FAULTED benötigen explizite Reset-/Recovery-Anforderungen; NOT_READY/READY dürfen keine Bewegung auslösen. Die reine Jog-Ready-Prüfung testet nur `_device<>0`; die übrigen Voraussetzungen kommen erst aus Host und Bewegungsannahme.

## Weitere Parameter- und Diagnosebesonderheiten

- Alle Schritte müssen >0 sein; lineare Schritte höchstens 1000 mm, Winkel-/Gelenkschritte höchstens π rad. Ein 10-mm-/10°-Startschritt ist in diesem Bereich. Auch ein linearer Schritt prüft zusätzlich den konfigurierten AngularStep.
- HMI zeigt Winkel teilweise in Grad; der SPS-Mailboxvertrag verwendet rad. Die Eingabetrigger rechnen Grad mit π/180 um. Gelenke werden erst in Robo.motion in Grad umgerechnet.
- Parameter-Apply ist nicht atomar: Die Setter werden nacheinander ausgeführt. Ein später ungültiger Wert kann die Gesamtannahme FALSE setzen, obwohl frühere gültige Felder bereits geändert wurden. Der erste Fehler bleibt erhalten.
- CRF kann als Enum angenommen werden, obwohl noch kein Custom Frame bestätigt ist; der konkrete Bewegungsversuch scheitert dann an der Frameverfügbarkeit. Gleiches Prinzip bei WRF-Konfiguration.
- Command-IDs sind UINT 1..65535 ohne impliziten Wrap. Native-Sequenzen und Heartbeat sind davon getrennt. ID-Erschöpfung liefert 0 und verhindert neue Schritte; sie wird nicht durch wiederholtes Drücken repariert.
- E311–E317 werden vor dem Versand mit konkretem Wert/Limit erzeugt. ProcessCommand übernimmt native Ablehnungen vor der generischen Bereitschaftsprüfung; CaptureCommandFailure übernimmt Code, Command-ID und Grund in Jog-Status/Warning. Das gilt nicht für die nicht erfasste Lease-Verweigerung und den Vorbereitungsfehler in Zustand 4.
- Der Simulator begrenzt v/a nach unten auf 0,001; dies validiert nicht die Jog-Parameter und kann sehr kleine erlaubte Werte verändern. Seine Geschwindigkeitsskalierung kann zusätzlich zur PLC-Skalierung wirken, wenn ein RTDE-Speed-Slider gesetzt wurde.

## Ausgeführte Offline-Prüfungen

1. Startwerte aus den tatsächlichen GVL-/DUT-Dateien extrahiert und verglichen: alle fünf betroffenen Dynamikfelder überschreiten die geltenden Maxima.
2. Tatsächlichen `RequestManager.feature()` in Node mit gemockten HMI-/ADS-Schnittstellen ausgeführt: Apply wird mit ID 0 geschrieben; die SPS-Voraussetzung einer frischen nichtnull ID ist verletzt.
3. 25 repräsentative Skriptvarianten durch die echten `parse_script → execute → work → Robo.motion`-Methoden geführt: zwölf kartesische, zwölf Gelenk- und ein Align-Ziel. RoboDK-Item vollständig gemockt; Ergebnis 12 MoveL- und 13 MoveJ-Aufrufe und jeweils Status 3. Die Skripte wurden für diesen Test erzeugt, nicht von einer laufenden SPS übertragen. Dies ist kein dynamischer Test des IEC-ST-Codes oder der echten Kinematik.
4. Power aus, Bremsen zu, Remote aus, Safety-Stop und RoboDK offline separat eingespeist: jeweils Status 4 und kein zusätzlicher RoboDK-Move.
5. Vorhandene Suite `python -B -m unittest -v test_sim_runtime`: 14 Tests ausgeführt, 13 bestanden, einer fehlgeschlagen. `test_read_di` erwartet Erfolg bei fehlender RoboDK-Verbindung; die aktuelle `work()`-Methode weist den Aufruf vorher mit `ConnectionError: RoboDK unavailable` zurück. Dieser bestehende Testfehler liegt außerhalb des Jog-Bewegungszweigs.

Die Python-Asyncio-Tests blockierten zunächst innerhalb der Sandbox beim Anlegen des lokalen socketpair, bevor der Testkörper begann. Nach begrenztem Diagnoseabbruch wurden sie mit genehmigter Ausführung außerhalb der Sandbox wiederholt. Der zusätzliche Bewegungstest verwendete ebenfalls ausschließlich ein gemocktes RoboDK-Item.

## Korrekturrichtung

1. Power-on und Brake-release als getrennte, nach bestätigter Verbindung/Remote/Idle ausgegebene Anforderungen behandeln und ihre Ergebnisse beobachten.
2. Jog-Dynamik mit den tatsächlich geltenden Transportgrenzen abstimmen. Innerhalb der vorhandenen Grenzen wären höchstens 25 mm/s, 100 mm/s², 0,1 rad/s und 0,2 rad/s² zulässig. Eine Erhöhung von Transportgrenzen wäre eine gesonderte Inbetriebnahmeentscheidung.
3. Für Jog-Parameter/Custom Frame/Stop frische Request-IDs aus dem gemeinsamen Komponentenraum vergeben, einschließlich Release-Pfad; Bestätigung prüfen.
4. Einen ausdrücklichen, bestätigten Freigabeweg nach normalem Jog-Stop vorsehen, der funktionale Sperre, Stillstand und Lease korrekt behandelt.
5. AcquireMotion- und Continuous-Vorbereitungsdiagnosen in den Jog-Status übernehmen. AngularVelocity-Vertrag für Rx/Ry/Rz klären und passend implementieren.

Nach diesen Änderungen bleibt ein Live-Nachweis erforderlich: neue Command-ID im Jog → native Sequenz → SCRIPT RECEIVED → MOTION ACCEPTED/RUNNING → RoboDK-Zielbewegung → FINISHED/RTDE-Status 3 → passendes FINALIZED/SUCCESS → Lease frei. Zusätzlich sind frühes Loslassen, zweiter Jog nach Stop, Watchdogverlust, Parameteränderung und Grenzverletzungen zu prüfen.

## Vollständige Methodenliste von FB_F2_Jog

Die Liste ist aus den 66 Methodendeklarationen der geprüften XML-Datei erzeugt. Fehlermeldungen sind wörtliche lokale Codebedingungen; ihr Vorhandensein beweist keine erfolgreiche Live-Ausführung.

| Methode | Annahmebedingung / Ablehnungsgrund bzw. Funktion |
|---|---|
| `Bind` | ; Jog Bind requires a non-null motion binding, unbound feature, nonzero owner and UNAVAILABLE lifecycle |
| `ConfirmRecovered` | ConfirmStopped() AND NOT bHeld; HMI-Hold wird separat über den Watchdog neutralisiert. |
| `ConfirmStopped` | Nur _state=0 AND _token=0. |
| `On_StateEnter` |  |
| `OnReadyCheck` | Nur _device <> 0. |
| `ServiceCycle` | Host-/Zyklusprüfung, HMI-Watchdog, Richtung/Frame, Rearm, Zustände 0/1/2/3/4; siehe Hauptprüfung. |
| `SetStep` | ; Jog step requires idle/preparing state, released hold and a fresh nonzero command ID; Jog step supports relative linear/joint moves or relative joint arrays only; Jog step velocity must be finite and within (0, 1000000] |
| `PrepareCartesianStep` | ; Cartesian jog axis must be within 1..6; Cartesian step must be within (0,1000] mm and angular step within (0,pi] rad; Cartesian acceleration must be finite and within (0,1000000] mm/s^2 |
| `PrepareJointStep` | ; Joint index must be 1..6 and step within (0,pi] rad; Joint acceleration must be finite and within (0,1000000] rad/s^2 |
| `PrepareAxisStep` | ; Axis step must be within (0,1000] mm and acceleration within (0,1000000] mm/s^2 |
| `PrepareDirection` | ; Jog direction must be 1..24 or alignment direction 25; Axis-mode jog supports X plus/minus directions only |
| `JogXPlus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogXMinus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogYPlus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogYMinus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogZPlus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogZMinus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogRxPlus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogRxMinus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogRyPlus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogRyMinus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogRzPlus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogRzMinus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint1Plus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint1Minus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint2Plus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint2Minus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint3Plus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint3Minus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint4Plus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint4Minus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint5Plus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint5Minus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint6Plus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `JogJoint6Minus` | bEnable AND bPermission AND NOT bRecoveryInhibit; setzt genau das zugehörige Richtungsbit. Bei gewählter HMI-Quelle ersetzt ServiceCycle diese Applikationseingänge. |
| `SetLinearStep` | ; SetLinearStep requires idle jog and a finite value within (0,1000] mm |
| `SetAngularStep` | ; SetAngularStep requires idle jog and a finite value within (0,pi] rad |
| `SetLinearVelocity` | ; SetLinearVelocity requires idle jog and a finite value within (0,1000] mm/s |
| `SetAngularVelocity` | ; SetAngularVelocity requires idle jog and a finite value within (0,2*pi] rad/s |
| `SetJointStep` | ; SetJointStep requires idle jog and a finite value within (0,pi] rad |
| `SetJointVelocity` | ; SetJointVelocity requires idle jog and a finite value within (0,2*pi] rad/s |
| `SetFrame` | ; Jog frame must be BRF, WRF, TRF or CRF; Jog frame can only change while idle; Axis-mode jogging requires BRF |
| `StopJog` | Setzt _stopMethod; keine eigene Annahmeprüfung oder Stopbestätigung. |
| `ConvertStepUnits` | ; Jog step units can only change while idle; Linear step must be (0,1000] mm; angular/joint steps must be (0,pi] rad |
| `SetCustomFrame` | ; Custom frame requires idle jog, released hold, no pending custom frame and finite pose |
| `GetCustomFrameRequest` | Nur bei _customPending TRUE; gibt die angeforderte Pose aus. |
| `ConfirmCustomFrame` | Delegiert an ConfirmCustomFrameWithFailure. |
| `ConfirmCustomFrameWithFailure` | ; Custom frame confirmation rejected; host supplied no detail |
| `UpdateFrameDisplay` | Übernimmt Anzeige-/Custom-Frame-Daten und Validitätsbits; kein Bewegungsauftrag. |
| `PrepareAlignment` | ; TCP alignment requires a bound idle robot, alignment support and a fresh nonzero ID; TCP alignment requires valid stationary finite pose feedback; Alignment velocity must be (0,2*pi] rad/s and acceleration (0,1000000] rad/s^2; TCP alignment cannot determine a horizontal orientation axis |
| `HMI_UpdateStatus` | Überträgt Ausgänge/Diagnosen zum HMI; kein Bewegungsauftrag. |
| `HMI_ReadControl` | Autorisierung, frische Request-ID, Idle und Setterbereiche; echo der angewendeten Parameter; siehe Befunde. |
| `BindSettings` | Bindet SET_B an SET und ruft geerbte Bindung; keine Bewegung. |
| `Read_fJointStep` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fJointVelocity` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fLinearStep` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fAngularStep` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fLinearVelocity` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fAngularVelocity` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fLinearAcceleration` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_fAngularAcceleration` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_eFrame` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_tJogCommandTimeout` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `Read_tJogStopTimeout` | Liest gebundene Settings, sonst FB-Eingang; keine eigene Bereichsprüfung. |
| `GetJogFrame` | Read_eFrame(); keine zusätzliche Verfügbarkeitsprüfung. |
| `CaptureCommandFailure` | Übernimmt Grund, ID, Fehlercode und schreibt Warning; erfindet bei fehlendem Grund keinen Erfolg. |
