# ROBITF_APP — erneuter Abgleich mit der Thesis

Maßgebliches Projekt ist `ROBITF_Application/ROBITF_APP/ROBITF_APP.sln`. Abgeglichen wurden Kapitel 3 und der Anwendungsteil von Anhang B sowie die damit verbundenen Anwendungsaussagen in Kapitel 2, Kapitel 4, Anhang C, Terminologie und Schluss. Die alten Prüfaussagen werden damit für diese Stellen ersetzt.

**Keine Kompilierung, PDF-Erzeugung, Testausführung, Simulation oder Hardwareaktion. Kein PLC-/HMI-Code wurde geändert.** Die Ergebnisse beschreiben Quellverhalten und Dokumentkonsistenz, keinen erfolgreichen Anlagenbetrieb.

## Die beiden kommentierten Aussagen

1. **Der Prozess ist vorhanden.** `GVL_Processes.P_DEMO : FB_Process_Demo` liegt im aktuellen ROBITF_APP. MAIN verbindet ihn in `Configure_Processes`, registriert ihn in `Configure_Cell` und ruft seine enthaltenen Prozeduren sowie den Prozess in `Cycle_Processes` auf. Das PLC-Projekt bindet MAIN und den Prozess ein. Die frühere Aussage über einen fehlenden Prozess betraf einen Zwischenstand und gilt nicht für dieses Projekt.
2. **Alpha hat keine pauschale Gelenkreferenzpflicht für Skill-Moves.** `GVL_Alpha.UR_ALPHA` verwendet `FB_A4_Robot_UR`, nicht die frühere Anwendungsspezialisierung. Automatic, PreferStored und ExplicitJoints haben ihre jeweiligen Voraussetzungen. Einzelne Anwendungsoperationen, etwa ein entsprechend konfiguriertes GoTo, können weiterhin gespeicherte Gelenkdaten verlangen.
3. **MoveJ-Rückzug ist bestätigt.** `FB_E4_PickPlace.OnExecute` verwendet im Rückzug bei Schritt 30 und 80 `MoveStep(..., TRUE, ...)`; `MoveStep` sendet dafür MoveJ. Die letzten Bewegungen zu Pick und Place sind MoveL.
4. **Die HMI-Aussage musste präzisiert werden.** `MAIN.BindHmi` setzt für PickPlace `bHmiParameterEditingAllowed := TRUE`, veröffentlicht `GVL_Skills.S_A_PP_pp`, setzt aber `bHmiManualExecutionAllowed := FALSE`. Die tatsächliche Bedienbarkeit benötigt zusätzlich den passenden Registry-Pfad, HMI-Caller und live Control-Permission. „Bearbeitung und Ausführung sind beide nicht aktiviert“ wäre falsch.

## Weitere abgeglichene Aussagen

- Die fünf Prozeduren sind FetchDisc, DeltaToLoad, LoadDelta, Handover und AlphaPalletize. Fetch und Delta-Vorbereitung starten zusammen; danach folgt die feste Reihenfolge. Ein alter Prioritätsscheduler wird nicht beschrieben.
- Handover reserviert beide Roboter, beide Achsen und die Kamera. Bestätigter Button-Hold, Docking, gültige Standstill-Rückmeldung und passende Kindresultate steuern die Phasen.
- PickPlace übernimmt seine Parameter bei Annahme. MAIN weist seinen Draft zunächst bei Konfiguration zu. Eine spätere Draftänderung ist ohne erneute Param-Zuweisung nicht automatisch das nächste Skill-Param.
- Die Anfahrtrichtung im aktuellen PickPlace-Beispiel ist Werkzeug-Zminus, mit 50 mm Distanz und 40 mm/s linearer Zielanfahrt. Gelenkgeschwindigkeit null wählt die Gerätedefaults.
- Palettenplatz-Commit und erfolgreicher Rücklauf sind getrennt. `bPlacementCommitted` kann trotz späterem Fehler TRUE bleiben; der Prozess zählt die vollständig erfolgreiche Prozedur anschließend.
- CELL startet in None. Modus, Prozesswahl, Start, Stop und Reset bleiben eigene Operationen. Der geänderte CELL-Quellstand wurde in den erneuten Abgleich einbezogen.

## Konkreter offener Integrationspunkt

`ST_Settings_Tool.bHasPartFeedback` ist standardmäßig TRUE. Die Anwendung schaltet die Grip-/Release-Sensoren ab, überschreibt die Teilfeedback-Einstellung aber nicht. MAIN belegt PickPlaces `bPartFeedbackValid` und `bPartHeld` nicht. `GripMatches` fordert bei aktivierter Teilfeedback-Fähigkeit gültige passende Teilrückmeldung.

Für einen tatsächlichen Transfer muss deshalb entweder der installierte Teilsensor korrekt verbunden oder diese Fähigkeit ausdrücklich als nicht vorhanden konfiguriert werden. Die Dokumentation nennt das jetzt direkt. Es wurden keine Sensorzustände als gültig erfunden und keine Einstellungen im Code geändert. Die API-Dokumentation soll solche Library-Defaults und Anwendungsvorgaben getrennt aufführen.

## Korrigierte Anschlussstellen im Text

- **2.1/2.3:** Die gewünschten kurzen UR_ALPHA/GRIPPER/PICK-Beispiele bleiben erhalten und sind ausdrücklich reduzierte Beispiele. Der Bezug zu den tatsächlichen GVL-Pfaden ist erklärt. Die entfernte Einstellung `bAutoConfigure` wird nicht mehr erläutert.
- **2.10:** Auf aktuelle GVLs, Konfiguration, Call-Gruppen, Prozess und HMI-Zugriff umgestellt. Frühere lokale PICK-Steuerung, Runtime-Statusgruppe, Profil-/Rearm-Gruppen und MonitorLifecycle-Behauptungen entfernt.
- **2.12/2.13:** Tatsächliche Registry und komponentenbezogene Exporte sowie die nötige Zuordnung externer Simulationssymbole beschrieben.
- **Kapitel 3/Anhang B:** Aktuelle Angaben bestätigt und die noch fehlende Teilfeedback-Anbindung konkret benannt.
- **Kapitel 4/Anhang C:** UR_SIM und simulierte Mecademic-Verbindungen sind separate Konfigurationsbeispiele. Sie werden nicht als vorhandene Produktionsinstanzen oder als Inhalt eines zweiten aktiven Zellprojekts behauptet.
- **Terminologie/Schluss:** Prozessname und Quelle präzisiert; Anwendungsmigration nicht mehr als ausstehend bezeichnet. Hardware-Nachweise werden weiterhin nicht aus Codeverfügbarkeit abgeleitet.

Vier Diagramme in 2.10 zeigten noch konkrete alte MAIN-Gruppen. Ihre Positionen/Labels bleiben als neue Platzhalter erhalten; die ursprünglichen Bilder bleiben unangetastet auf Disk. Der aktualisierte [Bildbrief](thesis-chapter-02-image-placeholders.md) enthält die Ersatzbeschreibungen. Kapitel 2 behält 58 Abbildungspositionen, davon 54 eingebundene Bilder und vier neue Platzhalter. C2-40 bleibt als konzeptuelles Voraussetzungsschema gekennzeichnet.

Die ursprünglichen dreizehn Markdown-Kapitel haben weiterhin ihren ausdrücklich angegebenen älteren Quellbaseline. Die neue API-Referenz soll anhand des aktuellen Codes entstehen; sie wird nicht aus diesen älteren Beschreibungen ungeprüft kopiert.

## API-/Settings-Auftrag und Prüfgrenzen

Der [fertige KI-Prompt](ai-prompt-api-and-settings-documentation.md) verlangt einen neuen kompakten Referenzanhang und eine vollständige Markdown-API unter `DOCUMENTATION/API`. Er enthält Seitenvorlagen, Settings-Tabellen, Vererbungsregeln, zeitliche Wirksamkeit, Abdeckung, Beispiele und statische Abschlussprüfung. Dieser Auftrag wurde hier formuliert; die vollständige Referenz wurde noch nicht erstellt.

Das [JSON-Protokoll](robitf-app-text-recheck.json) erfasst Quellfingerabdrücke, geänderte TeX-Dateien und statische Verweise. Offene alte Architekturverweise im noch nicht migrierten Erweiterungstext bleiben gesonderte Arbeit. Die Prüfung beansprucht keine Aussage über Satzbild, Kompilierbarkeit oder erfolgreiche Inbetriebnahme.
