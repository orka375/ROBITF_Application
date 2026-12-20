# ROBITF-Library: Fehler- und Ablehnungsdiagnose

Stand nach der gewÃ¼nschten schnelleren BreitenprÃ¼fung: **1.166 von 1.166 aktuellen ImplementierungseintrÃ¤gen statisch erfasst und geprÃ¼ft**: 1.074 Methoden und 92 POU-KÃ¶rper, davon 65 leere FB-KÃ¶rper. Die frÃ¼her genannten 727 offenen InventareintrÃ¤ge sind durch den aktuellen vollstÃ¤ndigen PrÃ¼flauf ersetzt. Neue Diagnosehilfen erklÃ¤ren den Unterschied zur angefragten Zahl 1.156.

Das bedeutet vollstÃ¤ndige Inventar- und Strukturabdeckung, **keinen vollstÃ¤ndigen fachlichen oder PLC-Verhaltensnachweis aller Zweige**. Die letzten PrÃ¼fungen wurden auf Benutzerwunsch weniger tief und Ã¼ber sÃ¤mtliche EintrÃ¤ge ausgefÃ¼hrt. 495 EintrÃ¤ge haben zusÃ¤tzlich eine gezielte Ã„nderungs-/Query-Analyse im Reviewmanifest; diese Anzahl ist ebenfalls keine Anzahl einzeln ausgefÃ¼hrter Verhaltenstests.

| Projekt | ImplementierungseintrÃ¤ge | Wesentliche QuellÃ¤nderungen |
|---|---:|---|
| COMMON | 27 | Ursache in Command-/Request-/Stop-Ergebnissen; synchrone FehlerausgÃ¤nge; Ressourcenfehler; Finite-/Einheiten-/GrenzprÃ¼fungen; unbekannte Ergebniswerte |
| CORE | 129 | Request-Kollisionen, Historien und ID-ErschÃ¶pfung; Ressourcenbindung/Eigentum/Delegation; Transition-/Teilnehmerfehler; Registry-/Ack-/Loggerfehler; HMI-Korrelation |
| FEATURES | 279 | Kommunikations-/Stop-/Recovery-Ursachen; Motion-Leases; Jog-Konfiguration und Transportfehler; Punkt-/CSV-/Dateifehler; Paletten und Safety-Registrierung |
| DEVICES | 233 | Motion-/TCP-/Tool-/Frame-Admission; Camera-/Gripper-AuftrÃ¤ge und RessourcenbrÃ¼cken; korrelierte Stop-Ablehnung; HMI-Parameter und ID-ErschÃ¶pfung |
| ADAPTER | 214 | Native Publish/Prepare/Start/Recovery; abgelehnte Native-Sequenzen; UR-Dynamik mit Wert/Grenze/Einheit; Protokoll-/Socket-/Telegrammfehler; unbekannte TreiberzustÃ¤nde |
| EXECUTION | 248 | Validierung und Snapshot; Child-Receipts; Ressourcenabgabe/Delegation; Skill-Fehlercodes; Landmark-Telegramm/Geometrie; HMI-AusfÃ¼hrungsanfragen |
| CELL | 36 | Steuerungsablehnungen; Child-Lifecycle-/AusfÃ¼hrungsfehler; abfragbare Operationstickets; Timeouts; HMI-ID-/Payload-Kollisionen |

Die vollständige [Liste geänderter Quell- und Interfacedateien](diagnostic-changed-files.md) ergänzt die Projektübersicht.

## Diagnosevertrag und Weitergabe

Die bestehenden `ST_ExecutionError`, Receipts, Command-/Request-Ergebnisse, HMI-Status und Messenger bleiben die KanÃ¤le. BOOL-Aktionen erhalten einen synchronen Ausgang `stDiagnostic` beziehungsweise `stError`. Dieser gehÃ¶rt unmittelbar zur Invocation und funktioniert auch bei ungÃ¼ltiger oder bereits verwendeter ID. Ein Getter fÃ¼r eine historische ID kann weiterhin den frÃ¼heren echten Auftrag zeigen; deshalb bei einer erneuten abgelehnten Invocation den synchronen Ausgang lesen.

Die erste verletzte Voraussetzung in Quellcodereihenfolge gewinnt. Untergeordnete Codes und Texte werden Ã¼bernommen; fehlende Details werden ausdrÃ¼cklich benannt. FolgeschÃ¤den wie fehlgeschlagene Freigabe/Rollback bleiben getrennt. Punktladungen, Jog-Einheitenkonvertierungen und Landmark-Decoding/Geometrie werden nacheinander geprÃ¼ft, damit ein spÃ¤ter erfolgreicher Unteraufruf keinen frÃ¼heren Fehlerausgang lÃ¶scht.

`ST_CommandStatus.sReason` â†’ `ST_CommandResult.sReason` â†’ Communication/Motion-AusfÃ¼hrungsfehler â†’ Jog `sLastReject`, `nFailedCommandId`, `nCommandErrorId` erhalten die korrelierte Ursache. Der UR-Grenzfehler nennt angeforderten Wert, konfiguriertes Limit und Einheit. Grenzen wurden nicht angehoben. Normale WartezustÃ¤nde, Readiness-/Capability-Abfragen, nicht aktive optionale Hooks und fehlende neue Telegramme bleiben still.

Erwartete Lifecycle-Unterbrechung verwendet Code 218 mit `Command interrupted by lifecycle stop before successful completion`. Sie zÃ¤hlt nur bei passender Command-ID und passender Unterbrechungssituation als erwarteter Abbruch. Echte native Fehler bleiben Fehler. Pause/Abort bestÃ¤tigen den Ausgang weiterhin erst mit der vorhandenen Hold-/Standstill-Evidenz; Code 218 allein bestÃ¤tigt keinen Stillstand.

Die Quellen kommentieren ergÃ¤nzte Ablehnungen mit Code und Kanal sowie viele normale Query-/Wartepfade. Eine fachlich vollstÃ¤ndige Einzelabnahme jedes bestehenden Kommentars und jedes Kontrollzweigs wurde im schnellen PrÃ¼flauf nicht nachgewiesen.

## Abdeckungsmatrix und Codekataloge

- [API-Matrix](diagnostic-api-matrix.csv): jeder aktuelle Eintrag mit Projekt, Datei, Methode, Rolle, Codes, wÃ¶rtlichen GrÃ¼nden, Kanal, Anzeigeweg, konkreter PrÃ¼fart und Quellfingerabdruck.
- [Zweiginventar](diagnostic-branch-inventory.csv): 3.246 RETURN-/FALSE-/ELSE-/Fehler-Kandidaten mit Zeile und Quellkontext. Ein Kandidat ist nicht automatisch eine Ablehnung; insbesondere FALSE-Zuweisungen kÃ¶nnen StatusrÃ¼cksetzungen sein. Die grobe Klassifikation ersetzt keine ausgefÃ¼hrte PfadprÃ¼fung.
- [Reviewmanifest](diagnostic-review.json): gezielte Diagnosen-/Query-Analysen; nicht mit vollstÃ¤ndiger Verhaltenstestabdeckung verwechseln.
- [Receipt-Codes](diagnostic-receipt-codes.json), [Execution-Codes](diagnostic-execution-codes.json), [ergÃ¤nzte Admission-Codes](diagnostic-admission-codes.json): stabile Zuordnungen. Im letzten Durchlauf erhielten 47 bestehende typisierte Ablehnungen ohne numerischen Detailcode einen Code aus 38700â€“38746. Bereits gelieferte untergeordnete Codes haben Vorrang.

Die Matrix nutzt `BREADTH_SOURCE_CHECKED` ausdrÃ¼cklich als statischen PrÃ¼fstatus. Sie markiert nicht allein aufgrund eines Fehlerworts eine Methode als vollstÃ¤ndig implementiert oder getestet. Der Generator enthÃ¤lt keine alte feste Liste mit 19/403/727 Statuszuordnungen mehr. Ã„nderungen am Quelltext machen den Matrixabgleich im Test rot, bis das Inventar neu erzeugt wurde.

## API- und HMI-Migration

1. Externe Implementierungen der geÃ¤nderten Interfaces mÃ¼ssen die neuen AusgÃ¤nge Ã¼bernehmen, insbesondere `I_Communication`, `I_Motion`, Motion-/Camera-/Gripper-Aktionsinterfaces, `I_Resource` und `I_StateParticipant`. Bestehende Aufrufer kÃ¶nnen optionale AusgÃ¤nge weglassen, bekommen dann aber die synchrone Ablehnungsursache nicht. Alle konsumierenden Library-/PLC-Projekte gemeinsam passend Ã¼bersetzen.
2. `FB_U_RequestManager.Complete(eState,eResult[,nDiagnosticId,sReason])` behÃ¤lt den skalaren Aufrufvertrag. FÃ¼r eine typisierte Ursache gibt es `CompleteWithFailure(...,stFailure)`. `ConfirmCustomFrame(bAccepted)` bleibt erhalten; der Host kann `ConfirmCustomFrameWithFailure(bAccepted,stFailure)` verwenden. Neue Methoden liegen inline in bestehenden POUs und brauchen keine zusÃ¤tzlichen Projekt-Includes.
3. Request-IDs mÃ¼ssen innerhalb des jeweiligen Managers streng steigen. Exakte gespeicherte Wiederholungen bleiben idempotent; abweichender Caller/Typ/Execution wird abgelehnt. Historien bleiben begrenzt, etwa 16 Ergebnis- und 64 Receipt-EintrÃ¤ge je betreffendem Manager. Nach VerdrÃ¤ngung schÃ¼tzt der High-Water-Mark gegen erneute AusfÃ¼hrung alter IDs. Kein automatischer Wraparound erschÃ¶pfter Command-/Request-IDs. Das Legacy-`SubmitSkillMove` benÃ¶tigt jetzt eine frische, vom Aufrufer gelieferte `stSettings.ID`.
4. Mehrere bisher einfache HMI-Mailboxen brauchen nun eine frische `nRequestId`, darunter Camera, Axis, Manipulator, Jog, PointManager und PalletManager. Executable-Requests bleiben ULINT; sie werden nicht auf den UDINT-Component-Mailboxweg verkÃ¼rzt. `HMI_COMPONENT_S.nDiagnosticRequestId`, `sDiagnosticAction`, `stControlDiagnostic` sowie die Ack-Attempt-Felder korrelieren abgelehnte Versuche. Nicht allein alte `bLastAccepted`-Werte anzeigen.
5. Jog: `sLastReject` ist STRING(255); Command-ID und Fehlercode gemeinsam anzeigen. FÃ¼r die asynchrone Custom-Frame-BestÃ¤tigung gibt es `nLastCustomFrameRequestId` und `stCustomFrameDiagnostic`. PointManager stellt Steuerungs- und Dateiursachen getrennt bereit. Messenger exponiert Registry-/Publikationsfehler ohne rekursives Fehlerlogging.
6. Cell: Start/Stop/Pause/Continue/Reset und verzÃ¶gerte Mode-Ã„nderungen liefern zusÃ¤tzlich ein Operationsticket. `GetCellRequestResult(id)` beziehungsweise `HMI_CELL_S.stCellRequestResult` zeigt dessen Ausgang. Ein abgeschlossenes Start-Ticket bestÃ¤tigt Start/Dispatch, nicht das Ende des gesamten Prozesses. `ST_Settings_Cell.tOperationTimeout` ist standardmÃ¤ÃŸig 30 s und muss positiv sein; das Ablaufen des Diagnosetickets hebt physische Stop-/Recovery-Ãœberwachung nicht auf.

Erweiterte DUTs verÃ¤ndern ADS-Symbollayout und Speicherbedarf. Die bestehenden HMI-Bindings mÃ¼ssen gegen neu Ã¼bersetzte Symbole aktualisiert werden. AuÃŸerhalb der Library wurden durch diese Arbeit keine HMI-Dateien angepasst:

- `../ROBITF_HMI/ROBHMI/UserControl/Features/Jog/UC_JogTechnical.usercontrol` bindet bereits `JOG_S::sLastReject`; korrelierte IDs, Fehlercodes und neue Frame-/Cell-/Ack-Felder mÃ¼ssen zusÃ¤tzlich angezeigt beziehungsweise verarbeitet werden.
- `../ROBITF_HMI/ROBHMI/Server/TcHmiSrv/TcHmiSrv.Config.default.json` enthÃ¤lt zwischengespeicherte Symboldefinitionen, insbesondere fÃ¼r `COMMON.ST_HMI_JOG_S`. Cache/Schema aus der neu Ã¼bersetzten PLC regenerieren.

Eine fertig integrierte oder live geprÃ¼fte HMI-Anzeige wird nicht behauptet. Strings sind begrenzt (in Diagnosepfaden Ã¼berwiegend 255 Zeichen); zusÃ¤tzlicher Kontext kann abgeschnitten werden. Ursprung im strukturierten Ergebnis zuerst auswerten. ZusÃ¤tzliche Strings in mehreren begrenzten Historien erhÃ¶hen RAM- und ADS-Datenbedarf. Exakte TwinCAT-GrÃ¶ÃŸen, Stack, Zykluszeit und EventLogger-Verhalten sind noch zu messen.

## AusgefÃ¼hrte PrÃ¼fungen und Grenzen

`python -m unittest discover -s tests -v`: **33 Tests erfolgreich**.

- Alle 296 Library-XML-/Projektdateien parsebar; sÃ¤mtliche 1.166 Implementierungen tokenisiert, mit dem vorhandenen ST-Subset-Parser eingelesen und auf balancierte KontrollblÃ¶cke geprÃ¼ft.
- Alle lokalen Enum-Referenzen auf deklarierte Mitglieder geprÃ¼ft; Interfaces und Ã¼berschreibende Methoden haben keine statisch erkannten Signaturabweichungen. Jeder deklarierte `stDiagnostic`-Ausgang wird geschrieben oder weitergereicht.
- Matrix und Zweiginventar stimmen vollstÃ¤ndig mit aktuellem Quelltext und dessen FingerabdrÃ¼cken Ã¼berein.
- Source-Checks prÃ¼fen UR-DynamikprÃ¤dikate einschlieÃŸlich 2.853 gegenÃ¼ber 0.100, NaN/Inf, deterministische Reihenfolge, Ursachen vor Folgereaktionen, Jog-Korrelation, Replay-Gates und Rollback-Erhaltung.
- Der kleine sourcegetriebene ST-Evaluator fÃ¼hrt ausgewÃ¤hlte Unit-/Ressourcen-/Grenz-/Jog-/Ergebnis-/Hook-Tests aus. Dazu kommen Motion-Stop-Regressionen und alte/erweiterte Request-Completion-Aufrufe. Das sind keine vollstÃ¤ndige IEC-ST-Simulation und kein PLC-Scheduler.

Reproduktion:

```powershell
python tools/generate_diagnostic_matrix.py
python tools/check_diagnostic_declarations.py
python -m unittest discover -s tests -v
git diff --check -- '*.TcPOU' '*.TcDUT' '*.TcIO'
```

**Noch nicht verifiziert:** TwinCAT-Ãœbersetzung und BibliotheksabhÃ¤ngigkeiten; vollstÃ¤ndige fachliche EinzelprÃ¼fung beziehungsweise Verhaltenstests sÃ¤mtlicher Zweige; zeitliche Interaktionen aller Lifecycle-/Recovery-/Stop-Ketten; reale Vendor-Protokolle und I/O; HMI-/ADS-Migration; Echtzeitspeicher und Laufzeiten. Eigene externe Interface-/Adapterimplementierungen mÃ¼ssen ihre konkreten Ursachen liefern; bei fehlenden Details kann die Library nur die fehlende Information kennzeichnen. Die Matrix nennt pro Eintrag, ob lediglich Strukturchecks oder zusÃ¤tzliche Verhaltenstests vorhanden sind.

Wie beauftragt: keine Kompilierung, Library-Installation, PLC-Aktivierung, Downloads oder laufenden PLC-WertÃ¤nderungen. Vorhandene lokale Ã„nderungen an `.library`-BinÃ¤rdateien, Projektversionen und Simulation wurden nicht erzeugt oder zurÃ¼ckgesetzt. Diese BinÃ¤rdateien sind kein Buildnachweis fÃ¼r den geÃ¤nderten Quelltext.
