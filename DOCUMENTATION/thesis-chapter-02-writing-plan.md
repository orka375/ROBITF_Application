# Thesis Kapitel 2 — Inhalts- und Schreibplan für V2

## Verbindliche redaktionelle Vorgaben

**Aktueller Fortschritt:** Abschnitte 2.1–2.13 sind ausformuliert und haben eine [Gesamtdurchsicht](thesis-chapter-02-full-review.md) auf Dopplungen, Übergänge, einfachen Stil und aktuelle technische Aussagen erhalten. Das Kapitel enthält vier kurze Listings und 58 eingebundene Abbildungen. Die Settings-Zuweisungen bleiben erhalten; die doppelte Robot-Interface-Zuweisung wird nur noch in 2.1 gezeigt. Gelenkdaten, Bewegungsmodi, benannte Punktframes, MAIN-Aufrufgruppen und Punktexport sind erneut gegen den Code abgeglichen. Es wurde nichts kompiliert. Kapitelübergreifende Verweise, grafische Verfeinerungen und abschließendes Layout bleiben nachgelagerte Arbeiten. Ältere Statusabsätze und Einstiegsvorschläge weiter unten sind Planhistorie; maßgeblich sind die aktiven `.tex`-Dateien und diese Vorgaben.

- **Keine PDF-Erzeugung und keine Kompilierung während der Ausarbeitung.** Bis zur abschließenden Prüfung werden ausschließlich LaTeX-Quellen und Markdown-Dateien bearbeitet. Frühere Build-Schritte in diesem Plan sind bis dahin ausgesetzt.

Diese Vorgaben ersetzen abweichende Formulierungen in den älteren Planentwürfen unten:

- Der Lesetext erklärt ROBITF ohne Versionsvergleiche und ohne Formulierungen über eine durchgeführte Codeinspektion.
- Der Demonstrator liefert den Anlagenkontext. Der vollständige MAIN-Aufbau wird noch ausgearbeitet und folgt diesem Setup; das kleine Alpha/Gripper/PickAt-Beispiel ist eine didaktische Auswahl, keine eigenständige fertige Demonstratoranwendung.
- Englisch für Leser mit TwinCAT-Erfahrung, aber ohne vertiefte Informatikkenntnisse: kurze Sätze, konkrete Abläufe, Begriffe unmittelbar erklären. Interne Speicher-, Counter- und Verwaltungsdetails nur aufnehmen, wenn sie zum Verständnis notwendig sind.
- Kleine Settings- und Verbindungsbeispiele bleiben erhalten. Mehrere Bilder erklären Zusammenhänge; die [Bildbeschreibungen](thesis-chapter-02-image-placeholders.md) liegen außerhalb des Thesistexts.
- Aktuelle Überarbeitung 2.1–2.3: zwei kurze Listings, eine Tabelle und zehn sichtbare Bildplatzhalter. Weitere Abschnitte folgen demselben Stil.

## Ziel und Bearbeitungsstand

**Fortschritt:** Abschnitte 2.1–2.3 sind im aktiven LaTeX-Kapitel ausformuliert. Die folgenden Absatzpläne und Einstiegstexte dokumentieren weiterhin die redaktionelle Grundlage; für den aktuellen Wortlaut gelten die `.tex`-Dateien. Abschnitte 2.4–2.13 bleiben Gerüste. [Prüfprotokoll für 2.1–2.3](thesis-chapter-02-sections-01-03-verification.md).

Kapitel 2 wird neu geschrieben. Die Reihenfolge und die 13 Hauptabschnitte entsprechen den Markdown-Kapiteln. Innerhalb der Thesis werden daraus **Abschnitte 2.1–2.13**, keine zusätzlichen Hauptkapitel.

Der bisherige Inhalt liegt vollständig im [V1-Archiv](../../Masterproject2/00_Documentation/thesis/archive/chapter-02-v1/README.md). Der Neuaufbau folgt der Untergliederung der Markdown-Dateien. Abschnitte 2.1–2.3 enthalten erklärende Texte und Listings; die weiteren Abschnitte enthalten noch Einstiege und Übergangsentwürfe. Das Gesamt-Kapitel ist noch nicht fertiggestellt.

Die Thesis bleibt englisch. Dieser Plan ist eine deutschsprachige redaktionelle Arbeitsgrundlage. Ausgangspunkt sind die [aktuellen Markdown-Kapitel](README.md) und deren [Quellstand und Prüfgrenzen](source-reference.md). Vor Übernahme exakter API-Listings in die Thesis wird die jeweilige aktuelle Implementierung erneut abgeglichen.

## Erzählweise und roter Faden

Als durchgehendes Beispiel dient **ein PickAt-Auftrag mit UR_ALPHA, GRIPPER und PICK** aus der aktuellen V2-Anwendung. Er beginnt mit einem benannten BRF-Punkt und endet mit einem korrelierten Ausführungsergebnis. Als Gegenbeispiele dienen fehlende Objektbestätigung, konkurrierendes Jogging und eine Unterbrechung. Das sind erklärende Szenarien, keine behaupteten Mess- oder Inbetriebnahmeergebnisse.

Jeder Abschnitt entwickelt seine Erklärung in derselben Reihenfolge:

1. Eine konkrete Frage aus diesem Auftrag eröffnet das Thema.
2. Der Text erklärt Zuständigkeiten und Mechanismus.
3. Ein kleines Beispiel zeigt den Mechanismus an Daten, Aufrufen oder einer Abbildung.
4. Voraussetzungen und Grenzen präzisieren die Fähigkeit.
5. Der letzte Absatz motiviert das nächste Thema.

Definitionen werden an einer Stelle eingeführt und später angewendet. Ein Pointer wird beispielsweise in 2.3 erklärt; 2.10 zeigt die konkrete Verdrahtung, ohne dieselbe Pointer-Einführung zu wiederholen. Fähigkeiten werden mit ihren Bedingungen beschrieben statt aus vorhandenen Klassennamen abgeleitet.

## Übergang aus Kapitel 1

**Vorgeschlagener Kapitelanfang:**

> The previous chapter established the need for a manufacturer-independent connection between a PLC application and robotic equipment. This chapter explains how the current ROBITF V2 implementation provides that connection. A pickup request serves as a running example: the application supplies the equipment and parameters, the framework coordinates execution and authority, and a native adapter exchanges commands and feedback with the controller.

Danach kurz erklären: Architektur und Quellimplementierung sind Gegenstand dieses Kapitels; erfolgreiche Hardwarevalidierung wird daraus nicht abgeleitet. Die spätere V1-Demonstratorbeschreibung bleibt als solche gültig.

## 2.1 Architecture and responsibilities

Grundlage: [01 Architecture](01-architecture.md). Ziel: Leser können Application, Bibliothek, Adapter, Controller und unabhängige Schutzfunktionen unterscheiden.

**Einstieg:**

> When the application asks Alpha to pick up a part, it does not send a controller-specific motion program directly. The request passes through components with different responsibilities. Understanding these boundaries explains which parts of an application can be reused when the controller changes.

**Absatzfolge:**

- Zuerst den vollständigen Request/Feedback-Weg zeigen und die Entscheidung der Anwendung von der nativen Bewegungsausführung trennen.
- Die sieben Projekte nach Verantwortung erklären; Abhängigkeitsgraph und zyklischen Aufrufgraph ausdrücklich unterscheiden.
- Das Komponentenmodell aus gemeinsamer Basis, Spezialisierung und zusammengesetzten Features entwickeln. Aktuelle `EXTENDS`-Deklarationen verwenden.
- Die unterschiedlichen Beziehungen Eigentum, Zyklusbesitz, Abhängigkeit, Exposition und momentane Ausführungsautorität erläutern.
- Mit einer knappen Fähigkeitsübersicht enden: vorhandene Bibliotheksimplementierungen versus aktuell integrierte UR/Gripper/PickAt-Anwendung.

**Beispiel:** Dieselbe Roboterinstanz stellt PICK die Rollen `ROBOT`, `ROBOT_RESOURCE` und `ROBOT_FEEDBACK` bereit. Drei Referenzen bedeuten drei Verträge, nicht drei Roboter.

**Abbildungen:** F01 Systemgrenzen, F02 Projektabhängigkeiten, F04 Zusammensetzung, F06 Interfaces. Keine vollständige Methodentabelle im Fließtext.

**Übergang:**

> These relationships describe how the software is assembled. They do not yet explain when a component may accept work or how its state changes over successive PLC cycles. The component runtime provides that behavior.

## 2.2 Component runtime

Grundlage: [02 Component runtime](02-component-runtime.md). Ziel: Lifecycle, Workload und Zyklusreihenfolge sind unterscheidbar.

**Einstieg:**

> A configured pickup skill can be active while waiting for its next request. ROBITF therefore separates the lifecycle of the component service from the execution of an individual workload. Both are updated through explicitly assigned cyclic calls.

**Absatzfolge:**

- Komponenten-Lifecycle zunächst ohne alle Sonderpfade erklären; danach die Grenzen dieses vereinfachten Basismodells benennen.
- `READY`, aktiver Service und laufende Einzelausführung am zeitlichen Beispiel abgrenzen.
- Teilnehmer, Allow/Wait/Deny und Hooks erklären; Bedingungen werden gesammelt, der Host entscheidet über den Zustandswechsel.
- Einen Zyklus mit Kontextprüfung, aktuellen Beobachtungen, Requests, Hooks und Statusveröffentlichung durchgehen.
- Single cycle owner und UR-Reihenfolge Transport → Kommunikation → Device/Features zeigen. Host-ID und Owner-ID unterscheiden.

**Beispiel:** PICK ist als Service `EXECUTING`, obwohl noch kein Pick-Auftrag aktiv ist. Ein wiederholter Zykluskontext erzeugt keinen zweiten regulären Lifecycle-Durchlauf.

**Abbildungen:** F08 Lifecycle, F09 Service/Workload-Zeitlinie, F11 Transition-Voten, F10 Zyklus. Keine Gleichsetzung eines Softwarezustands mit physischem Stillstand.

**Übergang:**

> Cyclic processing requires a stable configuration and an unambiguous request to act on. The next section explains where configuration data lives, which values are retained for an execution, and how requests are identified.

## 2.3 Settings, snapshots and requests

Grundlage: [03 Settings and requests](03-settings-and-requests.md). Ziel: Datenlebensdauer und zeitliche Bedeutung eines Auftrags verstehen.

**Einstieg:**

> A target edited for the next pickup must not redirect a movement that has already been accepted. ROBITF distinguishes application-owned settings, editable execution parameters and the snapshot used by a particular run.

**Absatzfolge:**

- Settings-Instanz in der Anwendung, Pointer im FB und schrittweise Bindung der geerbten/composed Settings erklären.
- Live-Konfiguration von Run-Parametern und laufenden Feedbackwerten trennen. Unterschiedliche Wirksamkeitszeitpunkte erklären.
- Snapshotbildung bei Annahme einschließlich Zielauflösung darstellen.
- ID-Domänen mit einem gemeinsamen Zahlenbeispiel erklären: Caller, Request, Execution, Context, Native Command und Stop Sequence.
- Acceptance/Completion, begrenzte Historien, Wiederholungen und ID-Erschöpfung erläutern.

**Beispiel und Listing:** Drei aktuelle Settings-Bindungen aus `InitializeApplication`; anschließend eine Zeitlinie: Zielentwurf ändern → Auftrag annehmen → Entwurf erneut ändern, während der akzeptierte Ziel-Snapshot gleich bleibt. Live-Freigabe kann trotzdem entfallen.

**Abbildungen:** F16 Pointerbindung, F17 Snapshot, F19 ID-Kette, F20 Annahme/Abschluss.

**Übergang:**

> An accepted request now has a defined identity and stable inputs. To carry it out, the device must exchange that request with a controller and interpret the returning observations. This is the responsibility of communication and native adapters.

## 2.4 Communication and native adapters

Grundlage: [04 Communication](04-communication-and-adapters.md). Ziel: Herstellerabstraktion und Qualität der Rückmeldungen erklären.

**Einstieg:**

> A common motion request has to become a command understood by the selected controller. The communication layer supervises this exchange, while the adapter and transport provide the native representation and connection.

**Absatzfolge:**

- Request vom Device bis zum Transport und Feedback zurück verfolgen.
- Connection, Controller-Readiness, Dispatch-Permission, Command-Status und Feedback-Freshness getrennt erklären.
- UR-Kanäle als konkretes Protokollbeispiel einführen; Gemeinsamkeiten und Unterschiede anderer Adapter knapp einordnen.
- Effektive Capability als Schnittmenge von Device, Resolver, Adapter, Encoding und Laufzeitbedingungen erklären.
- Verbindungsverlust, veraltetes Feedback und unbekannten Ausgang behandeln; Recovery später referenzieren.

**Beispiel:** Der Controller ist verbunden, aber noch nicht bereit. Alternativ: Eine alte Completion trägt eine andere Command-ID und darf den aktuellen Move nicht abschließen. Ein kurzer Vergleich der Axis-Validierung mit der breiteren Adapterabfrage zeigt Capability-Grenzen.

**Abbildungen:** F22 Request-Reise, F23 UR-Kanäle, F25 Freshness, F27 Capability-Filter.

**Übergang:**

> Reliable exchange alone does not define what a motion command means. Its target, frame, dynamics and authority must also be interpreted consistently before the controller can receive it.

## 2.5 Motion, geometry and authority

Grundlage: [05 Motion](05-motion-and-geometry.md). Ziel: Bedeutungen der Bewegungsdaten und Bedingungen für Bewegungsautorität erklären.

**Einstieg:**

> The same three displacement values can describe different physical movements when expressed in the robot base or in a rotated tool frame. ROBITF resolves this meaning before dispatch and checks whether the caller has authority to request the movement.

**Absatzfolge:**

- Frames, Transformationsrichtungen und PLC-Einheiten zuerst anhand einer einzigen geometrischen Situation einführen.
- Absolute WRF/CRF-Auflösung und relative BRF/TRF-Bewegungen unterscheiden; TCP als Rotationszentrum erklären.
- MoveL, Cartesian MoveJ und Joint-Targets vergleichen. Posture-Hints von expliziten Gelenkzielen trennen.
- Dynamics-Defaults, Overrides, Softwaregrenzen und native Limits erklären, einschließlich Einheitenwechsel.
- Motion-Lease und Ausführungs-Resource-Grant als verbundene, aber unterschiedliche Mechanismen darstellen.

**Beispiele:** Gedrehtes Werkzeug und identischer relativer X-Offset; 25 mm/s entsprechen 0.025 m/s; Jogging konkurriert mit einer Skill-Lease. Zahlen aus aktuellen Settings als Konfiguration kennzeichnen, nicht als gemessene Geschwindigkeit.

**Abbildungen:** F29 Frames, F31 Relative Bewegung, F33 Move-Formen, F37 Limits, F39 Lease.

**Übergang:**

> Motion interpretation depends on the active tool and on the target data supplied to the device. Reusable features manage these inputs and provide the manual operations used to prepare them.

## 2.6 Tools and reusable features

Grundlage: [06 Features](06-tools-and-features.md). Ziel: Fähigkeiten der Feature-Bausteine mit ihren Voraussetzungen erklären.

**Einstieg:**

> Before Alpha can use a taught pickup point, the application must establish which tool is mounted and which TCP the controller uses. Tool handling, point management and jogging provide related services around the device's motion interface.

**Absatzfolge:**

- Registriertes, konfiguriertes, physisch montiertes und aktives Tool abgrenzen.
- Commissioning-Acknowledgement und tatsächliches SetTCP als verschiedene Vorgänge erklären; Bare-Flange-Fall ergänzen.
- Gripper-Aktuation, Feedback und unabhängige Objektbestätigung erläutern.
- PointManager als Live-Datenbank mit Editierkopie und asynchronem Fileservice beschreiben.
- Jogging, Heartbeat, Translation/Orientation-Dynamics sowie Safety-Input- und Pallet-Feature erklären.

**Beispiele:** `SelectTool` sendet keinen TCP-Befehl; ein gespeicherter Punkt wird erst über den vorgesehenen Load-Pfad aktiv; doppeltes Pallet-Commit zählt nicht doppelt. Der Bedienablauf bleibt kurz und technisch.

**Abbildungen:** F40 Toolrollen, F41 TCP-Wege, F44 Punktkopien, F46 Jog-Timing, F48 Pallet.

**Übergang:**

> These features make individual device operations available under defined conditions. A pickup, however, requires several operations to be coordinated over time. The execution layer supplies the common mechanism for that coordination.

## 2.7 Executions, sequences and resources

Grundlage: [07 Execution](07-execution.md). Ziel: Ausführungsengine erklären, bevor konkrete Skills beschrieben werden.

**Einstieg:**

> A pickup must wait for the approach to finish before closing the gripper. The execution layer tracks this progression through identified child operations, retained sequence state and explicit resource authority.

**Absatzfolge:**

- Von Service-Readiness zu `StartExecution`, Snapshot, ACCEPTED, Ressourcen und `OnStart` führen.
- Ausführungszustände und Timeouts erklären, ohne Komponenten-Lifecycle erneut einzuführen.
- Submit-once/Register/Wait am ersten Bewegungs-Child zeigen.
- Sequential/Concurrent Patterns und gemeinsame E3-Basis von Skill, Procedure, Process einordnen.
- Ressourcenreihenfolge, Delegation, Rückgabe und Fehler-Cleanup erläutern; keine physische Sicherheit aus einer Reservierung ableiten.

**Beispiel und Listing:** Kurzer gekürzter Ausschnitt aus `PickAt.SubmitMove` plus zugehöriger Wait-Schritt. Separate IDs und gemeinsamer Context eines Eltern-/Kind-Auftrags werden grafisch dargestellt. Keine neue ungetestete Beispiel-Engine erfinden.

**Abbildungen:** F49 Execution-Lifecycle, F51 Scanfolge, F52 Identitäten, F55 Delegation.

**Übergang:**

> The sequence and resource mechanisms do not prescribe a particular production task. Concrete skills select operations and conditions to implement reusable behavior. The following examples show the capabilities built on that common execution model.

## 2.8 Standard skill capabilities

Grundlage: [08 Skills](08-skill-capabilities.md). Ziel: Konkrete Fähigkeiten greifbar machen, ohne zehn vollständige Codes abzudrucken.

**Einstieg:**

> PickAt illustrates how a short handling sequence combines movement, gripper actuation and process evidence. Other standard skills reuse the same execution contracts while adding different targets, sensors or coordination requirements.

**Absatzfolge:**

- PickAt ausführlicher erklären: BRF-Ziel, Offset, Approach-Richtung, Joint-Approach, Linear-Target, Grip/Objektprüfung und Retract.
- PickPlace/PlaceAt/DropAt vergleichend statt wiederholend beschreiben.
- PressButton und Search-Skills anhand ihrer externen Bedingungen erklären.
- DetectColor als Messung plus korrelierte Anwendungsklassifikation erklären.
- ChangeTool/Landmark als komplexere Ressourcen-/Evidenzbeispiele einordnen.
- Mit Capability-Tabelle und Unterbrechungsgrenzen abschließen.

**Beispiele:** Reale Schrittzahlen aus `OnExecute`; ein Objektfeedback, das erst nach Abschluss der Gripper-Aktuation bestätigt wird; Classification-ID passt nicht zur Messung. Keine erfolgreiche physische Aufnahme behaupten.

**Abbildungen:** F57/F58 PickAt, F61 PickPlace, F63 Search, F64 DetectColor. Weitere Skills bei Bedarf mit kleinen Sequenzstreifen.

**Übergang:**

> A skill coordinates a bounded task on its required resources. A cell must additionally decide which process may run and how global mode, readiness and stop requests affect the participating equipment. CELL provides this coordination boundary.

## 2.9 Cell coordination

Grundlage: [09 CELL](09-cell-coordination.md). Ziel: Bibliotheksfähigkeit und Integrationsgrenze unterscheiden.

**Einstieg:**

> CELL groups device and process status into a common operational view and forwards global requests. It coordinates registered instances without taking over the application's responsibility to create and cycle them.

**Absatzfolge:**

- Registrierung, required/optional und sealing erklären.
- Mode, Auswahl, Start und ein aktiver Prozess einordnen.
- Dispatch und Tickets vom vollständigen Prozessende unterscheiden.
- Global Stop/Reset und externe Motion-Evidence behandeln.
- Speed-Minimum und nötige Propagation erklären; aktuelles Fehlen in RUNTIME festhalten.

**Beispiel:** Zelllimit 80 %, Gerät 100 %, Ausführung 60 % ergibt 60 %. Als Rechenbeispiel kennzeichnen. Ein ausgewählter Prozess wird durch die Auswahl allein nicht gestartet. Keine CELL-Instanz im bestehenden MAIN erfinden.

**Abbildungen:** F67 Zyklusverantwortung, F68 Start, F70 Override. F71 V1-Demonstrator höchstens als kurzer Kontextverweis.

**Übergang:**

> The library defines these coordination mechanisms, but an application must bind them to concrete instances and inputs. The current V2 application provides a smaller UR, gripper and PickAt example through which those integration responsibilities can be followed.

## 2.10 How the current application uses ROBITF

Grundlage: [10 Application](10-application.md). Ziel: Mechanismen aus 2.1–2.9 in einer konkreten Verdrahtung zusammenführen.

**Einstieg:**

> The current application creates UR_ALPHA, GRIPPER and PICK as long-lived instances in MAIN. Their settings, interface bindings and cyclic calls connect the reusable library mechanisms to one concrete pickup example.

**Absatzfolge:**

- Projektstruktur und Objektgraph kurz zeigen; IDs und Taskperiode nennen.
- Settings-, Interface- und Toolbindung mit zwei bis drei kleinen Ausschnitten erklären.
- Startup-Ladder samt asynchronem Lifecycle-Tracking verfolgen.
- MAIN-Scan und Freigabekette zeigen; Konstanten/Commissioning-Assertions klar von gemessenem I/O trennen.
- Einen lokalen Auftrag mit Receipt, Run und Result durchverfolgen; lokale/HMI-Ownership und Rearm erklären.
- V1-Demonstrator nur abgrenzen: korrektes früheres Setup, noch nicht vollständig in V2 integriert.

**Beispiel:** Auftragsflanke → `StartExecution` → festgehaltene Execution-ID → Kindbewegungen → Result. Aktuelle Defaultwerte für PICK zeigen, keine Anleitung zur Aktivierung realer Hardware aufnehmen.

**Abbildungen:** F72 Objektgraph, F74 Startup, F75 Scan, F76 Freigabe, F77 End-to-End.

**Übergang:**

> The same request path must remain understandable when a prerequisite is missing or execution is interrupted. Diagnostics identify the cause, while stopping and recovery determine what further work is permitted.

## 2.11 Diagnostics, stopping and recovery

Grundlage: [11 Diagnostics](11-diagnostics-and-recovery.md). Ziel: Ursacheninformation und physische Fortschrittsbedingungen verbinden.

**Einstieg:**

> If Alpha rejects a movement, the application needs a reason associated with that attempt. If motion is interrupted, it additionally needs current evidence of termination. ROBITF treats reporting, stop confirmation and permission to continue as separate concerns.

**Absatzfolge:**

- Runtime-Log versus retained diagnostic erklären; Schweregrad und Lifecyclewirkung unterscheiden.
- Diagnostic-Lifetime, native/cause identity und Registrygrenzen beschreiben.
- Erste Ablehnungsursache durch die Schichten verfolgen; neue Invocation versus alte Result-Historie zeigen.
- Stop-Request, Stop-Sequence und Standstill-Evidence als gemeinsame Erfolgsbedingungen erklären.
- Ack, Resolve, Reset, Recover, Application-Rearm und Resume/New Run voneinander abgrenzen.
- Mit einem unterbrochenen relativen Move und autorisierter Fortsetzung die Grenzen zeigen.

**Beispiele:** Transportlimit liefert konkrete Ursache; 100-mm-Relativauftrag endet nach 40 mm und darf nicht blind erneut gesendet werden. Zahlen im zweiten Beispiel sind rein geometrisch. Ein FAULTED-Zustand wird nicht als Stillstand dargestellt.

**Abbildungen:** F80 Diagnosewege, F82 Cause-Chain, F84 Stop-Evidence, F86 Recovery, F87 Replay.

**Übergang:**

> These distinctions also have to survive the connection to an operator interface. Clients need current status and a correlated request contract so that a screen action cannot be mistaken for completed equipment behavior.

## 2.12 HMI and external-client contracts

Grundlage: [12 HMI](12-hmi-and-clients.md). Ziel: PLC-Vertrag erklären; HMI-Repository nicht vollständig dokumentieren.

**Einstieg:**

> The HMI observes the same component and execution mechanisms used by application code. It receives status snapshots and submits requests through mailboxes, while validation and equipment authority remain in the PLC.

**Absatzfolge:**

- Status, Draft und Request als getrennte Datenrichtungen erklären.
- Mailbox-Transaktion einschließlich IDs, Caller und Ownership durchgehen.
- Jog-Heartbeat und einzelne Steuerungsrequests unterscheiden.
- Revision-/Session-gebundene Acknowledgement-Transaktion darstellen.
- OPC-UA/ADS-Symbole und Build-Kompatibilität erklären; mögliche SCADA-Nutzung von gelieferter Liveintegration abgrenzen.

**Beispiel:** Ein alter Diagnosesnapshot wird nach Wiederaktivierung abgelehnt; Client muss neu lesen. Als schematische Transaktion statt ungeprüfter Browser-/HMI-Code darstellen.

**Abbildungen:** F88 Datenvertrag, F89 Mailbox, F90 Ack, optional F92 Unknown-Anzeige.

**Übergang:**

> The same interfaces can also support development tools and simulated endpoints. The final section places simulation, extension and library delivery around the implementation and states which conclusions the available evidence supports.

## 2.13 Simulation, extension and delivery

Grundlage: [13 Simulation and extension](13-simulation-and-extension.md). Ziel: technische Anschlussmöglichkeiten und Evidenzgrenzen abschließen.

**Einstieg:**

> A stable controller boundary allows development against selected simulated behavior and provides a place to add another adapter. These possibilities depend on compatible contracts and artifacts; source availability alone does not establish a validated installation.

**Absatzfolge:**

- Physischer und simulierter Endpoint mit UR-Netzwerkpfad und Mecademic-ADS-Brücke gegenüberstellen.
- Point/Tool/Frame-Dateien, RoboDK-Daten und aktive PLC-/TCP-Zustände unterscheiden.
- Adapter-/Feature-/Skill-Erweiterung an vorhandenen Verträgen erklären, ohne vollständiges Erweiterungstutorial zu wiederholen.
- Source, Export, installierte Library, Consumer-Auflösung und Symbole als verschiedene Artefakte erklären.
- Capability-/Evidenzmatrix als Schluss: implementiert, integriert, simuliert, physisch validiert. Offene Themen nicht als aktuelle Fähigkeiten darstellen.

**Beispiel:** Änderung am Bibliotheksquellcode aktualisiert nicht automatisch die von RUNTIME aufgelöste `.library`. Eine RoboDK-Dateiänderung ersetzt nicht automatisch den PointManager-Livebestand. Alte Simulationssymbolpfade müssen vor Nutzung mit V2 abgeglichen werden.

**Abbildungen:** F94 Simulationspfade, F96 Datengrenzen, F99 Artefakte, F100 Evidenz.

**Übergang:**

> The chapter has described how V2 connects configuration, device operations, execution and feedback. The following application chapter documents the V1 demonstrator setup. It provides concrete production context, while its task scheduling and interface details remain distinct from the current V2 integration described here.

## Beispiele: Umfang und Verbindlichkeit

| Beispiel | Form | Aussage / Grenze |
| --- | --- | --- |
| UR/PICK-Interfacebindung | Kleines aktuelles ST-Listing | Gleiche Instanz, unterschiedliche Rollen; kein vollständiges MAIN. |
| Settings und Snapshot | Listing + Zeitlinie | Draft änderbar, akzeptierter Auftrag stabil, Permission live. |
| MoveL/MoveJ/Frames | Räumliche Skizze | Semantik und Frame-Richtung; keine vorhergesagte reale Bahn. |
| PickAt-Kindauftrag | Quellgekürztes Listing | Einmal senden, Receipt registrieren, passende Completion abwarten. |
| Objektfeedback fehlt | Sequenz-/Signalbeispiel | Gripper-Done allein belegt keinen erfolgreichen Pick. |
| Native Limit-Ablehnung | Fehlerkette | Ursache der aktuellen Invocation, nicht nur allgemeiner Fault. |
| Unterbrochener relativer Move | Geometrische Beispielzahlen | Replay-Hazard, keine automatische Replan-Fähigkeit behaupten. |
| HMI-Acknowledgement | Client/PLC-Sequenz | Instance/Revision/Session und frischer Request sind erforderlich. |
| V1-Demonstrator | Kurzer Kontextabsatz | Gültige historische Anlage; keine neue V2-Inbetriebnahmebehauptung. |

## Abgrenzung zu den weiteren Thesis-Kapiteln

- **Kapitel 3:** V1-Demonstrator und dessen gültige Einrichtung bleiben erhalten. Direkte Behauptungen, er benutze bereits die eben beschriebene V2-API, müssen angepasst werden.
- **Kapitel 4:** Detaillierte Simulationskonfiguration und Bedienung bleiben dort; 2.13 beschreibt Mechanismen und Grenzen.
- **Kapitel 5:** Konkrete Stäubli-/SlowPull-Erweiterungen bleiben als versionsgebundene Fallbeispiele. Kapitel 2 erklärt nur die V2-Erweiterungsstellen.
- **Kapitel 6:** Als Zukunftsvorschlag formulierte Mechanismen prüfen, wenn sie in V2 inzwischen vorhanden sind. Unverifizierte Restpunkte als solche erhalten.
- **Anhänge:** Umfangreiche Listings/Referenztabellen dort statt im Erzählfluss. V1-Listings nicht durch ein neues Kapitel-2-Label scheinbar zu V2-Belegen machen.

Die [Verweisliste](thesis-chapter-02-reference-migration.md) enthält 30 bestehende Verweise außerhalb des alten Kapitels auf dessen Labels. Diese werden nach Fertigstellung der betreffenden neuen Inhalte einzeln umgestellt.

## Schreib- und Prüfablauf

1. Abschnitte 2.1–2.3 als zusammenhängenden Text fertigstellen; Begriffe und Beispielidentitäten festlegen.
2. 2.4–2.6 schreiben, einschließlich geometrischer Beispiele und eindeutiger Einheiten.
3. 2.7–2.10 schreiben; den vollständigen PickAt-Auftrag gegen die aktuellen Quellen verfolgen.
4. 2.11–2.13 mit denselben IDs/Begriffen abschließen und Versionsgrenzen zu späteren Kapiteln prüfen.
5. Figuren/kurze Listings einsetzen; Übergänge im Gesamtdurchlauf glätten.
6. Externe Labels, Literatur und V1/V2-Aussagen bereinigen; danach Thesis kompilieren und Layout/Referenzen prüfen.

Vor dem endgültigen Text je technischem Beispiel prüfen: Quelle und Methode, aktuelle Signatur, Einheiten/Frame, Annahme versus Abschluss, Feedbackgültigkeit, Ownership, Fehler-/Stop-Pfad und belastbarer Fähigkeitsstatus. Diese Punkte sollen die Erklärung präzisieren, nicht als wiederholte Warnkästen den Lesefluss unterbrechen.
