"""Draw dimensioned disc / offset figures from the actual PLC thickness table.

Python writes SVG and drawing primitives. render-disc-geometry.ps1 exports the
same primitives to PNG through System.Drawing; no PLC connection is made.
"""
import html
import json
import re
from pathlib import Path

APP = Path(__file__).resolve().parents[1]
OUT = APP.parent / 'DOCUMENTATION/figures/disc-geometry'
OUT.mkdir(parents=True, exist_ok=True)
source = (APP / 'ROBITF_APP/RUNTIME/POUs/F_App_DiscHeightMm.TcPOU').read_text(encoding='utf-8')
heights = {name: float(re.search(r'E_App_DiscType\.' + name + r': F_App_DiscHeightMm := ([\d.]+)', source)[1]) for name in ('YELLOW', 'BLUE')}
W, H = 1500, 900
INK, MUTED, GRID = '#173047', '#526779', '#dbe4eb'
YELLOW, BLUE = '#efc84a', '#438fd0'
shapes = []


def rect(x, y, w, h, fill, stroke=None):
    shapes.append(dict(kind='rect', x=x, y=y, w=w, h=h, fill=fill, stroke=stroke))


def line(x1, y1, x2, y2, color=INK, width=2, dash=False):
    shapes.append(dict(kind='line', x1=x1, y1=y1, x2=x2, y2=y2, color=color, width=width, dash=dash))


def text(x, y, value, size=22, color=INK, bold=False):
    shapes.append(dict(kind='text', x=x, y=y, text=value, size=size, color=color, bold=bold))


def arrow(x1, y1, x2, y2, color=INK):
    line(x1, y1, x2, y2, color, 3)
    # Axis-aligned arrowheads keep dimensions legible in both renderers.
    if x1 == x2:
        d = 1 if y2 > y1 else -1
        line(x2, y2, x2-7, y2-12*d, color, 3)
        line(x2, y2, x2+7, y2-12*d, color, 3)
    else:
        d = 1 if x2 > x1 else -1
        line(x2, y2, x2-12*d, y2-7, color, 3)
        line(x2, y2, x2-12*d, y2+7, color, 3)


def base(title, subtitle):
    shapes.clear()
    rect(0, 0, W, H, '#f4f7fa')
    text(55, 30, title, 35, bold=True)
    text(55, 83, subtitle, 21, MUTED)


def save(name):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    for s in shapes:
        if s['kind'] == 'rect':
            parts.append(f'<rect x="{s["x"]}" y="{s["y"]}" width="{s["w"]}" height="{s["h"]}" fill="{s["fill"]}" stroke="{s["stroke"] or "none"}"/>')
        elif s['kind'] == 'line':
            dash = ' stroke-dasharray="8 6"' if s['dash'] else ''
            parts.append(f'<line x1="{s["x1"]}" y1="{s["y1"]}" x2="{s["x2"]}" y2="{s["y2"]}" stroke="{s["color"]}" stroke-width="{s["width"]}"{dash}/>')
        else:
            parts.append(f'<text x="{s["x"]}" y="{s["y"]}" dominant-baseline="text-before-edge" font-family="Arial,sans-serif" font-size="{s["size"]}" font-weight="{700 if s["bold"] else 400}" fill="{s["color"]}">{html.escape(s["text"])}</text>')
    parts.append('</svg>')
    (OUT / (name+'.svg')).write_text('\n'.join(parts), encoding='utf-8')
    (OUT / (name+'.json')).write_text(json.dumps(dict(width=W, height=H, shapes=shapes), indent=2), encoding='utf-8')


blue, yellow = heights['BLUE'], heights['YELLOW']
offset = yellow-blue
base('Disc height and fixed-station corrections', 'Confirmed reference: DROP, PICK_DELTA and pallet targets were taught at the top of a BLUE disc.')
rect(45, 130, 1410, 410, '#ffffff', GRID)
scale, support = 23, 430
for x, h, color, name in [(280, blue, BLUE, 'BLUE'), (840, yellow, YELLOW, 'YELLOW')]:
    top = support-h*scale
    rect(x, top, 230, h*scale, color, INK)
    text(x, 165, f'{name}   {h:.1f} mm', 27, bold=True)
    line(x-25, support, x+260, support, INK, 4)
    line(x+260, top, x+315, top, MUTED)
    line(x+260, support, x+315, support, MUTED)
    arrow(x+295, support, x+295, top, MUTED)
    text(x+320, (support+top)/2-13, f'{h:.1f} mm', 22)
blue_top = support-blue*scale
line(100, blue_top, 1360, blue_top, BLUE, 2, True)
text(85, 465, 'Same local support surface at each station', 22, MUTED)
text(85, blue_top+12, 'Taught TCP Z', 21, BLUE, True)
arrow(800, blue_top, 800, support-yellow*scale)
text(650, 220, f'+{offset:.1f} mm', 26, bold=True)
arrow(128, 235, 128, 165)
text(85, 195, '+Z', 22, bold=True)
text(65, 567, f'Offset Z = actual disc height - taught disc height = h - {blue:.1f} mm', 29, bold=True)
text(65, 614, f'YELLOW: {yellow:.1f} - {blue:.1f} = +{offset:.1f} mm       BLUE: {blue:.1f} - {blue:.1f} = 0.0 mm', 25)
for x, title, point, action in [
    (55, '1  Charlie -> Delta', 'DROP', 'DropAt offset Z'),
    (535, '2  Alpha <- Delta', 'PICK_DELTA', 'PickAt offset Z'),
    (1015, '3  Alpha -> pallet', 'Reserved pallet target', 'DropAt offset Z')]:
    rect(x, 685, 430, 144, '#ffffff', GRID)
    text(x+18, 700, title, 25, bold=True)
    text(x+18, 741, point, 21, MUTED)
    text(x+18, 781, action+': Y +3 / B 0 mm', 21)
text(55, 853, 'Offsets are added in robot base-frame Z. X/Y, orientation, taught points and approach distances stay as configured.', 20, MUTED)
save('station-pick-drop-offsets')

base('Depot picks: lower the target after each removed disc', 'The first pick uses the measured stack top. Thickness changes subsequent stack predictions, not the first measurement.')
rect(45, 130, 920, 600, '#ffffff', GRID)
x0, y0, sx, sy = 145, 230, 180, 10
for z in range(0, -41, -10):
    y = y0-z*sy
    line(x0, y, x0+4*sx, y, GRID, 1)
    text(67, y-14, f'{z} mm', 19, MUTED)
for i in range(5):
    x = x0+i*sx
    text(x-20, 665, str(i+1), 24, bold=True)
    text(x-30, 700, f'n = {i}', 18, MUTED)
text(290, 154, 'Pick Z relative to the first measured top', 24, bold=True)
line(x0, y0, x0, 645, MUTED)
text(360, 757, 'Commanded pick number', 23, MUTED)
for h, color, name, label_y in [(yellow, '#ad8500', 'YELLOW', 190), (blue, BLUE, 'BLUE', 230)]:
    points = [(x0+i*sx, y0+i*h*sy) for i in range(5)]
    for a,b in zip(points, points[1:]):line(*a,*b,color,4)
    for x,y in points:rect(x-5,y-5,10,10,color)
    text(1005, label_y, f'{name}: step -{h:.1f} mm', 25, color, True)
text(1005, 305, 'Pick      YELLOW      BLUE', 22, bold=True)
for i in range(5):
    text(1005, 350+i*43, f'{i+1}             {-i*yellow:.1f}            {-i*blue:.1f} mm', 22)
text(1005, 610, 'n = successful picks already removed', 20, MUTED)
text(1005, 645, 'First pick: n = 0, no height correction', 20, MUTED)
text(55, 808, 'Pick Z = measured first top Z - n * h     |     PickAt offset Z = Pick Z - taught PICK_LEFT / PICK_RIGHT Z', 24, bold=True)
text(55, 853, 'All plotted heights are relative examples. Each new accepted order remeasures its depot top; no extra +3 mm is added.', 20, MUTED)
save('depot-pick-height-sequence')
print(OUT)
