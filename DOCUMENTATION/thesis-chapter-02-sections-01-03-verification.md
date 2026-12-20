# Thesis 2.1–2.3 — Inhaltsprüfung und Build

Die Abschnitte wurden auf Englisch ausgearbeitet und gegen den aktuellen lokalen Arbeitsbaum von ROBITF_Library und ROBITF_Application geprüft. Das ist eine Prüfung technischer Aussagen anhand der Quellen, keine TwinCAT-Kompilierung oder Verhaltensvalidierung einer laufenden Anlage.

## Ergebnisse

| Abschnitt | Inhalt und Beispiele | Maßgebliche Quellprüfung |
| --- | --- | --- |
| [2.1 Architecture](../../Masterproject2/00_Documentation/thesis/content/02_architecture/01_architecture.tex) | Sieben Projekte, Komponenten/Komposition, E3-Rollen, Ownership, UR/PICK-Beispiel und Fähigkeitsgrenzen | Tatsächliche `.plcproj`-Referenzen; FB-Deklarationen; `MAIN.InitializeApplication`; drei Capability-Bindungen als Originalausschnitt |
| [2.2 Component runtime](../../Masterproject2/00_Documentation/thesis/content/02_architecture/02_component_runtime.tex) | Service/Workload, Basis-Lifecycle, Transition-Voten, Unterbrechungen, Hook-Reihenfolge, Zyklus und Setup | Component `Setup`, `Config`, `Cyclic`, `Transition`, `SubmitControl`; TransitionManager; UR `ServiceCycle`; MAIN-Scan und Zyklus-Listing |
| [2.3 Settings and requests](../../Masterproject2/00_Documentation/thesis/content/02_architecture/03_settings_and_requests.tex) | Settings-Pointer, Snapshot/Live-Evidence, Identitätsrollen, Acceptance/Completion, Replay und Historien | Settings-/Request-DUTs; `BindSettings`-Kette; PickAt `OnAcceptParameters`, `BuildTargets`, `ObjectConfirmed`; Executable `StartExecution`, `BeginRequest`, `OnLifecycleObserved`; RequestManager `SubmitCore` |

- Alle drei ST-Listings wurden nach Vereinheitlichung von Leerraum als zusammenhängende Ausschnitte des aktuellen MAIN-Codes bestätigt. Sie sind als Ausschnitte bezeichnet, nicht als eigenständige Programme.
- Die Werte Request 42 / Execution 7 sind ausdrücklich illustrative Identitäten, keine erfasste Laufzeitmessung.
- Kapitelstruktur und Übergänge bleiben bei der vereinbarten Reihenfolge. Keine fehlende Grafik wird als vorhandene Abbildung referenziert.
- Zwei lokale Quell-Bibliografieeinträge wurden ergänzt. Es werden keine unverifizierten externen Quellen für die neuen Implementierungsbeschreibungen behauptet.
- [Maschinenlesbare Quellfingerabdrücke](thesis-chapter-02-sections-01-03-verification.json) dokumentieren 31 Quelldateien und die drei Listing-Prüfungen. Sie identifizieren den geprüften Arbeitsbaum, nicht nur einen Git-HEAD.

## Präzisierungen gegenüber vereinfachten Beschreibungen

- Basis-Reset führt zu `RECOVERY_REQUIRED`; Recover ist ein eigener Request.
- Ordinary Transition-Voten blockieren nicht pauschal den Eintritt in Unterbrechungspfade.
- Setup versiegelt die Teilnehmerregistrierung; die Basis unterstützt keine beliebige spätere Umbindung.
- Zyklusprüfung vergleicht die letzte ID und prüft Reentranz; daraus wird keine allgemeine Multi-Task-Synchronisation abgeleitet.
- Component-Request-IDs haben einen Manager-High-Water-Mark; Executable-Requests werden pro Caller verfolgt.
- Gespeicherte Execution-Repeats vergleichen definierte Identitätsfelder, nicht den vollständigen neuen Parameterentwurf. Base Config behandelt bekannte IDs gesondert als Ablehnung.
- Snapshotting fixiert Parametereingaben und aufgelöste Ziele, nicht die laufenden Permission-/Sensorwerte.

## LaTeX-Prüfung

Der separate [Prüfbuild](../../Masterproject2/00_Documentation/thesis/_build/v2-sections-2-1-to-2-3/robotinterface.pdf) wurde mit XeLaTeX/latexmk erfolgreich erzeugt. Die ursprüngliche `_build/robotinterface.pdf` wurde nicht ersetzt.

LuaLaTeX scheiterte vor dem Einlesen der Kapitel am lokalen Fontloader mit `no writeable cache path`. Ein Versuch mit Cachepfaden im Workspace löste dieses Umgebungsproblem nicht. Der erfolgreiche XeLaTeX-Build dient als Struktur-/Layoutprüfung; die Projektkonfiguration wurde dafür nicht auf eine andere Standardengine umgestellt.

Die Gesamtthesis meldet weiterhin 31 unaufgelöste Verweisvorkommen auf alte Inhalte. Sie liegen außerhalb der neu geschriebenen Abschnitte; die bekannten Altverweise werden im [Migrationsprotokoll](thesis-chapter-02-reference-migration.md) behandelt. Der erfolgreiche Build bedeutet deshalb nicht, dass die gesamte Thesis bereits publikationsfertig ist.

PDF-Seiten 22, 26 und 29 wurden gerendert und visuell kontrolliert: Projekttabelle, Cycle-Listing und Identitätstabelle. Zwei neue überbreite Textstellen wurden umformuliert und erneut gebaut. Bereits vorhandene Layoutwarnungen in anderen Thesis-Teilen wurden nicht inhaltlich überarbeitet.
