# Disc heights and pick/drop compensation

YELLOW discs are **9.5 mm** thick; BLUE discs are **6.5 mm** thick. The confirmed
teaching reference for `DROP`, `PICK_DELTA` and the pallet targets is the top of a
BLUE disc. The single thickness lookup is `F_App_DiscHeightMm` in the PLC project.
Unsupported disc types return zero and are rejected during procedure validation.

## Fixed stations

![Disc dimensions and pick/drop offsets](../figures/disc-geometry/station-pick-drop-offsets.png)

The target correction is added in robot base-frame Z:

`offset Z = actual disc height - taught disc height`

| Move | YELLOW | BLUE |
|---|---:|---:|
| Charlie drops onto Delta (`DROP`) | +3.0 mm | 0.0 mm |
| Alpha picks from Delta (`PICK_DELTA`) | +3.0 mm | 0.0 mm |
| Alpha drops onto its reserved pallet target | +3.0 mm | 0.0 mm |

The corresponding procedure parameters contain `fTaughtDiscHeightMm := 6.5`.
The active recipe's disc type is forwarded to each procedure before starting it;
each procedure snapshots its parameters on admission. X/Y, rotation and approach
distances retain their configured values. The reserved pallet target itself is
not changed, so pallet coordinates and committed placement accounting are intact.

`ST_P_LoadDelta.fYellowOffsetZ` and `fBlueOffsetZ` are replaced by the taught
reference height. Their old defaults (0 and +5 mm) are no longer used. Rebuild
the PLC and refresh saved HMI mappings after the DUT changes. Existing custom
procedure parameter data using those removed members needs migration to the
new reference-height field; the supplied configuration uses the confirmed BLUE
reference at all three stations.

## Depot stack

![Depot pick sequence for both disc heights](../figures/disc-geometry/depot-pick-height-sequence.png)

The first pick uses the measured stack top. After `n` successful picks:

`next pick Z = first measured top Z - n * disc height`

`PickAt offset Z = predicted pick Z - taught PICK_LEFT / PICK_RIGHT Z`

For an example first top at 100 mm, five commanded picks are:

| Pick | YELLOW Z (mm) | BLUE Z (mm) |
|---|---:|---:|
| 1 | 100.0 | 100.0 |
| 2 | 90.5 | 93.5 |
| 3 | 81.0 | 87.0 |
| 4 | 71.5 | 80.5 |
| 5 | 62.0 | 74.0 |

There is no additional +3 mm correction at the depot: its measured/predicted top
already determines absolute Z. The process increments the removal count only
after FetchDisc succeeds. A new accepted order clears the depot-height validity
and measures the first top again.

## Reproduction and verification

Run `python ROBITF_APP/tests/test_disc_geometry.py` from `ROBITF_Application` for
offline numeric and source-integration regression checks. The tests evaluate the
PLC's arithmetic expressions and check parameter propagation and XML registration;
they do not replace a PLC compilation or a physical motion test.

Run `python ROBITF_APP/tools/generate-disc-geometry.py`, then
`ROBITF_APP/tools/render-disc-geometry.ps1` for the graphics. Both PNG figures and
scalable SVG copies are provided. The generator reads the physical heights from
the PLC lookup rather than maintaining a separate thickness table.

Validation for this change: the offline TwinCAT project build in
`Release|TwinCAT OS (x64)` completed with zero failed projects and no reported
diagnostics. The regenerated TMC contains the new geometry members in all three
procedure parameter types. All five geometry regression checks pass, and the HMI
mapping check validates 439 mappings and 119 reachable ADS type definitions.
No PLC download, activation or physical motion test was performed.
