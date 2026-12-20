# Alpha / PickAt aus dem HMI

Die laufende Anwendung verwendet ADS `192.168.250.30.1.1:851` und den virtuellen
UR-Controller `192.168.250.200`. `ROBITF_Library/Simulation/UR_RoboDK/sim.py`
läuft mit `config.yaml`: Standardausgang 0, TRUE = Greifen, ADS-Rückmeldungen
für Greifer und Objekt aus RoboDK.

Vorbereitung nach PLC-Neustart, aus dem Application-Verzeichnis:

```powershell
python tools/Prepare-PickAt.py
```

Danach im HMI **Execution → PickAt → Execute**. Alternativ startet
`python tools/Prepare-PickAt.py --start` denselben HMI-ADS-Ausführungskanal.
Der Test über ADS ersetzt keine Prüfung des tatsächlichen HMI-Buttons.

Relevante XAE-Online-Symbole:

| Symbol | Erwartung |
| --- | --- |
| `GVL_SETTINGS.SET_PICK.bHmiControlEnabled` | TRUE (manuelle HMI-Freigabe) |
| `MAIN.PICK.HMI_COMPONENT_S.bControlEnabled` | TRUE |
| `GVL_RUNTIME.HMI_RUNTIME_S.bPickPermitted` | TRUE |
| `MAIN.PICK.HMI_EXECUTABLE_V2_S.bCanExecute` | TRUE |
| `GVL_SETTINGS.PICK_PARAM.sTargetPoint` | PICK (vorhandener BRF-Punkt) |
| `MAIN.PICK.HMI_EXECUTABLE_V2_C` | nRequestId > S.nRequestIdFloor, nComponentId=300, nExecutionId=0, bExecute zuletzt schreiben |

Beim ersten Start fehlte trotz frischer Bewegungsdaten ein bestätigter Stillstand.
Das Vorbereitungsskript fordert ihn über
`MAIN.UR_ALPHA.UR_COMM.HMI_UNITCOMMUNICATION_C.bStopMotion` an.
Sicherheitsfreigaben und Objektnachweise werden nicht vom Skript gesetzt.

Live-Test: PickAt wurde angenommen (EXECUTING=20). RoboDK führte MoveJ zur
Annäherung, MoveL zum Ziel und SetDO(0, TRUE) aus. Am Ziel fand RoboDK kein
`Part_`-Objekt innerhalb von 20 mm. Der Lauf endete deshalb mit FAILED=120,
`PickAt: step timeout`, Code 31096. Die Objektprüfung bleibt aktiv.
Für einen erfolgreichen Pick muss ein passendes Werkstück am Ziel liegen.
Anschließend waren bPickPermitted und bCanExecute wieder TRUE.

Simulatorprotokoll: `../ROBITF_Library/Simulation/UR_RoboDK/pick-sim.stderr.log`.
Die Änderungen an Simulator und Feedback-Brücke wurden mit neun gezielten
Regressionstests geprüft.
