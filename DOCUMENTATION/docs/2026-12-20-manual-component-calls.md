# Komponenten manuell und ohne CycleContext aufrufen

Die Library unterstützt jetzt den üblichen zyklischen FB-Aufruf. Die Application legt selbst fest, welche Instanzen in welcher Reihenfolge einmal pro MAIN-/PLC-Zyklus aufgerufen werden. Diese Änderung fügt in der Application keine Aufrufe ein. Es gibt keinen globalen Scheduler, der Komponenten aus einer Liste ausführt.

Der spätere manuelle Aufruf lautet beispielsweise `MeineKomponente();`. Der FB-Body der Library führt die für seinen konkreten Typ passende Verarbeitung aus: Lifecycle, Device-ServiceCycle, Kommunikations-/Jog-ServiceCycle beziehungsweise PointManager inklusive Datei-Service. Alle von `FB_0_Component` abgeleiteten Library-FBs reichen ihren Body über `SUPER^();` an die gemeinsame Implementierung weiter. Eigene Ableitungen mit einem eigenen Body müssen dies ebenfalls tun.

## Identität und Namen

- `FB_0_Component` erhält den tatsächlichen Instanzpfad über TwinCAT `reflection` / `instance-path` / `noinit`.
- `GetIdentity()` und `Setup()` können die Identität automatisch auflösen. `stIdentity.nComponentId = 0` fordert eine automatische ID an; ein leerer Name fordert den Namen aus dem letzten Segment des Instanzpfads an.
- `GVL_COMPONENTS.IdentityRegistry` verwaltet die Zuordnung von vollständigem Instanzpfad zu ID. Die automatische Vergabe beginnt bei `16#40000000`; belegte explizite IDs werden übersprungen. Eine ID darf nicht zu zwei unterschiedlichen Pfaden gehören.
- Bereits bestehende explizite IDs und Namen bleiben möglich. Eine vor Setup automatisch angelegte Identität kann dabei noch auf eine freie explizite ID umgestellt werden; eine bereits konfigurierte Identität wird nicht neu gebunden.
- Die Registry speichert Pfade und IDs, keine Komponentenpointer. Wiederholte Abfragen desselben Pfads vergeben keine zusätzlichen IDs.
- `FB_init` erhöht keinen globalen Zähler und liest keine noch nicht fertig initialisierten Reflection-Felder. Die eigentliche Registrierung erfolgt verzögert, nachdem die Initialisierung beziehungsweise das Kopieren der Instanz abgeschlossen ist.
- IDs bleiben während derselben Laufzeitsitzung bei gleichem Pfad erhalten. Nach einem vollständigen Neustart kann eine andere Registrierungsreihenfolge andere automatische Nummern ergeben. Für dauerhaft gespeicherte Zuordnungen den Instanzpfad oder weiterhin explizite IDs verwenden.
- Beim Entfernen von Instanzen während Online Change werden deren Nummern nicht wiederverwendet. Die Tabelle hat 1024 Einträge und meldet ihre Erschöpfung ausdrücklich. Das Umbenennen/Verschieben einer bereits konfigurierten Instanz erfordert erneutes Application-Setup nach Neustart.

Der Anzeigename darf weiterhin explizit überschrieben werden. Der HMI-Pfad `sHmiPath` wird, wenn leer, ebenfalls aus dem Compilerpfad gebildet: `<PLC-Projekt>.MAIN.Instanz` ergibt `MAIN.Instanz`. Ein vorhandener expliziter HMI-Pfad wird beibehalten.

## Owner über eine Referenz

Alle Komponenten besitzen den optionalen Eingang `OWNER : I_Component`. Bei gesetzter Referenz liest Setup die tatsächliche Identität dieses Owners. Eine widersprüchliche zusätzlich angegebene Owner-ID oder ein Owner auf die eigene Instanz wird abgewiesen. Die Owner-Bindung gehört weiterhin zur fachlichen Verdrahtung und wird nicht aus einer zufälligen Aufrufreihenfolge geraten.

Bei einem MotionDevice erhalten die enthaltenen Softwarefeatures diese Referenz aus ihrer übergeordneten Instanz. `SetupFeatures()` kann die IDs aller vier Features automatisch vergeben; die bisherigen numerischen Parameter sind optional. Auch `FB_A4_Robot_UR.Initialize()` akzeptiert ausgelassene ID-, Namens- und CycleOwner-Angaben.

## Zyklusverarbeitung ohne Benutzerzähler

Der direkte FB-Aufruf benötigt weder `stContext`, `nCycleId`, `nHostId` noch einen von der Application erhöhten Counter. Die Library liest Taskindex und konfigurierte Zykluszeit aus den PLC-Taskinformationen. Eine kleine interne Task-Zuordnung stellt denselben Zykluskontext für die Komponenten derselben Task bereit. Sie überspringt die reservierte ID 0 und behandelt den Überlauf des Systemzählers. Bruchteile einer Millisekunde werden taskweit aufgesammelt, damit etwa eine 1,5-ms-Task nicht dauerhaft als 1-ms-Task behandelt wird.

Die vorhandenen TIME-basierten Timer setzen eine Taskzykluszeit von mindestens 1 ms voraus. Eine Instanz darf nur aus einer PLC-Task zyklisch aufgerufen werden. Ein versehentlich wiederholter direkter Aufruf in derselben Taskrunde wird nicht ein zweites Mal abgearbeitet. Diese internen Prüfungen verlangen keine zusätzlichen Aufrufe oder Zähler im MAIN.

Im direkten Aufrufmodell laufen enthaltene `MOTION`, `SAFETY`, `PM`, `JOG` und `UR_COMM` nicht zusätzlich durch einen zyklischen Aufruf ihres übergeordneten Geräts. Ihre eigenen manuellen FB-Aufrufe sind ebenfalls vom Benutzer vorzusehen. Das Gerät tauscht weiterhin die benötigten Status-/Parameterdaten mit den Features aus. Hardware-Transporthelfer, die nicht von `FB_0_Component` erben, bleiben interne Implementierungsdetails ihrer Adapter.

Die Aufrufreihenfolge und die dazu passende Verdrahtung liegen bei der Application. Ein Aufruf führt nicht automatisch `Start`, eine Bewegung oder einen Skill-Execute-Auftrag aus. Die bisherigen Lifecycle-, Berechtigungs-, Ressourcen- und Feedbackprüfungen bleiben bestehen. Fehlende strukturelle Bindungen verhindern Setup und werden über die vorhandenen Diagnosestrukturen gemeldet.

## Bestehende explizite Aufrufer

Die bisherigen `Cyclic(stContext)`- und `ServiceCycle(stContext)`-Methoden bleiben als Übergang erhalten. In diesem bisherigen Modell bleibt die bisherige Verarbeitung interner Features bestehen. Direkte FB-Aufrufe und explizite Cyclic-/ServiceCycle-Aufrufe dürfen für dieselbe Instanz nicht gemischt werden.

Die bestehende HMI-Registry ist von der neuen Identitätstabelle getrennt: `HMI_REGISTRY` bleibt der optionale Zielvertrag für Discovery-Deskriptoren. Der automatische Name/Pfad reduziert die dort nötigen manuellen Angaben, installiert jedoch keinen Aufrufer und ändert keine Application- oder HMI-Verbindungskonfiguration.

## Prüfung und Quellen

`tools/test_component_calls.py` kontrolliert Vererbungsweiterleitung, passiven Init/Registry-Vertrag, Referenz-Owner, Taskkontext und die Unterdrückung zusätzlicher Child-Zyklusaufrufe. `tools/Test-ComponentCallsBuild.ps1` kompiliert eine unveränderte Kopie der vorhandenen Application in einem Library-eigenen Prüfverzeichnis. Das Skript fügt keine MAIN-Aufrufe ein und führt weder Login, Start, Download noch Aktivierung einer PLC aus.

Die Quellverträge folgen den Beckhoff-Dokumentationen zu [Instanzpfaden](https://infosys.beckhoff.com/content/1033/tc3_plc_intro/2529681547.html), [SUPER-FB-Aufrufen](https://infosys.beckhoff.com/content/1033/tc3_plc_intro/2528837771.html) und [PLC-Taskinformationen](https://infosys.beckhoff.com/content/1033/tc3_plc_intro/714821259.html).
