# Jog-Korrektur und Nachprüfung

## Umgesetztes Verhalten

- Power-on und Brake-release werden beim Kaltstart bis zur verbundenen, freien Dashboard-/Remote-/Idle-Schnittstelle vorgemerkt. Power-on wird zuerst ausgegeben. Ein neuer RTDE-Zustand bestätigt Power, bevor Brake-release folgt. Rückweisungen oder ein Timeout setzen Fehler E306; es gibt keine blinde Wiederholung nach Fehlern. Power-off bzw. zurückgenommene Anforderungen verwerfen vorgemerkte Starts.
- Die Bereitschaftsmeldung an Kommunikation, Gerät und HMI entspricht der Bereitschaft zum tatsächlichen Dispatch, einschließlich Robotmode 7 und abgeschlossener Power-/Brake-Anforderung.
- Application-Jog verwendet 25 mm/s, 100 mm/s² sowie 0,1 rad/s und 0,2 rad/s². Diese Werte liegen innerhalb der vorhandenen UR-Transportgrenzen; die Grenzen wurden nicht angehoben.
- Orientierungs-Jog Rx/Ry/Rz verwendet `MoveJRelativ` mit AngularVelocity/AngularAcceleration. Das absolute Ziel wird weiterhin aus dem gewählten Frame berechnet. Es ist eine gelenkinterpolierte Bewegung zur gewünschten Orientierung, keine linear interpolierte TCP-Bahn. Translation bleibt `MoveLRelativ`.
- HMI-Parameter, Custom Frame und Stop bekommen neue IDs aus dem gemeinsamen Komponentenraum. Parameter-/Frameannahme wird vor der Erfolgsmeldung in der SPS-Rückmeldung geprüft. Ein Stop-Receipt wird nicht als bereits bestätigter Stillstand dargestellt.
- Beim Release schreibt das HMI zuerst `bHeld=FALSE` und alle Richtungen FALSE ohne neue Heartbeat-ID. Erst danach folgen ID-Ermittlung und der explizite Stop-Auftrag. Auch bei Fehlern während der Stop-ID-Ermittlung ist der Hold damit bereits neutralisiert.
- Bei einem normalen Jog-Abbruch markiert Jog nach bestätigtem Stop und erfolgreicher Lease-Freigabe `bStopRearmReady`. Das Gerät quittiert nur den eigenen, korrelierten, bestätigten Jog-Stop im fehlerfreien EXECUTING-Zustand. Externe Stops, Lifecycle-Abbruch, Commandfehler und Timeouts erhalten keine automatische Quittierung. Der nächste Hold benötigt erneut den neutralen HMI-Handshake.
- Bewegungsreservierungsfehler werden mit dem tatsächlichen Diagnosegrund zum Jog-HMI übertragen. Fehlgeschlagene Continuous-Vorbereitung wird ebenfalls diagnostiziert und gestoppt. Das Warten auf Stillstand zwischen zwei Continuous-Schritten hat einen Timeout.

## Zusätzliche Compiler-/HMI-Korrekturen

Die vom Benutzer eingefügte Fehlerliste aus Version 0.1.0.7 wurde bearbeitet:

- `FB_F2_Communication.HMI_ReadControl`: Connect/Disconnect liefern `ST_RequestReceipt`; ungültige `stDiagnostic =>`-Argumente entfernt. Abgelehnte Receipts werden in die Komponenten-Diagnose übernommen.
- `EXECUTION.plcproj`: direkte Referenz auf `Tc2_Standard` ergänzt, damit `LEN` und `CONCAT` in der Execution-Bibliothek verfügbar sind.
- Vier Server-Erweiterungen verweisen auf den vorhandenen Ordner `ROBITF_Application/Packages` statt auf den nicht vorhandenen Ordner `ROBITF_HMI/Packages`. Die restliche Serverkonfiguration wurde nicht fachlich geändert.
- Die lokalen Variablen `check` im UR-Adapter heißen `setupCheck`, um die Namensmehrdeutigkeit zu beseitigen. Die Dashboard-Sendelänge wird explizit von INT nach UDINT konvertiert.

## Wiederholbare Prüfungen

### HMI

`node --test ROBITF_HMI/tests/request-manager-jog.test.cjs`: **6/6 bestanden**.

Geprüft wird der echte RequestManager mit gemockter ADS-/DOM-Schnittstelle: neue Parameter-/Stop-IDs und PLC-Annahme, neutraler Heartbeat vor dem ersten Hold, genau eine Richtung, Release ohne Watchdogauffrischung und zweiter Hold nach Pointer-up, Fokusverlust, Pointer-cancel und Page-hide. Freigabeverlust während Hold führt ebenfalls zur Neutralisierung.

Der Beckhoff-HMI-MSBuild lief mit **0 Fehlern und 0 Warnungen** durch. Protokoll: [jog-hmi-build.log](jog-hmi-build.log).

### UR-Simulation und Projektverträge

Aus `ROBITF_Library/Simulation/UR_RoboDK`:

```powershell
python -B -m unittest -v test_sim_runtime test_jog_lifecycle test_application_jog_contract test_joint_reference
```

**29/29 bestanden.** Die bewusst eingespeisten Fehlerfälle protokollieren erwartete FAILED-Meldungen, die Tests selbst bestehen.

- Echter lokaler TCP-Verkehr zu `Simulator.script`, `Simulator.dashboard` und `Simulator.rtde`; nur das RoboDK-Stationsobjekt wird ersetzt. Die echten `Robo.motion`, Pose-/Einheitenumrechnung und Zielprüfung werden verwendet.
- Kaltstart über Dashboard Power-on → Brake-release; Jog mit laufender Bewegung und RTDE-Status 2; Dashboard-Stop mit Status 4; zweiter Jog mit neuer Kennung bis Status 3, passendem Opcode und Idle-Rückmeldung.
- Alle 25 Richtungs-/Zielvarianten erreichen den zugeordneten RoboDK-Aufruf: 6 MoveL und 19 MoveJ einschließlich Orientierungs-Jog und Align TCP Z.
- Geschlossene Bremsen und Safety-Stop verhindern neue RoboDK-Bewegungen.
- Application-Dynamik gegen tatsächlich gebundene Transportdefaults, übereinstimmende IP/Ports, alle 25 HMI-Richtungsbindungen gegen die PLC-Mailbox, Stringfunktionsreferenz, korrekte Connect-/Disconnect-Aufrufsignatur sowie vorhandene HMI-Erweiterungsdateien geprüft.
- Bestehende ReadDI-Testvorbereitung um den erforderlichen verbundenen, eingeschalteten Controller ergänzt; fehlender Controller wird zusätzlich explizit als Ablehnung getestet. Point-Store-Tests berücksichtigen den bereits vorhandenen V2-Vertrag, der persistierte Gelenkreferenzen ohne Migration ablehnt.

Die breitere Test-Discovery enthält zusätzlich den separaten Meca-ADS-Testbereich. Dort bleiben zehn Fehler in bestehenden Checkpoint-/Fixture-Tests (`motion_task=None`, `fifo_capacity=None` und Checkpointzustände). An der Meca-Implementierung wurden keine Änderungen vorgenommen; diese Tests gehören nicht zum hier verwendeten Application-UR-Jog-Pfad.

`python -B tools/check_diagnostic_declarations.py` aus ROBITF_Library: **0 Signaturabweichungen**.

### PLC-Bibliotheken und Application

Die Bibliotheken werden über `Update-ROBLIB-v3.ps1 -BumpVersion` als neue Version 0.1.0.8 exportiert und lokal installiert. Die Application verwendet Wildcard-Platzhalter; eine neue Versionskennung verhindert die Wiederverwendung alter gleichnamiger Bibliotheks-Caches.

`tools/Build-Application.ps1` baut eine separate PLC-Kopie ohne HMI-Designer und ohne alte lokale Library-/Compile-Caches. Es erfolgt keine Aktivierung und kein Download. Der erste Versuch mit der vollständigen, bereits geöffneten Solution blieb beim Laden der XAE-Automation hängen; nur die eigene Automationsinstanz wurde beendet. Die Benutzerinstanz wurde nicht beendet. Die automatische Freigabeprüfung erlaubte keine zusätzliche Computer-Use-Fenstereinsicht; die weitere Prüfung erfolgt per CLI/COM und Protokoll.

Der isolierte PLC-Build für `Debug|TwinCAT RT (x64)` ist erfolgreich: `LastBuildInfo=0`. Alle sechs von der Application verwendeten ROBITF-Bibliotheken wurden in Version 0.1.0.8 aufgelöst. Protokoll: [jog-build.log](jog-build.log).

## Nachweisgrenze

Die Testclients erzeugen Skripte im Format des PLC-Transports. Sie führen keinen IEC-ST-Code aus. Die PLC-Quellen werden durch den Compiler geprüft und ihre Zustandsübergänge zusätzlich im Code kontrolliert. Es wurde keine laufende SPS verändert und keine echte RoboDK-Station bewegt. Ein Live-Gesamttest erfordert den Build und Download der Application mit den neuen Bibliotheken sowie die gestartete, korrekt benannte Simulationsstation. Ein bestandener Offline-Test wird nicht als bereits erfolgter Live-Gesamtdurchlauf dargestellt.


## Live-Nachtest mit laufender SPS, HMI und RoboDK

Nach Freigabe durch den Benutzer wurde die laufende Simulations-SPS `192.168.250.30.1.1:851` geprüft. Ihre Roboter-IP ist `192.168.250.200`, entsprechend `sim.py`.

- Der initiale Roboterzustand war NOT_READY trotz laufender Kommunikation und gültigem Stillstandsfeedback. Eine normale HMI-Sequenz Stop → Reset → Recover → Start stellte den Lifecycle her.
- Das veraltete HMI-Jog-Schema wies `nRequestId` als `UNEXPECTED_FIELD` zurück (Serverfehler 3005). Die Jog-C/S-Schemata wurden mit den PLC-Deklarationen abgeglichen. Der Benutzer aktualisierte anschließend das PLC/HMI-Mapping live.
- Nach Recovery war eine erneute Tool-Auswahl nötig. Sie erfolgte über die öffentlichen HMI-Komponenten-/Manipulator-Mailboxen, ohne interne Zustände oder Freigaben zu überschreiben. Die neue Tool-Auswahl bestätigte TCP-Synchronisierung.
- Über einen echten, 3,5 Sekunden gehaltenen J1+-Button im Chrome-HMI bewegte sich J1 von **6,36° nach 16,36°**. Danach wurde der Button losgelassen.
- Ein zweiter echter HMI-Jog über J1− bewegte J1 wieder von **16,36° nach 6,36°**. Damit sind HMI → PLC-Jog → UR-Transport → sim.py → RoboDK und erneutes Joggen nach einem fertiggefahrenen Schritt live nachgewiesen.
- Abschließende ADS-Werte: Roboter EXECUTING, TCP synchronisiert, Jog operational, Stillstand TRUE, kein Jog pending, keine Motion-Lease, Command-ID 4, kein letzter Jog-Ablehnungsgrund.

### Im Live-Test zusätzlich gefundene offene Fälle

Ein früherer Test mit Loslassen **während** der Bewegung bewegte J1 um 6,36° und stoppte korrekt. Danach ging das Gerät jedoch mit Fehler **303 / Device operational permission lost** auf FAULTED. Der Transport selbst hatte keinen gelatchten Fehler. Während des korrelierten funktionalen Stops wird die Kommunikation vorübergehend unsynchronisiert; die unbedingte Operational-Prüfung des Geräts wertet dies als Fehler, bevor die normale Jog-Stop-Quittierung greifen kann. Die erfolgreichen beiden HMI-Nachtests ließen den jeweiligen Schritt vollständig ausfahren; sie beweisen keine Behebung dieses Frühabbruchfalls.

Außerdem kann `MAIN.NewLifecycleRequest()` nach HMI-Anforderungen eine kleinere ID als die globale Request-Historie erzeugen. Live wurde `UR Start: Request ID expired from bounded history; use a strictly increasing ID` beobachtet. Dadurch wird die automatische Tool-/Robot-Startfolge nach manueller Recovery blockiert. Diese zusätzlichen PLC-Ursachen sind in der laufenden Version 0.1.0.8 noch nicht korrigiert.


## Stop-/Recovery-Korrektur (Folgestand)

Live-Ursache von Fehler 307: Das Gerät wartete auf Stop-Request 4 / Generation 5. Ein nachfolgender HMI-Stop auf der Kommunikation ersetzte deren einziges Ergebnis durch einen anderen Request / Generation 6. Der native Stop war bestätigt, aber die Bestätigung des ursprünglichen Requests war nicht mehr abfragbar.

Korrekturen in den Quellen:
- Kommunikations-Stopergebnisse und Status werden gemeinsam mit Caller und Generation in einer begrenzten Historie aufbewahrt und gezielt nach Request-ID abgefragt.
- Der Kommunikations-HMI-Stop läuft bei gebundener Motion Authority über das Gerät. Fremde Stop-Anforderungen verhindern automatisches Jog-Rearming.
- Während eines akzeptierten Stop-Vorgangs wird allein die vorübergehende Synchronisationsabweichung toleriert; Hardware-, Safety-, Feedback-, Authority- und Fehlerprüfungen bleiben aktiv.
- Frische interne Request-IDs berücksichtigen Lifecycle-Historie, HMI-IDs und den letzten Geräte-Stop. Die Application prüft alle beteiligten Komponenten vor der ID-Vergabe und bewertet deren tatsächlichen Zustand nach einer Recovery erneut.
- Normales Jog-Loslassen soll dadurch keinen künstlichen Gerätefehler und keinen Verlust der TCP-Synchronisierung auslösen. Echte Fehler invalidieren TCP weiterhin.
- Beim Kaltstart wird eine echte native Stop-/Queue-Bestätigung angefordert, bevor die Bereitschaft aufgebaut wird.
- Erwarteter Pointer-Release wird im HMI nicht mehr als Jog-Fehler protokolliert.

Der Compilerfehler C0032 in `FB_0_Component.NextRequestId` wurde korrigiert: Das Maximum wird als ULINT berechnet; erst nach Prüfung `< 16#FFFFFFFF` erfolgt die explizite Konvertierung nach UDINT. Bei erschöpftem ID-Bereich bleibt das Ergebnis 0, statt eine ID wiederzuverwenden.

Validierung dieses Stands: 29 Python-Simulations-/Contract-Tests und 6 HMI-RequestManager-Tests bestanden; HMI-Build erfolgreich; 0 Diagnostik-Signaturabweichungen. Diese Tests ersetzen keinen Live-Nachweis des IEC-Stopablaufs. Bis zum erfolgreichen Application-Build und Download bleibt die laufende SPS auf dem vorherigen Stand. Der Live-Test Loslassen während Bewegung → erneutes Joggen ist für diese neuen Korrekturen noch nicht nachgewiesen.
