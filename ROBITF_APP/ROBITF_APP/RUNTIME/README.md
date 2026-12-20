# ROBITF V2 — Application-Importentwurf

Lokaler Entwurf zum späteren Verschieben in die Anwendung. Es wurde kein vorhandenes PLC-Projekt
verändert und keine PLC heruntergeladen. Die gesperrten Application-Ordner wurden nicht gelesen.

## Central permissions

`GVLs/GVL_Permissions.TcGVL` contains the existing shared permission conditions.
The 18 shared BOOLs default to `FALSE`; `nHmiCallerId` retains CELL's existing
default of `9000`. Set the applicable shared flags there. `MAIN.ApplyPermissions`
maps them before setup and on every scan to the bound settings, all 20 declared
skills, the demo process and its five procedures, jogging, transports and grippers.
Changing manual-execution, parameter-editing or jog UI permissions also refreshes
the published registry metadata and revision without changing component ownership.

The separate individual-confirmation section contains two robot mounting
confirmations, five tool TCP confirmations, landmark calibration, the three
tool-change confirmations, process-state reconciliation and the empty-pallet
confirmation. These 13 values initialize to `TRUE` as requested and remain
independently editable in the GVL. When P_DEMO clears state reconciliation after
an unsuccessful execution, MAIN copies that clear back to
`GVL_Permissions.bStateReconciled`; it is not automatically re-enabled next scan.

Existing door, E-stop, IO-validity, docking, zone, contact, retract, standstill,
resource-grant and caller/owner checks still apply. The shared motion permission
is ANDed with the existing cell conditions before procedure zone gates run.
ALPHA's transport now receives the resulting device motion permission too.
The common HMI caller ID does not override executable ownership: an executable
with a different owner still rejects direct HMI lifecycle control.

Live equipment feedback, command requests, recovery capabilities and other
commissioning inputs remain at their original integration points. In particular,
this GVL does not manufacture valid IO, gripper stopped-state evidence, native
output configuration, output initialization or recovery support.

## Inhalt

- GVLs: Alpha, Delta, Charlie, Foxtrott, Cameras, Tools, Skills, Processes, Cell, HMI, Permissions.
- MAIN mit eingebetteten privaten Methoden für Setup, Konfiguration, Zyklus und IO.
- Konkrete V2-Named-Point-Skills GoTo und MoveTo.
- Application-Parameter-DUTs; MultiView- und Rezeptparameter aus V1 übernommen.
- ST/ enthält lesbare Gegenstücke und einzelne MAIN-Methoden. Importiere entweder die TwinCAT-Objekte
  oder übernimm die ST-Listings, nicht beides als doppelte Objekte.
- docs/V1_Configuration_Reference.compst enthält die aus dem erlaubten V1-Projekt gelesenen Konfigurationen.

## Import

1. COMMON, CORE, FEATURES, DEVICES, ADAPTER, EXECUTION und CELL passend zum vereinbarten TODO-Stand referenzieren.
2. DUTs und POUs/Skills hinzufügen; die zwei verbleibenden Spezialbausteine gemäß docs/ASSUMED_APPLICATION_API.md bereitstellen.
3. GVLs und MAIN als vorhandene TwinCAT-Elemente importieren. MAIN enthält seine Methoden bereits.
4. MAIN einmal in der SPS-Task aufrufen; cTaskCycleTime auf die tatsächliche Taskzeit einstellen.
5. Eindeutige IDs im Zielprojekt reservieren (siehe docs/component-ids.json).
6. Physische IO, NC_AXIS, JS_INIT, Mecademic-PDOs und echte Sample-Sequenzen verbinden.
   Native Transportberechtigungen, TCP-/Werkzeugbestätigungen und Klassifikation direkt an den
   vorhandenen Eingängen anbinden. Diese werden im Entwurf nicht künstlich freigegeben.
7. Auf dem PLC-Ziel vorhandene Punktdateien mit V1-Punktnamen weiterverwenden beziehungsweise importieren.
   MAIN setzt keine erfundenen HOME/SAFE/PHOTO/BUTTON-Ziele.
8. Später im Zielprojekt TwinCAT-Build und Inbetriebnahme durchführen.

## Einstellungen und bewusste Änderungen

- Pro Skill nur Instanz, Settings, Parameter; keine globalen Start-/Receipt-/Status-Hilfsvariablen.
- Alle fünf Werkzeuge ohne Grip-/Release-Sensoren.
- Kein MIGRATION-Variablenabschnitt, keine Fallback-Sicherposition/Toleranz, kein Flansch-TCP-Fallback,
  keine alten Stillstandsgrenzen, keine alten IK-/RTDE-Schalter.
- Keine entfernten AutoConfigure-/AutoRecovery-Basisfelder in ausführbaren Dateien.
- V1-Werte für IPs, Geometrie, Dynamik, Gelenkgrenzen, Zielnamen, Paletten und Skillparameter übernommen.
- StandardUnits werden durch den V2-Vertrag mm/rad und die Herstellerkonvertierung ersetzt.
- V1-Gelenkgrenzen waren Anzeigegrenzen: bEnforceJoints bleibt FALSE. Achsgrenzen werden explizit abgebildet.
- PickAt/DropAt verwenden bereits in V1 dieselbe Richtungsbedeutung wie V2: unverändert übernommen.
  PlaceAt/PickPlace verwenden in V1 Ziel-zu-Anfahrpunkt-Offsets: diese Richtungen werden für V2 umgekehrt.
  PressButton erhält den ursprünglichen Anfahrpunkt explizit über FB_App_PressButton.
- Native Transportlimits bleiben auf V2-Defaults; V1-Nenndynamiken erhöhen diese nicht automatisch.
- Delta/Foxtrott-Hominggeschwindigkeit bleibt als HOMING-Befehlsparameter erhalten.
- Kamera-Dateipersistenz UseParamFile/sFilePath, Achs-PositionTolerance/RequireHomedForPositioning,
  Achs-DefaultDeceleration/DefaultJerk, Tool-bAutoGripAfterDelay und PowerOverride haben nicht überall
  direkte Settings-Gegenstücke. Siehe docs/settings-mapping.md; keine wirkungslosen Legacy-Variablen.
- Simulationen UR_SIM und MECA_SIM sind entsprechend der vier besprochenen realen Units nicht enthalten.

## Status

Quellcode-Importentwurf. Auf ausdrückliche Anweisung wurden keine Tests und keine Kompilierung durchgeführt.
Demo-Prozess und seine fünf Procedures sind als Quellcode portiert; nicht hardwarevalidiert.
Insbesondere die fehlenden Spezialbausteine und die vorausgesetzten API-Änderungen stehen explizit in
docs/ASSUMED_APPLICATION_API.md. Eine abgeschlossene TODO-Liste wurde als Zielannahme behandelt,
nicht als im aktuellen Library-Quellstand nachgewiesene Tatsache.


## Demo-Procedures / HMI-Ergänzung

Siehe docs/DEMO_PROCESS.md, docs/HMI_LINKING.md und docs/TODO.md.
FB_Process_Demo ist jetzt enthalten; seine Procedures sind VAR_INPUT-Instanzen.
