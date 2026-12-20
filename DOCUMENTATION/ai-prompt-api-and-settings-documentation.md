# KI-Prompt: API- und Settings-Referenz

Den folgenden Auftrag vollständig in einen neuen Chat kopieren. Die Dokumentation soll erstellt werden; der Auftrag verlangt keine Änderungen am PLC-Code.

---

Erstelle für dieses Projekt eine vollständige, anhand des aktuellen Codes geprüfte API- und Settings-Dokumentation. Ergänze außerdem einen kompakten englischen Referenzanhang zur Thesis. Arbeite die Ergebnisse aus und speichere die Dateien, nicht nur einen Vorschlag für ihre Gliederung.

## Quellen und Ausgabe

- Workspace: `C:/Users/Fabian/Source/Repos/orka375`.
- Library-Code: `ROBITF_Library/TwinCAT Project1`.
- Aktuelles Anwendungsprojekt: `ROBITF_Application/ROBITF_APP/ROBITF_APP.sln`; PLC-Quellen unter `ROBITF_APP/ROBITF_APP/RUNTIME` relativ zu `ROBITF_Application`.
- Kontext: `ROBITF_Library/docs`, vorhandene Kapitel in `ROBITF_Application/DOCUMENTATION` sowie die aktive Thesis unter `Masterproject2/00_Documentation/thesis`.
- Alte Beispiele unter `Masterproject2/10_Twincat`, Archive, frühere Prüfkopien und `ROBITF_Application_Cell` sind keine maßgebliche Quelle für die aktuelle Anwendung.
- Markdown-Ausgabe: `ROBITF_Application/DOCUMENTATION/API`.
- Thesis-Ausgabe: `content/appendix_api_settings_reference.tex`. Ergänze den neuen Anhang nach den bestehenden Anhängen mit eigenem Kapitel und Label in `robotinterface.tex`. Bestehende Anhänge A–D, deren Labels und den aktuellen Anwendungsteil von Anhang B erhalten. Falls der API-Anhang bereits existiert, aktualisiere ihn ohne doppelte Einbindung.

Lies geltende AGENTS.md-Anweisungen. Inventarisiere anschließend die aktuellen Projekte, eingebundenen Quellobjekte und tatsächlich genutzten Anwendungsinstanzen. Prüfe Projektzugehörigkeit anhand der PLC-Projekte. Dokumentiere die nativen `.TcPOU`, `.TcDUT`, `.TcIO` und `.TcGVL`-Dateien; parallel vorhandene ST-Exporte nicht als zusätzliche APIs doppelt zählen.

## Grenzen und Stil

- Nichts kompilieren. Keine PDF-Erzeugung, Tests, Simulation, Library-Exporte/-Installation, PLC-Aktivierung oder Hardwareaktionen ausführen. Vorhandene Berichte dürfen gelesen werden.
- Keine Änderungen an PLC-Code, HMI-Code, Projektbibliotheken oder Hardwarekonfiguration vornehmen. Fehlende Integration im Dokumentations-Prüfbericht benennen.
- Alle Referenztexte auf Englisch schreiben, in einfachem Stil für TwinCAT-Anwender. Kurze Sätze, konkrete Beispiele und klare Übergänge. Keine Versionsvergleiche wie „V1 does … / V2 does …“ und keine Prüfberichtssätze wie „the inspected application …“ im Fachtext.
- Implementiertes Verhalten, notwendige Anwendungsintegration und geplante Erweiterungen unterscheiden. Ein vorhandener Baustein oder akzeptierter Request belegt keinen erfolgreichen Build oder physischen Lauf.
- Keine Felder, Methoden, Standardwerte, Bereiche, Fehlernummern oder unterstützten Fähigkeiten erfinden. Unbekanntes präzise als nicht festgelegt kennzeichnen.

## Umfang und Markdown-Struktur

Erstelle `API/README.md` als Einstieg und eine `API/coverage.md` mit Zuordnung jedes relevanten öffentlichen Bausteins, Interfaces und Datentyps zu seiner Referenzseite. Interne Hilfsobjekte ausdrücklich als intern einordnen, damit Auslassungen nachvollziehbar sind.

Gliedere die vollständige Referenz mindestens in:

1. `contracts.md`: Lebenszyklus, Konfiguration, zyklischer Aufruf, Request/Receipt/Execution-Ergebnis, IDs, Ressourcen, Stop und Fortsetzung.
2. `components/`: Basiskomponenten und gemeinsame Features einschließlich Kommunikation, Bewegung, Punkte, Jogging, Tools und Paletten.
3. `devices/`: Geräte, konkrete Adapter und ihre öffentlich nutzbaren Anschlüsse; unterstützte Fähigkeiten je vollständigem Geräte-/Adapter-/Transportpfad.
4. `execution/`: gemeinsame Execution-/Sequence-/Skill-/Procedure-/Process-Rollen und die konkreten nutzbaren Skills.
5. `cell/`: CELL sowie der konkrete Anwendungsprozess und seine Prozeduren.
6. `settings/`: vollständige Settings- und Auftragsparameter-Referenz, nach Familien und Datentypen verlinkt.
7. `application/robitf-app.md`: konkrete GVLs, Instanzen, Einstellungen, Verbindungen, Aufrufreihenfolge, HMI-Pfade und I/O-Integrationspunkte.
8. `verification.md` und `verification.json`: Quellzuordnung, offene Integrationspunkte, Abdeckung und statische Prüfung. Keine behaupteten Compiler-/Laufzeitergebnisse.

Verwende sprechende Dateinamen, typischerweise eine Seite pro wichtigem konkreten Baustein. Vererbung einmal bei der definierenden Basisklasse erklären; abgeleitete Seiten verlinken die geerbte API und beschreiben Ergänzungen und Abweichungen. Ein Gesamtindex muss auch geerbte Methoden auffindbar machen.

## Vorlage pro Baustein

Dokumentiere:

- Aufgabe, typische Verwendung, Grenzen, Namespace und Basisklasse.
- Erforderliche Instanzen, Settings-Pointer, Geräte-/Ressourcen-/Feedback-Verbindungen und Identitätsbedingungen.
- Öffentliche VAR_INPUT-, VAR_OUTPUT- und VAR_IN_OUT-Anschlüsse: Typ, Richtung, Einheit, Bedeutung, Initialisierung und Verantwortlicher für die Versorgung.
- Vorbereitung: Setup, Konfiguration, Ergebnisprüfung, Komponentenstart und zyklischer Aufruf. Das tatsächliche Aufrufmodell erklären; Registrierung ist kein automatischer Aufruf.
- Öffentliche Methoden und Properties, einschließlich geerbter relevanter Methoden. Je Methode: genaue Signatur, Ein-/Ausgaben, Rückgabe, Voraussetzungen, Wirkung, Zeitpunkt, Fehler-/Ablehnungsfall und erforderliche Nachverfolgung.
- Protected-Hooks separat als Erweiterungspunkte dokumentieren. Private Methoden nicht als aufrufbare Anwender-API anbieten.
- Status, Diagnose, Stop, Reset/Recover, Ressourcenrückgabe und gegebenenfalls Pause/Resume.
- HMI-Zugriff, Parametereditor und aktuelle Kontrollbedingungen, soweit vorhanden.
- Ein kurzes, realistisches Beispiel. Exakten Quellausschnitt, verkürzten Ausschnitt und neu formuliertes API-Beispiel klar unterscheiden. Benötigte Variablen und Voraussetzungen nennen.

## Settings- und Parameterreferenz

Für jeden relevanten Datentyp alle eigenen und geerbten Felder auffindbar machen. Verwende Tabellen mit:

`Feld | definierender Typ | Datentyp/Einheit | deklarierter Default | ROBITF_APP-Vorgabe | zulässige Werte | Bedeutung/Abhängigkeiten | wann wirksam?`

Trenne ausdrücklich:

- Library-Default, Anwendungsvorgabe und tatsächlich angewendeten Laufzeitwert.
- Konfiguration, Draft-/Auftragsparameter und aktuelle Geräte-/Freigaberückmeldungen.
- Deklarierte Initialisierung und ein Feld ohne expliziten Initialisierer.
- Explizit geprüfte Wertebereiche und Empfehlungen für eine Installation. Numerische Grenzen nicht aus dem Datentyp allein als fachlich zulässigen Bereich ableiten.

Prüfe für die Wirksamkeit die lesenden Methoden: Wird das Feld live gelesen, bei Config übernommen, bei Request-Annahme kopiert oder vor einem späteren Befehl aufgelöst? Eine allgemeine Aussage für alle Settings genügt nicht. Dokumentiere Sentinelwerte wie null, leere Namen, Default-Auswahl, Frame-Enums, Modusauswahl, Limits, Timeouts und Einheitenumrechnung anhand ihrer Implementierung.

Zeige Abhängigkeiten, z. B. gültige Gelenkdaten und Limits für gespeicherte Gelenkführung, installierte Sensoren, aktives Tool/TCP, Adapterunterstützung sowie Caller-/Execution-/Ressourcenidentität. Settings nicht allein aus Feldnamen beschreiben.

## Kompakter Thesis-Anhang

Der neue Anhang soll als nachschlagbare Referenz zur Thesis dienen. Er enthält gemeinsame Lebenszyklus-/Requestverträge, wichtige Methoden und Settings sowie konkrete Referenzen für Alpha, Gimatic, PickAt/PickPlace, PointManager, PalletManager, CELL und P_DEMO. Vollständige Wiederholungen der Markdown-Referenz vermeiden; dafür bestehende Erklärungen in Kapitel 2, Kapitel 3 und Anhang B verlinken.

Die Tabellen müssen trotz Kürze auch Einheit, Default, Abhängigkeiten und Wirksamkeitszeitpunkt verständlich machen. Beispielwerte nicht als universelle Empfehlung darstellen. Ein bis zwei kleine Beispiele je Themenfamilie genügen. Bei hilfreichen Grafiken Bildplatzhalter einfügen und ihre Beschreibung separat unter `DOCUMENTATION/API/figure-plan.md` festhalten. Kein LaTeX-Build ausführen.

## Besonders sorgfältig erneut prüfen

Die folgenden Hinweise sind Prüfhinweise, keine unveränderlichen Vorgaben. Entscheidend ist der Code beim Ausführen dieses Auftrags:

- Der aktuelle Prozess ist `GVL_Processes.P_DEMO` mit enthaltenen Prozeduren in ROBITF_APP. Die frühere Aussage über einen fehlenden Prozess darf nicht übernommen werden.
- Alpha ist aktuell `FB_A4_Robot_UR`. Eine allgemeine Pflicht zu Gelenkreferenzen für alle Skill-Moves darf nicht aus einer früheren Anwendungsspezialisierung abgeleitet werden. Einzelne Skills und Modi können andere Voraussetzungen haben.
- PickPlace verwendet derzeit MoveJ beim Rückzug. Die tatsächlichen Schritte und Dynamiken lesen, keinen automatisch linearen Rückzug beschreiben.
- PickPlace veröffentlicht seinen Parameterpfad und bietet Parameterbearbeitung an; manuelle Ausführung und live HMI-Control/Caller-Berechtigung sind eigene Bedingungen.
- Ein editierter Draft wird nicht automatisch zum Param-Eingang des Bausteins. Initiale Zuweisung, zyklische Übertragung und Snapshot bei Annahme genau unterscheiden.
- Grip-/Release-Feedback und Teilfeedback sind getrennte Settings. Aktuell bleibt bHasPartFeedback standardmäßig aktiv, während MAIN die PickPlace-Teilfeedbackeingänge nicht versorgt. Den dann erforderlichen Integrationsschritt benennen; niemals Sensorzustände als gültig erfinden.
- Der HMI-Client muss den tatsächlich veröffentlichten Registry-Pfad verwenden. Eine Default-Clientkonfiguration beweist keine passende Verbindung.
- Simulationsinstanzen aus älteren Beispielen nicht als vorhandene Produktionsinstanzen aufführen.

## Abschlussprüfung und Lieferung

Prüfe Methoden, Felder, Defaults, Einheiten, Beispiele und Quellverweise nochmals am aktuellen Stand. Kontrolliere Markdown-Links, TeX-Einbindungen, Labels/Referenzen, Tabellen und Abdeckung statisch. Quellfingerabdrücke im JSON-Protokoll erfassen. Bei parallelen Quelländerungen betroffene Aussagen erneut abgleichen und den abschließend geprüften Stand benennen.

Liefere den eingebundenen Referenzanhang, die vollständigen Markdown-Seiten samt Index/Abdeckung und das Prüfprotokoll. Aktualisiere die vorhandenen README-Einstiege mit Links. Liste verbleibende konkrete Integrationspunkte und Grenzen knapp auf. Führe ausdrücklich an, dass nicht kompiliert oder auf Hardware getestet wurde.
