# Kapitel 2 — Gesamtdurchsicht und erneuter Codeabgleich

**Later recheck:** [ROBITF_APP consistency review](robitf-app-text-recheck.md) records the renewed code checks and corrections in related thesis sections. It takes precedence for those updated statements.

Kapitel 2 wurde über alle 13 Abschnitte als zusammenhängender englischer Text überarbeitet. Die Gliederung, das Alpha/Gripper/PICK-Beispiel und die Abbildungspositionen bleiben erhalten. Technische Grundlagen werden einmal erklärt und später durch gezielte Verweise mit der Anwendung verbunden.

**Keine Kompilierung, PDF-Erzeugung, Simulation, Library-Installation oder Hardwareaktion wurde durchgeführt.** Die Prüfung betrifft Quelltexte, Listings, Verweise, Bildpfade und Textstruktur. Sie ersetzt keinen Build und keine Inbetriebnahme.

## Redaktionelle Änderungen

| Thema | Hauptstelle | Überarbeitung |
| --- | --- | --- |
| Aufgaben der Blöcke und Interfaceverbindungen | 2.1 | Einführung gekürzt; konkrete Roboterverbindung bleibt als erstes Listing. |
| Komponentenstatus und wiederholte PLC-Aufrufe | 2.2 | Einfachere Überschrift; Feedbackalter und Stop-Bestätigung werden an ihren Fachstellen erklärt. |
| Settings, Parameterkopie, IDs und Annahme | 2.3 | Zusammenhängende Grundlagenerklärung; das gewünschte dreizeilige Settings-Beispiel bleibt unverändert. |
| Controllerkommunikation | 2.4 | Schwerpunkt auf Übersetzung, Transport und gültigen Rückmeldungen; allgemeine ID-Erklärung nicht wiederholt. |
| Bewegungsarten, Frames und Bewegungszugriff | 2.5 | Gegenwärtige Gelenkmodi beschrieben; zukünftige Formulierungen entfernt. |
| Tools, Punkte, Jog und Paletten | 2.6 | Gelenkerfassung und Dateiverhalten aktualisiert; HMI-Heartbeat-Details nach 2.12 gebündelt. |
| Sequenzen und Ressourcen | 2.7 | Schwerpunkt auf Start nach Annahme, Kindaktionen und Reservierungen; doppelte Auftragseinführung gekürzt. |
| Konkrete Skills | 2.8 | Zielauflösung präzisiert; Fortsetzung verweist auf die gemeinsame Erklärung in 2.11. |
| CELL | 2.9 | Konfigurierbaren Anfangsmodus präzisiert; Startantwort und Prozessergebnis kürzer erklärt. |
| Anwendung | 2.10 | Doppeltes Robot-Interface-Listing entfernt und auf 2.1 verwiesen; aktuelle Profile und Aufrufgruppen berücksichtigt. |
| Diagnose und Wiederanlauf | 2.11 | Zentrale Erklärung für Stop, Reset, Rearm und Resume; Pausenfreigabe mit Eltern-/Kindzustand und Bewegungsidentität präzisiert. |
| HMI | 2.12 | Fokus auf Client-Ablauf, frische IDs, Jog-Hold und konkrete Diagnosequittierung. |
| Simulation und Erweiterung | 2.13 | Querverweise ersetzen wiederholte Grundlagen; aktueller Point-Export mit Gelenkzuordnung beschrieben. |

Jeder Abschnitt endet mit dem fachlichen Anlass für den nächsten. Unnötige Informatikbegriffe wurden gekürzt oder durch konkrete Beschreibungen ersetzt. Die Begriffe Komponente, Request und Execution behalten ihre technische Bedeutung; ein Task-Lauf wird beim ersten ID-Beispiel erklärt.

Der Textanteil wurde nach einheitlichen Zählregeln um rund 9 % gekürzt. Abbildungen, Tabellen und Listings sind dabei ausgenommen. Die vier verbleibenden Listings wurden gegen die aktuellen Methoden geprüft; die drei Settings-Zuweisungen sind ein bewusst zusammengezogenes Beispiel aus der Initialisierung.

## Technische Präzisierungen

Das Prüfprotokoll erfasst 99 Referenzdateien. Frühere Quellfingerabdrücke dienen dazu, unveränderte Grundlagen von geänderten Implementierungen zu unterscheiden. Die betroffenen Fachpfade wurden erneut gelesen; das Protokoll speichert den abschließend abgeglichenen Dateistand.

### Gelenke, Bewegungsmodi und Teach-in

`ST_StoredPoint` und `ST_Target` enthalten sechs Gelenkwinkel, `bJointsValid` und `eJointMode`. Der Lesetext behandelt diese Felder als implementierte Funktion. Automatic, PreferStored und ExplicitJoints werden in 2.5 unterschieden.

Die UR-Verbindung unterstützt PreferStored über die gespeicherten Winkel als `qnear` für die Berechnung zum kartesischen Ziel. Andere Adapter melden die fehlende Unterstützung. Ein expliziter Gelenkendpunkt wird nicht als kartesisches Offsetziel verwendet: `F_OffsetTargetTool` lehnt diesen Fall ab. Gespeicherte Gelenkmodi erfordern gültige Daten und konfigurierte Gelenkgrenzen.

Geräte-Touchup und der PointManager-Capture-Pfad übernehmen gültige Pose-/Gelenkrückmeldung bei Stillstand. Die Umrechnung in den bearbeiteten Punktframe erfolgt im MotionDevice. HMI-Entwurf, erfasste Werte, aktiver Punktbestand und gespeicherte Datei bleiben getrennt. Änderungen an Pose oder Frame machen die alte Gelenkzuordnung ungültig. Das erweiterte PLC-Dateiformat hält Winkel, Gültigkeit und Modus fest; ältere Dateien ohne Gelenkdaten bleiben ladbar.

Maßgeblich sind `FB_D2_MotionDevice` (`ResolveCommand`, `TouchupEditedPoint`, `ServiceCycle`), `FB_F2_PointManager` (`Touchup`, `CaptureCurrentJoints`, `ReplaceEditJoints`, `ParseLoadBuffer`, `BuildSaveBuffer`), der UR-Adapter/Transport und die Point-HMI-Steuerelemente.

### Benannte Punkte und PickAt

Ein direkt übergebener PickAt-Zielpunkt muss BRF verwenden. Ein benannter Punkt kann dagegen in BRF, WRF oder CRF gespeichert sein: `FB_D2_MotionDevice.LoadSkillPoint` löst ihn mit den konfigurierten Frames nach BRF auf. Die frühere Beschränkung des gespeicherten Punktes selbst auf BRF wurde korrigiert.

`BuildTargets` erzeugt das Approach-Ziel aus dem gespeicherten Parameterstand. `SubmitMove` verwendet die Gelenkdynamik auf dem Joint-Abschnitt und die linearen Einstellungen auf den linearen Abschnitten. Der Gelenkmodus wird für die linearen Abschnitte auf Automatic gesetzt. Die dokumentierten Schritte 0/10/20/25/30/40 entsprechen `OnExecute`; gültiges, bereites, gestopptes und gelöstes Gripperfeedback ist eine Startbedingung.

### Komponenten, Kommunikation, Sequenzen und CELL

Die Grundzustände, Allow/Wait/Deny-Regeln und der abweichende Eintritt in Stop-/Fault-Behandlung wurden gegen Component, StateMachine und TransitionManager abgeglichen. Zyklus-ID, Host-ID, Setup und positive Zykluszeit bleiben Voraussetzungen des Komponentenaufrufs.

Receipt, Execution-Ergebnis und Controllerkommando bleiben getrennte Rückmeldungen. Ressourcen können nach Annahme noch fehlen; teilweise erworbene Reservierungen werden über den Endpfad zurückgegeben. Sequence wartet für einen erfolgreichen Step auf die passenden erfolgreichen Kindaktionen. Die pausierte Elternsequenz wartet auf bestätigte Kindzustände.

CELL behält separate Registrierung, Moduswahl und Prozessausführung. Der Anfangsmodus kommt aus `ST_Settings_Cell.eDefaultMode`; None ist dessen Standardwert. Globale Stop-Beteiligung ist eine eigene Einstellung neben Required/Optional. Start, Reset und Moduswechsel behalten ihre eigenen Bedingungen. Der Override-Helfer berechnet ein Minimum, das die Anwendung weitergeben muss.

### MAIN, HMI und Stop-Bestätigung

Die Anwendungserklärung folgt dem aktuellen MAIN: Stop-Latch, `ServiceProfiles`, Inputzuordnung, Gerätegruppe, erneute Stopinformationen, Lifecycle-/Rearm-Prüfung, erneute Profile/Inputs, Start-/Permit-Loss-Behandlung, lokale Requests, Skill-Gruppe und Status. `FB_CellMotionProfile` liefert softwareseitige Standstill-, Positionierungs- und SAFE-Positionsinformationen aus Feedback und Einstellungen.

Die Settings-/Robot-Verbindungen und das verkürzte StartExecution-Listing werden gegen `InitializeApplication` beziehungsweise `ServicePickRequests` geprüft. Weitere Gerätedefinitionen werden durch das reduzierte Beispiel nicht als fehlend oder vollständig in Betrieb genommen dargestellt.

`PollStop` verlangt das passende Request-Ergebnis, eine neue Stop-Sequenz und gültige Stillstands-/Motion-Nachweise. Der 30-s-Fehlerpfad ersetzt diese Bestätigung nicht. Pausenfreigabe, Resume, Quittierung, Komponenten-Recovery und Anwendungs-Rearm werden getrennt beschrieben.

HMI-Requests behalten die PLC-Identität, frische Request-IDs und vollständige ULINT-Werte. Der Jog-Heartbeat ist bei einem Alter unter 500 ms frisch; die eigentliche Stop-Bestätigung folgt gesondert. Diagnosequittierung bezieht sich auf Instanz, Revision und Session. Read-only-Status und Request-Felder sind im aktuellen PLC-/HMI-Quellstand getrennt.

### Simulationsaustausch

Der Point-Synchronizer exportiert das erweiterte Format und erhält Gelenkdaten und Modus eines unveränderten Punktes. Bei geänderter Identität, Pose oder Frame wird die alte Zuordnung verworfen. Die frühere pauschale Annahme eines nur nach explizitem Löschen möglichen Joint-Exports wird nicht übernommen.

Die Runtime-ADS-Hilfe verwendet weiterhin flache Feedbacknamen; die Anwendung hat gerätebezogene Eingangsstrukturen. Diese nötige Zuordnung bleibt im Lesetext ausdrücklich erkennbar. Der Text behauptet keine fertige Live-Verbindung.

## Abbildungen und Prüfgrenzen

Alle 58 C2-Abbildungspositionen bleiben erhalten. Im abschließenden Stand verwenden sie eingebundene lokale Bilddateien. Die Bildbeschreibungen wurden bei Bewegungsmodi, Punktbearbeitung, PickAt-Zielauflösung, MAIN-Reihenfolge und Punktexport angepasst. Die vorhandenen Bilder C2-16 und C2-21 wurden auf Widersprüche zu den überarbeiteten Erklärungen gelesen; sie zeigen schematische Bewegungsarten beziehungsweise den kartesischen Edit-/Dateifluss. Zusätzliche Gelenkdetails stehen im Text und im Bildbrief.

Der Bildplan bleibt die Arbeitsgrundlage für spätere grafische Verfeinerungen. Im Rahmen dieser Gesamtdurchsicht wurden keine Bilder erzeugt oder bearbeitet.

Das [maschinenlesbare Prüfprotokoll](thesis-chapter-02-full-review.json) hält Quellfingerabdrücke, geprüfte Methoden, Listings, Textumfang und Strukturprüfungen fest. Vorhandene Einzelprotokolle bleiben historische Aufzeichnungen; für den überarbeiteten Kapiteltext gilt diese Gesamtdurchsicht. Aussagen zur tatsächlichen Hardwarefunktion, zum fertigen PDF-Layout und zur Build-Kompatibilität benötigen die später vorgesehenen Prüfungen.
