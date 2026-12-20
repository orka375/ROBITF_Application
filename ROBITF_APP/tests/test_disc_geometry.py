"""Offline numeric regression checks evaluated from the PLC's geometry expressions."""
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'ROBITF_APP/RUNTIME'


def source(relative):
    return (ROOT / relative).read_text(encoding='utf-8-sig')


def height(colour):
    code = source('POUs/F_App_DiscHeightMm.TcPOU')
    match = re.search(r'E_App_DiscType\.' + colour + r': F_App_DiscHeightMm := ([\d.]+);', code)
    return float(match[1]) if match else float(re.search(r'ELSE F_App_DiscHeightMm := ([\d.]+);', code)[1])


class DiscGeometryTests(unittest.TestCase):
    def test_physical_heights_and_unsupported_type(self):
        self.assertEqual(height('YELLOW'), 9.5)
        self.assertEqual(height('BLUE'), 6.5)
        self.assertEqual(height('UNKNOWN'), 0.0)

    def test_fixed_station_offsets_from_plc_expressions(self):
        for name, skill in [('LoadDelta', 'pC_Drop'), ('HandoverDeltaToAlpha', 'pA_Pick'), ('AlphaPalletize', 'pA_Drop')]:
            code = source('POUs/Procedures/FB_P_' + name + '.TcPOU')
            parameters = source('DUTs/ST_P_' + name + '.TcDUT')
            taught = float(re.search(r'fTaughtDiscHeightMm\s*:\s*LREAL\s*:=\s*([\d.]+)', parameters)[1])
            self.assertEqual(taught, 6.5)
            expr = re.search(re.escape('_bindings.'+skill+'^.Param.stOffset.z')+r'\s*:=\s*([^;]+);', code)[1]
            for colour, expected in [('YELLOW', 3.0), ('BLUE', 0.0)]:
                numeric = expr.replace('F_App_DiscHeightMm(_param.eDiscType)', str(height(colour))).replace('_param.fTaughtDiscHeightMm', str(taught))
                self.assertRegex(numeric, r'^[\d.\s+\-*/()]+$')
                self.assertEqual(eval(numeric, {'__builtins__': {}}, {}), expected)
            self.assertIn('_bindings.'+skill+'^.Param.stOffset := zero;', code)
            self.assertIn('F_App_DiscHeightMm(Param.eDiscType) > 0.0', code)

    def test_stack_pick_sequence_and_absolute_target_reconstruction(self):
        process = source('POUs/Processes/FB_Process_Demo.TcPOU')
        fetch = source('POUs/Procedures/FB_P_CharlieFetchDisc.TcPOU')
        expr = re.search(r'fNextPickZMm := ([^;]+);', process)[1]
        offset_expr = re.search(r'Param.stOffset.z := ([^;]+);', fetch)[1]
        self.assertIn('_discHeightMm := F_App_DiscHeightMm(ActiveRecipe.sType);', process)
        for colour, expected in [('YELLOW', [100, 90.5, 81, 71.5, 62]), ('BLUE', [100, 93.5, 87, 80.5, 74])]:
            targets = []
            for removed in range(5):
                numeric = expr.replace('UINT_TO_LREAL(nPicksDone)', str(removed)).replace('_discHeightMm', str(height(colour))).replace('fDepotZMm', '100.0')
                z = eval(numeric, {'__builtins__': {}}, {})
                targets.append(z)
                # Arbitrary taught PICK Z: reconstruction must reach the measured/predicted top.
                offset = eval(offset_expr.replace('_pickZ', str(z)).replace('target.pose.z', '37.25'), {'__builtins__': {}}, {})
                self.assertEqual(37.25 + offset, z)
            self.assertEqual(targets, expected)
        self.assertLess(process.index('nPicksDone := nPicksDone + 1;'), process.index('fNextPickZMm := '))

    def test_recipe_snapshot_drives_every_procedure(self):
        code = source('POUs/Processes/FB_Process_Demo.TcPOU')
        for child in ['FetchDisc', 'LoadDelta', 'Handover', 'AlphaPalletize']:
            self.assertIn(child+'.Param.eDiscType := ActiveRecipe.sType;', code)
            self.assertNotIn(child+'.Param.eDiscType := Param.sType;', code)
        for child in ['LoadDelta', 'HandoverDeltaToAlpha', 'AlphaPalletize']:
            code = source('POUs/Procedures/FB_P_'+child+'.TcPOU')
            self.assertIn('_param := Param;', code)
        self.assertNotIn('fBlueOffsetZ', source('DUTs/ST_P_LoadDelta.TcDUT'))

    def test_xml_and_project_registration(self):
        namespace = {'m':'http://schemas.microsoft.com/developer/msbuild/2003'}
        project = ET.parse(ROOT / 'RUNTIME.plcproj')
        includes = [node.get('Include') for node in project.findall('.//m:Compile', namespace)]
        self.assertEqual(includes.count('POUs\\F_App_DiscHeightMm.TcPOU'), 1)
        for relative in includes:
            ET.parse(ROOT / relative.replace('\\','/'))


if __name__ == '__main__':
    unittest.main()
