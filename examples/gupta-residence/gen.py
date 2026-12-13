import json
from furniture import code

EXT, INT = 0.23, 0.115
WALL_IN = '#f3efe8'
WALL_OUT = '#d8cfc0'

def mk(ox, oy, s, zoff):
    def X(px): return round((px - ox) * s, 3)
    def Z(py): return round((py - oy) * s + zoff, 3)
    return X, Z

class Level:
    def __init__(self, name, elev, X, Z, wall_h):
        self.X, self.Z, self.h = X, Z, wall_h
        self.d = dict(name=name, elevation=elev, walls=[], rooms=[], slabs=[], stairs=[], items=[], lights=[], voids=[])
        self.prefix = name.split()[0].lower().replace('.', '')
        self.n = 0

    def wall(self, x1, y1, x2, y2, t=INT, openings=(), h=None, ext=False):
        X, Z = self.X, self.Z
        self.n += 1
        s, e = [X(x1), Z(y1)], [X(x2), Z(y2)]
        horiz = abs(y2 - y1) < abs(x2 - x1)
        ops = []
        for o in openings:
            kind, c, w, hh = o[:4]
            extra = o[4] if len(o) > 4 else {}
            along = abs((X(c) - s[0]) if horiz else (Z(c) - s[1]))
            op = dict(kind=kind, along=round(along, 3), width=w, height=hh)
            if kind == 'door':
                op.setdefault('type', 'hinged'); op['style'] = 'modern'; op['color'] = '#6b4a32'
            if kind == 'window':
                op['type'] = 'sliding'; op['sill'] = 0.9; op['frameColor'] = '#2b2b2b'
            op.update(extra)
            ops.append(op)
        w = dict(id=f'{self.prefix}_w{self.n}', start=s, end=e, height=h or self.h, thickness=t,
                 openings=ops, skirting=dict(height=0.1, color='#e2dccf'))
        if ext:
            w['colorInside'] = WALL_IN; w['colorOutside'] = WALL_OUT
        else:
            w['color'] = WALL_IN
        self.d['walls'].append(w)

    def room(self, name, px, py, floor):
        self.d['rooms'].append(dict(name=name, seed=[self.X(px), self.Z(py)], floor=floor))
        self.d['lights'].append(dict(position=[self.X(px), self.h - 0.05, self.Z(py)], color='#fff1dd', intensity=0.9))

    def item(self, kind, name, cat, px, py, rot=0, mount='floor', y=0, **params):
        self.n += 1
        self.d['items'].append(dict(id=f'{self.prefix}_i{self.n}', name=name, category=cat,
                                    position=[self.X(px), y, self.Z(py)], rotation=rot,
                                    code=code(kind, mount, **params)))

    def stair(self, px, py, rot=0, **kw):
        self.d['stairs'].append(dict(start=[self.X(px), self.Z(py)], rotation=rot, **kw))


MARBLE = 'library:flooring-statuarettowhite'
WOOD = 'library:wood-floorplank1'
TILE = 'library:flooring-lightceramic24'
CONC = 'library:concrete-polished'

def main_stair(L, px, py):
    L.stair(px, py, 0, width=0.95, layout='u', turn='right', length=2.9, railingStyle='metal',
            color='#d9d2c5', treads='#7a5538', railingColor='#2b2b2b', name='Main stair')

# ---------------- STILT ----------------
X, Z = mk(145, 220, 0.01247, 0)
st = Level('Stilt', 0, X, Z, 2.75)
st.wall(150, 226, 800, 226, EXT, [('door', 530, 0.95, 2.1), ('window', 312, 1.8, 0.6, dict(sill=1.6)), ('window', 744, 0.5, 0.5, dict(sill=1.8))], ext=True)
st.wall(150, 226, 150, 1176, EXT, ext=True)
st.wall(800, 226, 800, 1176, EXT, ext=True)
st.wall(150, 1176, 800, 1176, EXT, [('door', 355, 4.6, 2.3, dict(type='garage-sectional', style='panel', color='#3a3a3a')), ('door', 605, 1.1, 2.1, dict(color='#3a3a3a'))], ext=True)
st.wall(635, 226, 635, 365, INT, [('door', 325, 0.7, 2.0)])
st.wall(635, 365, 800, 365)
st.wall(640, 505, 800, 505, EXT)
st.wall(640, 505, 640, 925, EXT, [('door', 682, 0.9, 2.1)])
st.wall(640, 630, 800, 630, EXT, [('passage', 720, 0.9, 2.1)])
st.wall(640, 925, 800, 925, EXT)
st.room('Parking', 390, 700, CONC)
st.room('Stilt toilet', 710, 300, TILE)
st.room('Lift', 720, 570, CONC)
st.room('Stair lobby', 720, 800, MARBLE)
for (cx, cy, col) in [(280, 470, '#2e3b4e'), (485, 470, '#e8e8e6'), (280, 900, '#7b1f22'), (485, 900, '#3d3f42')]:
    st.item('car', 'Car', 'vehicle', cx, cy, 0, color=col)
st.item('wc', 'WC', 'toilet', 745, 262, 0)
st.item('vanity', 'Wash basin', 'sink', 775, 330, 270, w=0.6)
st.item('panel', 'Main electric panel', 'equipment', 790, 1050, 270, w=0.8)
st.item('plant', 'Plant', 'plant', 180, 260, 0, h=1.3)
st.item('plant', 'Plant', 'plant', 430, 262, 0, h=1.0)
main_stair(st, 760, 718)

# ---------------- U.G. & FIRST (same plan) ----------------
def ug_first(name, elev, accent):
    X, Z = mk(1012, 108, 0.01191, -1.22)
    L = Level(name, elev, X, Z, 2.85)
    L.wall(1018, 114, 1697, 114, EXT, [('window', 1075, 1.1, 1.2), ('window', 1235, 0.6, 0.5, dict(sill=1.7, type='awning')), ('window', 1440, 0.7, 1.2), ('window', 1570, 0.6, 0.5, dict(sill=1.7, type='awning'))], ext=True)
    L.wall(1018, 114, 1018, 1319, EXT, ext=True)
    L.wall(1697, 114, 1697, 1319, EXT, ext=True)
    L.wall(1018, 1319, 1435, 1319, EXT, [('window', 1080, 0.6, 1.2), ('window', 1290, 1.8, 1.4, dict(sill=0.75))], ext=True)
    L.wall(1435, 1319, 1697, 1319, 0.15, h=1.0, ext=True)
    L.wall(1018, 243, 1697, 243, EXT, [('door', 1080, 0.8, 2.1, dict(style='glass')), ('door', 1183, 0.75, 2.1), ('passage', 1385, 0.75, 2.1), ('door', 1590, 0.75, 2.1)])
    L.wall(1135, 114, 1135, 243)
    L.wall(1347, 114, 1347, 243)
    L.wall(1480, 114, 1480, 243)
    L.wall(1347, 243, 1347, 558)
    L.wall(1018, 558, 1347, 558, INT, [('door', 1292, 0.85, 2.1)])
    L.wall(1347, 558, 1455, 558, INT, [('door', 1401, 0.85, 2.1)])
    L.wall(1455, 510, 1455, 558)
    L.wall(1455, 510, 1697, 510, EXT)
    L.wall(1530, 510, 1530, 950, EXT, [('door', 688, 1.0, 2.1, dict(style='craftsman', color='#4a3020'))])
    L.wall(1530, 640, 1697, 640, EXT, [('passage', 1615, 0.9, 2.1)])
    L.wall(1530, 950, 1697, 950, EXT)
    L.wall(1018, 915, 1435, 915, INT, [('door', 1095, 0.75, 2.1), ('door', 1375, 0.85, 2.1)])
    L.wall(1435, 915, 1435, 1319, INT, [('door', 1265, 0.9, 2.1, dict(type='french', style='glass'))])
    L.wall(1435, 1215, 1697, 1215, EXT, [('window', 1560, 1.2, 1.1, dict(sill=1.05))], ext=True)
    L.wall(1145, 915, 1145, 1319, INT, [('passage', 1282, 0.7, 2.1)])
    L.wall(1018, 1160, 1145, 1160)
    for nm, x, y, f in [('Balcony & washing', 1075, 180, TILE), ('Toilet 1', 1240, 180, TILE), ('Dressing 1', 1410, 180, WOOD),
                        ('Toilet 2', 1590, 180, TILE), ('Bedroom 1', 1180, 400, WOOD), ('Bedroom 2', 1520, 380, WOOD),
                        ('Lobby, dining & kitchen', 1270, 740, MARBLE), ('Lift', 1610, 575, CONC), ('Lift lobby & stair', 1610, 800, MARBLE),
                        ('Toilet 3', 1080, 1040, TILE), ('Dressing 3', 1080, 1240, WOOD), ('Bedroom 3', 1290, 1100, WOOD),
                        ('Balcony', 1570, 1270, TILE)]:
        L.room(nm, x, y, f)
    # Bedroom 1
    L.item('bed', 'Queen bed', 'bed', 1110, 420, 90, w=1.5, l=2.0, accent=accent)
    L.item('nightstand', 'Bedside table', 'nightstand', 1043, 321, 90)
    L.item('nightstand', 'Bedside table', 'nightstand', 1043, 520, 90)
    L.item('wardrobe', 'Wardrobe', 'wardrobe', 1318, 400, 270, w=2.0)
    L.item('rug', 'Rug', 'rug', 1200, 400, 0, w=1.6, d=2.4)
    # Bedroom 2
    L.item('bed', 'Queen bed', 'bed', 1605, 380, 270, w=1.6, l=2.0, accent=accent)
    L.item('nightstand', 'Bedside table', 'nightstand', 1672, 280, 270)
    L.item('nightstand', 'Bedside table', 'nightstand', 1672, 482, 270)
    L.item('wardrobe', 'Wardrobe', 'wardrobe', 1376, 380, 90, w=1.8)
    # Lobby & dining
    L.item('sofa', 'Sofa', 'sofa', 1063, 700, 90, w=2.4, d=0.9, accent=accent)
    L.item('armchair', 'Armchair', 'chair', 1175, 610, 180)
    L.item('coffee', 'Coffee table', 'table', 1165, 735, 90, w=1.1, d=0.6)
    L.item('rug', 'Rug', 'rug', 1150, 720, 90, w=2.2, d=1.7)
    L.item('tvunit', 'TV unit', 'tv', 1240, 900, 180, w=1.8)
    L.item('dining', 'Dining table for 6', 'table', 1362, 735, 90, w=1.8, d=0.9)
    L.item('pendant', 'Dining pendants', 'light', 1362, 735, 90, mount='ceiling', n=3)
    L.item('mandir', 'Mandir', 'decor', 1492, 530, 0)
    L.item('plant', 'Plant', 'plant', 1495, 880, 0, h=1.4)
    # Kitchen
    L.item('kitchen', 'Sink counter', 'kitchen', 1670, 1085, 270, w=2.1, sink=0.2)
    L.item('kitchen', 'Hob counter', 'kitchen', 1545, 1189, 180, w=1.9, hob=0.0)
    L.item('fridge', 'Refrigerator', 'fridge', 1585, 980, 0)
    L.item('tall', 'Tall unit', 'kitchen', 1460, 1060, 90, w=1.2)
    # Toilets
    for vx, wx, sx in [(1165, 1230, 1300), (1510, 1570, 1640)]:
        L.item('vanity', 'Vanity', 'sink', vx, 128, 0, w=0.6)
        L.item('wc', 'WC', 'toilet', wx, 140, 0)
        L.item('shower', 'Shower', 'shower', sx + 8, 168, 0, w=0.8, d=0.9)
    L.item('vanity', 'Vanity', 'sink', 1040, 988, 90, w=0.6)
    L.item('wc', 'WC', 'toilet', 1040, 1040, 90)
    L.item('shower', 'Shower', 'shower', 1090, 1115, 0, w=1.2, d=0.7)
    L.item('wardrobe', 'Dressing wardrobe', 'wardrobe', 1455, 178, 270, w=1.0)
    L.item('wardrobe', 'Dressing wardrobe', 'wardrobe', 1040, 1240, 90, w=1.6)
    L.item('washer', 'Washing machine', 'appliance', 1045, 145, 90)
    # Bedroom 3
    L.item('bed', 'Queen bed', 'bed', 1240, 1110, 90, w=1.6, l=2.0, accent=accent)
    L.item('nightstand', 'Bedside table', 'nightstand', 1170, 1005, 90)
    L.item('nightstand', 'Bedside table', 'nightstand', 1170, 1215, 90)
    L.item('wardrobe', 'Wardrobe', 'wardrobe', 1408, 1110, 270, w=1.6)
    L.item('armchair', 'Lounge chair', 'chair', 1260, 1275, 160, color='#c2b59b')
    L.item('plant', 'Plant', 'plant', 1675, 1290, 0, h=1.0)
    main_stair(L, 1655, 733)
    return L

ug = ug_first('U.G. floor', 2.9, '#8a6f5a')
first = ug_first('First floor', 5.95, '#56707f')

# ---------------- SECOND ----------------
X, Z = mk(131, 103, 0.01203, -1.22)
sec = Level('Second floor', 9.0, X, Z, 2.85)
L = sec
L.wall(137, 109, 809, 109, EXT, [('window', 325, 2.4, 1.6, dict(sill=0.6)), ('window', 725, 0.6, 0.5, dict(sill=1.7, type='awning'))], ext=True)
L.wall(137, 109, 137, 1299, EXT, ext=True)
L.wall(809, 109, 809, 1299, EXT, ext=True)
L.wall(137, 1299, 545, 1299, 0.15, h=1.0, ext=True)
L.wall(545, 1299, 809, 1299, EXT, [('window', 620, 0.5, 0.6, dict(sill=1.5)), ('window', 735, 0.5, 0.6, dict(sill=1.5))], ext=True)
L.wall(512, 109, 512, 553, INT, [('passage', 175, 0.8, 2.1)])
L.wall(645, 109, 645, 495, INT, [('door', 200, 0.75, 2.1), ('passage', 390, 0.8, 2.1)])
L.wall(645, 285, 809, 285)
L.wall(512, 425, 645, 425)
L.wall(137, 553, 645, 553, INT, [('door', 460, 0.85, 2.1), ('door', 578, 0.7, 2.1)])
L.wall(645, 495, 809, 495, EXT)
L.wall(645, 495, 645, 940, EXT, [('door', 680, 1.0, 2.1, dict(style='craftsman', color='#4a3020'))])
L.wall(645, 630, 809, 630, EXT, [('passage', 725, 0.9, 2.1)])
L.wall(645, 940, 809, 940, EXT)
L.wall(545, 900, 545, 1299, 0.1)
L.wall(137, 1195, 545, 1195, EXT, [('door', 440, 1.8, 2.2, dict(type='sliding', style='glass', color='#2b2b2b'))], ext=True)
for nm, x, y, f in [('Master bedroom', 320, 330, WOOD), ('Dressing', 580, 250, WOOD), ('Master toilet', 725, 200, TILE),
                    ('Walk-in wardrobe', 725, 390, WOOD), ('Powder toilet', 575, 490, TILE), ('Lift', 725, 565, CONC),
                    ('Lift lobby & stair', 725, 800, MARBLE), ('Living, dining & kitchen', 390, 900, MARBLE),
                    ('Balcony', 340, 1250, TILE)]:
    L.room(nm, x, y, f)
L.item('bed', 'King bed', 'bed', 255, 372, 90, w=1.9, l=2.1, accent='#6d5a7a')
L.item('nightstand', 'Bedside table', 'nightstand', 158, 262, 90)
L.item('nightstand', 'Bedside table', 'nightstand', 158, 482, 90)
L.item('sofa', 'Bedroom sofa', 'sofa', 320, 145, 0, w=1.9, d=0.85, color='#d8cbb8', accent='#6d5a7a')
L.item('tvunit', 'TV unit', 'tv', 488, 410, 270, w=1.5)
L.item('rug', 'Rug', 'rug', 330, 372, 90, w=2.0, d=2.6)
L.item('wardrobe', 'Dressing wardrobe', 'wardrobe', 530, 330, 90, w=1.3)
L.item('vanity', 'Dressing vanity', 'sink', 578, 135, 0, w=0.9)
L.item('wc', 'WC', 'toilet', 785, 235, 270)
L.item('shower', 'Shower', 'shower', 760, 150, 0, w=0.8, d=0.8)
L.item('wardrobe', 'Walk-in wardrobe', 'wardrobe', 727, 305, 0, w=1.8)
L.item('wardrobe', 'Walk-in wardrobe', 'wardrobe', 727, 478, 180, w=1.8)
L.item('vanity', 'Vanity', 'sink', 545, 445, 0, w=0.5)
L.item('wc', 'WC', 'toilet', 612, 460, 0)
L.item('dining', 'Dining table for 8', 'table', 330, 722, 0, w=1.9, d=0.95, ends=True)
L.item('pendant', 'Dining chandelier', 'light', 330, 722, 0, mount='ceiling', n=4)
L.item('mandir', 'Mandir', 'decor', 160, 830, 90)
L.item('sofa', 'Sofa', 'sofa', 172, 1030, 90, w=2.4, d=0.95, color='#c7bba8', accent='#9a5b3c')
L.item('sofa', 'Sofa', 'sofa', 292, 1160, 180, w=1.8, d=0.9, color='#c7bba8', accent='#9a5b3c')
L.item('coffee', 'Coffee table', 'table', 325, 1010, 90, w=1.2, d=0.7)
L.item('rug', 'Rug', 'rug', 330, 1030, 90, w=2.6, d=2.0, color='#8d7a64')
L.item('tvunit', 'TV unit', 'tv', 528, 1030, 270, w=2.0)
L.item('fridge', 'Refrigerator', 'fridge', 573, 1090, 90)
L.item('tall', 'Tall unit + microwave', 'kitchen', 690, 965, 0, w=1.0)
L.item('kitchen', 'Sink counter', 'kitchen', 783, 1100, 270, w=2.6, sink=0.3)
L.item('kitchen', 'Hob counter', 'kitchen', 680, 1274, 180, w=2.0, hob=0.0)
L.item('plant', 'Plant', 'plant', 165, 1270, 0, h=1.2)
L.item('armchair', 'Balcony chair', 'chair', 250, 1252, 180, color='#e0d6c4')
L.item('plant', 'Plant', 'plant', 610, 905, 0, h=1.5)
main_stair(L, 768, 723)
L.stair(175, 772, 180, width=0.8, layout='l', turn='right', lowerSteps=7, length=4.1, railingStyle='glass',
        color='#d9d2c5', treads='#7a5538', name='Duplex stair')

# ---------------- THIRD ----------------
X, Z = mk(1025, 105, 0.01198, -1.22)
th = Level('Third floor', 12.05, X, Z, 2.85)
L = th
L.wall(1031, 111, 1706, 111, EXT, [('window', 1085, 1.0, 1.2), ('window', 1245, 0.6, 0.5, dict(sill=1.7, type='awning')), ('window', 1447, 0.7, 1.2), ('window', 1582, 0.6, 0.5, dict(sill=1.7, type='awning'))], ext=True)
L.wall(1031, 111, 1031, 1304, EXT, ext=True)
L.wall(1706, 111, 1706, 1304, EXT, ext=True)
L.wall(1031, 1304, 1345, 1304, 0.15, h=1.0, ext=True)
L.wall(1345, 1304, 1706, 1304, EXT, [('window', 1525, 2.4, 1.6, dict(sill=0.6))], ext=True)
L.wall(1031, 240, 1706, 240, EXT, [('door', 1095, 0.8, 2.1, dict(style='glass')), ('door', 1195, 0.75, 2.1), ('passage', 1390, 0.75, 2.1), ('door', 1600, 0.75, 2.1)])
L.wall(1148, 111, 1148, 240)
L.wall(1360, 111, 1360, 240)
L.wall(1490, 111, 1490, 240)
L.wall(1418, 240, 1418, 555)
L.wall(1031, 555, 1418, 555, INT, [('door', 1370, 0.85, 2.1)])
L.wall(1418, 555, 1540, 555, INT, [('door', 1475, 0.85, 2.1)])
L.wall(1540, 505, 1706, 505, EXT)
L.wall(1540, 505, 1540, 945, EXT, [('door', 690, 1.0, 2.1, dict(style='craftsman', color='#4a3020'))])
L.wall(1540, 635, 1706, 635, EXT, [('passage', 1622, 0.9, 2.1)])
L.wall(1540, 945, 1706, 945, EXT)
L.wall(1031, 945, 1540, 945, INT, [('door', 1398, 0.85, 2.1)])
L.wall(1180, 945, 1180, 1210, INT, [('door', 1070, 0.7, 2.1)])
L.wall(1345, 945, 1345, 1304, INT, [('passage', 1150, 0.8, 2.1), ('door', 1257, 0.9, 2.1, dict(type='french', style='glass'))])
L.wall(1031, 1210, 1345, 1210, EXT, [('window', 1100, 0.6, 1.0, dict(sill=1.2)), ('window', 1260, 0.8, 1.2)], ext=True)
L.d['voids'].append(dict(name='Double-height dining', polygon=[[X(1110), Z(632)], [X(1305), Z(632)], [X(1305), Z(772)], [X(1110), Z(772)]],
                         railing=dict(height=1.05, color='#2b2b2b')))
for nm, x, y, f in [('Balcony & washing', 1090, 175, TILE), ('Toilet 1', 1250, 175, TILE), ('Dressing 1', 1425, 175, WOOD),
                    ('Toilet 2', 1600, 175, TILE), ('Bedroom 1', 1220, 400, WOOD), ('Bedroom 2', 1560, 380, WOOD),
                    ('Lift', 1622, 570, CONC), ('Lift lobby & stair', 1622, 800, MARBLE), ('Family lounge', 1400, 850, MARBLE),
                    ('Toilet 3', 1100, 1050, TILE), ('Dressing 3', 1260, 1080, WOOD), ('Bedroom 3', 1520, 1120, WOOD),
                    ('Balcony', 1190, 1257, TILE)]:
    L.room(nm, x, y, f)
L.item('bed', 'Queen bed', 'bed', 1123, 412, 90, w=1.5, l=2.0, accent='#7f8f6b')
L.item('nightstand', 'Bedside table', 'nightstand', 1052, 318, 90)
L.item('nightstand', 'Bedside table', 'nightstand', 1052, 508, 90)
L.item('wardrobe', 'Wardrobe', 'wardrobe', 1392, 395, 270, w=2.0)
L.item('armchair', 'Reading chair', 'chair', 1290, 290, 200)
L.item('bed', 'Queen bed', 'bed', 1618, 392, 270, w=1.5, l=2.0, accent='#7f8f6b')
L.item('nightstand', 'Bedside table', 'nightstand', 1688, 482, 270)
L.item('wardrobe', 'Wardrobe', 'wardrobe', 1445, 372, 90, w=1.6)
L.item('sofa', 'Sofa', 'sofa', 1503, 840, 270, w=2.2, d=0.9, color='#b8ad9c', accent='#7f8f6b')
L.item('coffee', 'Coffee table', 'table', 1430, 840, 90, w=1.0, d=0.55)
L.item('rug', 'Rug', 'rug', 1440, 840, 90, w=2.0, d=1.6)
L.item('kitchen', 'Open pantry', 'kitchen', 1110, 918, 180, w=1.4, sink=0.3)
L.item('vanity', 'Vanity', 'sink', 1100, 968, 0, w=0.6)
L.item('wc', 'WC', 'toilet', 1050, 1060, 90)
L.item('shower', 'Shower', 'shower', 1110, 1160, 0, w=1.1, d=0.7)
L.item('wardrobe', 'Dressing wardrobe', 'wardrobe', 1230, 1186, 180, w=1.2)
L.item('bed', 'Queen bed', 'bed', 1610, 1125, 270, w=1.6, l=2.0, accent='#9a5b3c')
L.item('nightstand', 'Bedside table', 'nightstand', 1682, 1025, 270)
L.item('nightstand', 'Bedside table', 'nightstand', 1682, 1225, 270)
L.item('wardrobe', 'Wardrobe', 'wardrobe', 1600, 975, 0, w=1.6)
L.item('desk', 'Study desk', 'desk', 1440, 1270, 180, w=1.2)
for vx, wx, sx in [(1180, 1250, 1320), (1520, 1580, 1650)]:
    L.item('vanity', 'Vanity', 'sink', vx, 126, 0, w=0.6)
    L.item('wc', 'WC', 'toilet', wx, 138, 0)
    L.item('shower', 'Shower', 'shower', sx + 5, 165, 0, w=0.8, d=0.9)
L.item('washer', 'Washing machine', 'appliance', 1055, 145, 90)
L.item('plant', 'Plant', 'plant', 1060, 1270, 0, h=1.2)

payload = dict(
    levels=[st.d, ug.d, first.d, sec.d, th.d],
    roof=dict(name='Terrace roof', segments=[dict(center=[4.115, 5.99], width=8.23, depth=14.4, roofType='flat')]),
    notes=['Built from the Gamut Designs layout sheets dated 06/07/2026. Storey heights are assumed (stilt 2.9 m, others 3.05 m floor to floor): the drawings give none.',
           'The second-to-third floor stair is modelled as an L stair in the lobby; the terrace stair above the third floor is left out.'])
json.dump(dict(payload=payload), open('author-payload.json', 'w'))
print('walls', sum(len(l['walls']) for l in payload['levels']), 'items', sum(len(l['items']) for l in payload['levels']))
