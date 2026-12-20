# KI-Prompt — Gelenkwinkel in Punkten speichern und MoveJ konfigurieren

Den folgenden Auftrag kannst du als zusammenhängenden Prompt in einem Implementierungschat verwenden.

---

Implementiere die Erweiterung **Gelenkwinkel in PointManager speichern, die Gelenkkonfiguration für MoveJ einstellen und die notwendigen HMI-Controls ergänzen** durchgängig in ROBITF.

Arbeitsverzeichnis: `C:\Users\Fabian\Source\Repos\orka375`.

## Arbeitsgrundlage und Grenzen

- Code: `ROBITF_Library`, `ROBITF_Application`, `ROBITF_HMI`.
- Informationsgrundlage: `ROBITF_Library/docs` und `ROBITF_Application/DOCUMENTATION`.
- Neue technische Dokumentation und Änderungsbericht: `ROBITF_Application/DOCUMENTATION`.
- Verwende die aktuelle Bibliotheksimplementierung. Der Demonstrator liefert den Anlagenkontext; das kleine Alpha-/Gripper-/PickAt-Beispiel ist keine fertige Gesamtanwendung.
- Lies zutreffende Repository-Anweisungen und verfolge die vollständigen Aufrufwege vor Änderungen. Bestehende fremde Änderungen erhalten.
- **Nichts kompilieren. Keine PDFs erzeugen. Keine Libraries exportieren/installieren. Keine PLC aktivieren, downloaden oder laufende PLC-/HMI-Werte ändern.** Sinnvolle Offline-Prüfungen von Daten, Konvertierungen und bestehenden Skripten sind erlaubt.

## 1. Bedeutung der drei Bewegungsoptionen

Implementiere eine eindeutige Wahl, ohne vorhandene Befehle stillschweigend umzudeuten:

1. **Automatische Konfiguration:** Cartesian MoveJ verwendet das bestehende Verhalten, ohne gespeicherte Gelenkvorlage.
2. **Gespeicherte Konfiguration bevorzugen:** Cartesian MoveJ behält den tatsächlichen kartesischen Zielpunkt. Gespeicherte Gelenkwinkel dienen als Vorgabe/Startlösung für die Haltungsauswahl durch den Controller. Auch ein durch Offset oder Approach neu entstandenes Ziel muss exakt das neue kartesische Ziel bleiben.
3. **Explizites Gelenkziel:** Bewegung zu den ausgewählten Gelenkwinkeln über den vorhandenen Gelenkbefehl, zum Beispiel `MoveJJoints`. Das ist ein eigener Bewegungsmodus und darf nicht als bloßer Cartesian-Posture-Hint erscheinen.

Zeige die gewählte Bedeutung im HMI vor dem Request. Die Wahl eines Modus oder das Editieren von Winkeln darf niemals selbst Bewegung auslösen. Verwende einen zusammenhängenden typisierten Modus statt mehrerer widersprüchlicher BOOL-Schalter, sofern das mit den vorhandenen Verträgen vereinbar ist. Vorhandenes `bUseJoints` prüfen und eine eindeutige Migration/Zuordnung festlegen.

## 2. Punktdaten und Teaching

- Erweitere `ST_StoredPoint`, die benötigten Ziel-/Parameterstrukturen und die zugehörigen Interfaces um sechs Gelenkwinkel, einen expliziten Gültigkeitsstatus und die benötigte Modusinformation. Vorhandene `ST_Joint6`-Typen wiederverwenden.
- PLC-interne Winkel in Radiant. Keine implizite Normalisierung modulo 360 Grad; Mehrfachumdrehungen können relevant sein.
- Beim Teaching/Touchup nach Möglichkeit Pose und Gelenkwinkel aus demselben gültigen Feedbackstand erfassen. Prüfe bestätigten Stillstand und die tatsächliche Verfügbarkeit der Gelenkrückmeldung. Eine allgemeine Verbindungsanzeige oder ein initialisiertes Null-Array ist kein gültiges Gelenkfeedback.
- Nullwinkel sind legitime Werte: Gültigkeit nicht aus `J1…J6 <> 0` ableiten.
- Falls Gelenkfeedback fehlt, nicht alte Gelenke mit einer neu geteachten Pose als gültiges Paar erhalten. Fehlende Daten ausdrücklich ungültig setzen bzw. den Gelenk-Capture mit konkreter Ursache ablehnen. Bestehendes kartesisches Teaching soll bei fehlender Gelenkfähigkeit weiter möglich sein.
- Manuellen Gelenkentwurf auf endliche Werte und die tatsächlich konfigurierten Gelenkgrenzen prüfen. Entwurf, gespeicherte Werte und aktuelle Messwerte auseinanderhalten.
- Beim Ändern von Pose, Tool, Rahmen oder Roboterzuordnung ausdrücklich behandeln, ob vorhandene Gelenkdaten weiterhin als Messpaar oder nur als bewusst gewählte Startlösung gelten. Kein unbegründetes Gültigsetzen.

## 3. Datenfluss bis zum nativen MoveJ

Verfolge und aktualisiere die ganze Kette:

PointManager → benannter/edierter Punkt → Ziel-/Command-Parameter → Frame-/Offset-Auflösung → akzeptierter Snapshot → Device → Communication → Adapter → Transport/native Befehle → Ergebnis/Diagnose.

- Modus und Gelenkdaten müssen bei Annahme des Auftrags zusammen mit dem Ziel festgehalten werden. Spätere HMI-Edits dürfen den aktiven Auftrag nicht verändern.
- Unterstütze direkte benannte MoveJ-Aufträge und den Joint-Approach der Standard-Skills, insbesondere PickAt. Verhindere, dass ein Skill beim Bauen eines Approach-Ziels die gewählte Konfiguration verliert.
- MoveL darf nicht unbemerkt in einen Joint-Move umgewandelt werden.
- Explizite Joint-Targets benötigen ihre eigenen Winkel und Grenzprüfungen. Ein Offset für eine Cartesian-Pose darf nicht ohne definierte Bedeutung auf Gelenkwinkel angewendet werden.
- Eingestellter Modus muss über alle Interfaces und Kopierstellen erhalten bleiben; keine verlustbehafteten Zwischenstrukturen.

### UR

Prüfe die tatsächlich unterstützte native Schnittstelle und ihre Dokumentation. Falls eine IK-Startlösung wie `qnear` unterstützt wird, verwende sie für die endgültig aufgelöste Cartesian-Zielpose und führe das zugehörige Joint-Move aus. Die gespeicherten Gelenke dürfen bei einem versetzten Ziel nicht direkt als Bewegung zum ursprünglichen Teach-Punkt gesendet werden.

Die Posture-Vorgabe ist eine Auswahlhilfe, keine Garantie einer bestimmten kollisionsfreien Bahn. Unlösbare Ziele und native Fehler müssen korreliert zurückkommen. Die bestehenden Command-Register, IDs und Stop-Mechanismen erhalten.

### Mecademic und weitere Geräte

Prüfe, ob und wie der Adapter eine Gelenkkonfiguration unterstützt. Herstellerkonfigurationen nicht durch unbewiesene Gelenk-Vorzeichenregeln erfinden. Wenn eine verlässliche Zuordnung implementierbar ist, dokumentiere und prüfe sie. Andernfalls den angeforderten Konfigurationsmodus klar als nicht unterstützt ablehnen. Ein explizit angeforderter Hint darf nicht stillschweigend ignoriert werden.

Nicht jeder Gerätetyp hat sechs Gelenke: Keine vorgetäuschte Unterstützung für Achsen oder andere nicht passende Geräte.

## 4. Punktdateien und Kompatibilität

- Gelenkwinkel, Gültigkeit und relevante Moduswerte speichern/laden und über Snapshot-/Import-/Export-Wege erhalten.
- Vorhandene Dateien ohne diese Felder weiter laden: Gelenkdaten dann ausdrücklich nicht verfügbar; bisheriger automatischer Bewegungsmodus.
- Erweitertes Schema eindeutig erkennbar machen. Vorhandene Einheiten-/Formatmarker prüfen, keine Dateiformate ohne passende Leseränderungen umdeuten.
- Beschädigte/teilweise Gelenkdatensätze oder unbekannte Moduswerte mit konkreter Diagnose behandeln. Ungültige Daten nicht als verwendbare Nullwinkel ausgeben.
- Vorhandene Editier-, Dirty-, FileBusy- und Transaktionsregeln erhalten; fehlgeschlagene Imports dürfen keine halbe Punktdatenbank aktivieren.
- Gegebenenfalls `Simulation/UR_RoboDK/point_store.py` und `point_sync.py` sowie weitere betroffene Austauschwerkzeuge anpassen, damit sie Gelenkdaten weder verlieren noch falsch als gültig markieren.

## 5. HMI-Controls

Verwende die bestehenden UserControls und Request-Wege. Keine unabhängige zweite PointManager-Seite bauen.

Ergänze im Punkteditor und bei der Bewegungsanfrage:

- J1–J6 als editierbare Gelenkwinkel mit klarer Einheit; Grad im HMI sind möglich, aber explizit nach/von Radiant konvertieren.
- Aktuelle gemessene Gelenkwinkel getrennt von den gespeicherten/editierten Werten anzeigen.
- Anzeige „Gelenkdaten gültig / nicht verfügbar“ mit Grund, wo vorhanden.
- Aktion „Aktuelle Gelenke übernehmen“ unter den erlaubten Feedback-/Stillstandsbedingungen.
- Auswahl „Automatisch“, „Gespeicherte Konfiguration bevorzugen“ und „Explizites Gelenkziel“ mit kurzer verständlicher Erklärung.
- Explizites Speichern/Verwerfen der Änderungen über die vorhandenen Edit-/Save-Requests.
- Vor Bewegung erkennbar anzeigen, ob das Cartesian-Ziel oder die Joint-Werte maßgeblich sind. Fehlende/ungültige Werte und nicht unterstützte Modi mit Grund sperren.
- Bei Geräte-/Punktauswahlwechsel keine alten Gelenkentwürfe auf das neue Ziel übertragen.
- RequestManager, Draft-/Selection-Prüfungen und Rückmeldungen erweitern; neue Payloads benötigen frische Request-IDs und müssen mit dem tatsächlich angefragten Punkt/Gerät zusammenpassen.
- DUT-/ADS-Schemaänderungen in HMI-Parametertypen und vorhandenen Caches berücksichtigen. Nicht allein neue Eingabefelder zeichnen und die PLC-Übertragung vergessen.

## 6. Wichtige Einstiegspunkte

In `ROBITF_Library/TwinCAT Project1`:

- `COMMON`: `ST_StoredPoint`, `ST_Target`, `ST_CommandParam`, `ST_Joint6`, Command-/HMI-Strukturen und betroffene Interfaces. Dateien per Suche finden, nicht Pfade erraten.
- `FEATURES/POUs/Points/FB_F2_PointManager.TcPOU`: Teaching/Edit/Save, CSV, Snapshots, HMI.
- `DEVICES/POUs/Motion/FB_D2_MotionDevice.TcPOU` und `FB_D4_Manipulator.TcPOU`: benannte Ziele, Touchup, MoveJ, Frame-/Command-Auflösung.
- `EXECUTION/POUs/Skills/FB_E4_PickAt.TcPOU` und verwandte Standard-Skills: Parameter-Snapshots und Approach-/Target-Aufbau.
- `ADAPTER/POUs/Robot/FB_A5_Comm_UR.TcPOU`, `FB_A0_Transport_UR.TcPOU` sowie die Mecademic-Pendants: Encoding, native Konfiguration und Fehler.

In `ROBITF_HMI/ROBHMI`:

- `UserControl/Parameters/UC_PointEditor.usercontrol` und `.usercontrol.json`.
- `UserControl/Features/Points/UC_PointManager.usercontrol` und `.usercontrol.json`.
- `UserControl/Parameters/UC_MotionParameters.usercontrol` und zugehörige Definition.
- `Scripts/RequestManager.js` sowie die tatsächlichen Draft-/Geräteauswahl- und Symbolbindungen.

## 7. Aussagekräftige Offline-Prüfungen

- Punktdaten-Roundtrip einschließlich sechs Winkeln, Modus und Gültigkeit; vorhandene Dateien ohne Gelenkfelder.
- Ungültige/teilweise Daten, NaN/Inf, Gelenkgrenzen und unbekannte Modi.
- Teaching mit gültigem Feedback versus fehlenden/veralteten Gelenken; keine Kombination neuer Pose mit unbemerkt alten Joint-Daten.
- Automatic behält das bisherige Verhalten. Requested Hint ohne Daten oder Unterstützung wird verständlich abgelehnt.
- Cartesian MoveJ mit Approach-/Pose-Offset behält die aufgelöste Zielpose und überträgt Gelenke nur als Haltungsvorgabe. Explicit Joints verwendet bewusst den anderen Befehlsweg.
- Snapshot bleibt unverändert bei nachträglichen HMI-Edits.
- Grad/Radiant-Roundtrip und Mehrfachumdrehungen ohne unbeabsichtigte Normalisierung.
- HMI-Felder gelangen tatsächlich in den passenden PLC-Request; Punkt-/Gerätewechsel und wiederverwendete IDs verhalten sich korrekt.
- Vorhandene Motion-Limits, Ressourcenbesitz, Stop-/Pause-/Recovery-Korrelation und Tool-/TCP-Prüfungen werden nicht umgangen.

Nutze reale vorhandene Testwege oder gezielte Tests des tatsächlichen Parser-/Request-/Konvertierungscodes. Behaupte keine TwinCAT-/Hardwareprüfung. Berichte über nicht prüfbare native Eigenschaften separat.

## 8. Ergebnis

Liefere die notwendigen Code-/HMI-/Dateiformatänderungen vollständig, soweit die vorhandenen Verträge dies erlauben. Halte Änderungen fokussiert. Dokumentiere geänderte Typen/Interfaces, Default-/Migrationsregeln, unterstützte Adaptermodi und Grenzen sowie die ausgeführten Offline-Prüfungen.

Aktualisiere anschließend die Dokumentation einschließlich Bildbeschreibungen. Die Thesis beschreibt diese Funktionen momentan als geplante Erweiterung; erst nach vollständiger Umsetzung kann diese Kennzeichnung passend angepasst werden. Erklärungen in einfachem Englisch, ohne Versionsvergleiche oder Aussagen über eine Codeinspektion im Lesetext.

Keine Kompilierung oder PDF-Erzeugung. Keine automatischen Bewegungsversuche oder Änderungen am laufenden System.
