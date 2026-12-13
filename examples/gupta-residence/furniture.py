# Parametric three.js furniture modules for Pascal author_scene items.
# Every module: front faces +Z, bottom centre at origin, metres.
import json

PRELUDE = r"""
import * as THREE from 'three'
export const mount = '%MOUNT%'
const P = %PARAMS%
const mats = {}
function M(name, color, rough = 0.6, metal = 0, extra = {}) {
  if (!mats[name]) mats[name] = new THREE.MeshStandardMaterial({ name: 'slot_' + name, color, roughness: rough, metalness: metal, ...extra })
  return mats[name]
}
function box(g, w, h, d, x, y, z, m) { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y + h / 2, z); o.castShadow = true; o.receiveShadow = true; g.add(o); return o }
function rbox(g, w, h, d, r, x, y, z, m) { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d, 1, 1, 1), m); o.position.set(x, y + h / 2, z); o.castShadow = true; g.add(o); return o }
function cyl(g, rt, rb, h, x, y, z, m, seg = 24) { const o = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), m); o.position.set(x, y + h / 2, z); o.castShadow = true; g.add(o); return o }
function sph(g, r, x, y, z, m, sx = 1, sy = 1, sz = 1) { const o = new THREE.Mesh(new THREE.SphereGeometry(r, 20, 14), m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.castShadow = true; g.add(o); return o }
function part(g, id, type) { const p = new THREE.Group(); p.name = 'part:' + id; if (type) p.userData.type = type; g.add(p); return p }
export default function build() {
  const g = new THREE.Group()
%BODY%
  return g
}
"""

BODIES = {}

BODIES['bed'] = r"""
  const W = P.w, L = P.l
  const wood = M('wood', '#6b4a32', 0.55), fab = M('fabric', '#d9d2c5', 0.9), sheet = M('linen', '#f4f1ea', 0.95), accent = M('throw', P.accent || '#8a6f5a', 0.9)
  const frame = part(g, 'frame')
  box(frame, W + 0.1, 0.3, L + 0.05, 0, 0.05, 0, wood)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(frame, 0.06, 0.05, 0.06, sx * (W / 2), 0, sz * (L / 2 - 0.05), wood)
  const hb = part(g, 'headboard')
  box(hb, W + 0.3, 1.15, 0.1, 0, 0, -L / 2 - 0.02, fab)
  for (let i = 0; i < 4; i++) box(hb, (W + 0.2) / 4 - 0.03, 0.55, 0.06, -W / 2 - 0.1 + (i + 0.5) * (W + 0.2) / 4, 0.5, -L / 2 + 0.05, fab)
  const mat = part(g, 'mattress')
  box(mat, W, 0.24, L - 0.05, 0, 0.35, 0.02, sheet)
  box(mat, W + 0.04, 0.05, L * 0.55, 0, 0.59, L * 0.2, sheet)
  box(mat, W + 0.06, 0.03, 0.45, 0, 0.63, L * 0.3, accent)
  for (const sx of [-1, 1]) sph(mat, 0.2, sx * W / 4, 0.68, -L / 2 + 0.25, sheet, 1.6, 0.45, 0.75)
  sph(mat, 0.14, 0, 0.7, -L / 2 + 0.42, accent, 1.6, 0.6, 0.5)
"""

BODIES['nightstand'] = r"""
  const wood = M('wood', '#6b4a32', 0.55), brass = M('metal', '#b8945a', 0.3, 0.8), shade = M('shade', '#f3e9d6', 0.9, 0, { emissive: '#ffdca8', emissiveIntensity: 0.4 })
  box(g, 0.5, 0.5, 0.42, 0, 0.05, 0, wood)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.03, 0.05, 0.03, sx * 0.22, 0, sz * 0.18, brass)
  box(g, 0.12, 0.015, 0.01, 0, 0.33, 0.215, brass)
  const lamp = part(g, 'lamp', 'light')
  cyl(lamp, 0.06, 0.08, 0.22, 0, 0.55, 0, M('ceramic', '#e8e2d6', 0.4))
  cyl(lamp, 0.1, 0.15, 0.2, 0, 0.77, 0, shade)
  const l = new THREE.PointLight('#ffd9a0', 1.2, 4); l.name = 'light:bedside'; l.position.set(0, 0.85, 0); l.userData.glow = { size: 0.25, strength: 0.8 }; g.add(l)
"""

BODIES['wardrobe'] = r"""
  const W = P.w, H = 2.4, D = 0.6
  const body = M('carcass', P.color || '#e9e3d8', 0.5), door = M('doors', P.color || '#e9e3d8', 0.45), brass = M('metal', '#b8945a', 0.3, 0.8)
  box(g, W, H, D - 0.02, 0, 0, -0.01, body)
  const n = Math.max(2, Math.round(W / 0.5))
  const dw = W / n
  for (let i = 0; i < n; i++) {
    const p = part(g, 'door_' + i, 'panel')
    box(p, dw - 0.006, H - 0.12, 0.02, -W / 2 + dw * (i + 0.5), 0.08, D / 2, door)
    const hx = -W / 2 + dw * (i + 0.5) + (i % 2 ? -1 : 1) * (dw / 2 - 0.05)
    box(p, 0.015, 0.45, 0.02, hx, 1.0, D / 2 + 0.02, brass)
  }
  box(g, W, 0.08, D - 0.06, 0, 0, -0.03, M('plinth', '#3b3631', 0.6))
"""

BODIES['sofa'] = r"""
  const W = P.w, D = P.d || 0.95
  const fab = M('fabric', P.color || '#bfb3a2', 0.95), leg = M('wood', '#4a3426', 0.5), cush = M('cushion', P.accent || '#7c8a77', 0.95)
  box(g, W, 0.18, D, 0, 0.08, 0, fab)
  for (const sx of [-1, 1]) box(g, 0.18, 0.62, D, sx * (W / 2 - 0.09), 0.08, 0, fab)
  box(g, W - 0.36, 0.75, 0.22, 0, 0.08, -D / 2 + 0.11, fab)
  const n = Math.max(2, Math.round((W - 0.36) / 0.75)), cw = (W - 0.36) / n
  for (let i = 0; i < n; i++) {
    const p = part(g, 'seat_' + i)
    box(p, cw - 0.02, 0.17, D - 0.26, -W / 2 + 0.18 + cw * (i + 0.5), 0.26, 0.11, fab)
    box(p, cw - 0.05, 0.42, 0.16, -W / 2 + 0.18 + cw * (i + 0.5), 0.42, -D / 2 + 0.28, fab)
  }
  sph(g, 0.2, -W / 2 + 0.4, 0.62, -D / 2 + 0.42, cush, 1, 1, 0.45)
  sph(g, 0.2, W / 2 - 0.4, 0.62, -D / 2 + 0.42, cush, 1, 1, 0.45)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(g, 0.02, 0.015, 0.08, sx * (W / 2 - 0.06), 0, sz * (D / 2 - 0.06), leg, 10)
"""

BODIES['armchair'] = r"""
  const fab = M('fabric', P.color || '#a57c5b', 0.9), leg = M('wood', '#4a3426', 0.5)
  box(g, 0.75, 0.2, 0.75, 0, 0.18, 0, fab)
  box(g, 0.75, 0.5, 0.14, 0, 0.38, -0.31, fab)
  for (const sx of [-1, 1]) box(g, 0.1, 0.25, 0.7, sx * 0.33, 0.38, 0, fab)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(g, 0.018, 0.012, 0.18, sx * 0.3, 0, sz * 0.3, leg, 10)
"""

BODIES['coffee'] = r"""
  const W = P.w, D = P.d
  const top = M('stone', '#e6e0d6', 0.25), leg = M('metal', '#2b2824', 0.4, 0.6)
  box(g, W, 0.04, D, 0, 0.36, 0, top)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(g, 0.018, 0.018, 0.36, sx * (W / 2 - 0.06), 0, sz * (D / 2 - 0.06), leg, 10)
  box(g, 0.25, 0.05, 0.18, W * 0.2, 0.4, 0, M('books', '#3f4f5f', 0.8))
  cyl(g, 0.06, 0.05, 0.15, -W * 0.25, 0.4, 0.02, M('vase', '#c9b79c', 0.5))
"""

BODIES['dining'] = r"""
  const W = P.w, D = P.d
  const top = M('wood', '#7a5538', 0.45), leg = M('legs', '#2b2824', 0.5, 0.4), chair = M('chair', '#d8cbb8', 0.9)
  const t = part(g, 'table')
  box(t, W, 0.05, D, 0, 0.71, 0, top)
  for (const sx of [-1, 1]) box(t, 0.08, 0.71, D - 0.2, sx * (W / 2 - 0.15), 0, 0, leg)
  const seats = []
  const per = Math.max(1, Math.floor(W / 0.65))
  for (let i = 0; i < per; i++) { const x = -W / 2 + W / per * (i + 0.5); seats.push([x, -D / 2 - 0.25, 0]); seats.push([x, D / 2 + 0.25, Math.PI]) }
  if (P.ends) { seats.push([-W / 2 - 0.28, 0, Math.PI / 2]); seats.push([W / 2 + 0.28, 0, -Math.PI / 2]) }
  seats.forEach(([x, z, r], i) => {
    const c = part(g, 'chair_' + i); c.position.set(x, 0, z); c.rotation.y = r
    box(c, 0.46, 0.08, 0.46, 0, 0.42, 0, chair)
    box(c, 0.46, 0.45, 0.06, 0, 0.5, -0.21, chair)
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(c, 0.015, 0.015, 0.42, sx * 0.19, 0, sz * 0.19, leg, 8)
  })
  cyl(g, 0.12, 0.1, 0.06, 0, 0.76, 0, M('bowl', '#c9b79c', 0.5))
"""

BODIES['tvunit'] = r"""
  const W = P.w
  const wood = M('wood', '#5c4130', 0.5), panel = M('panel', '#2f2c29', 0.6), screen = M('screen', '#0b0c0e', 0.15, 0.3)
  box(g, W, 0.42, 0.42, 0, 0.08, 0, wood)
  box(g, W - 0.04, 0.08, 0.38, 0, 0, 0, M('plinth', '#2b2824', 0.6))
  for (let i = 0; i < 3; i++) box(g, W / 3 - 0.01, 0.38, 0.01, -W / 2 + W / 3 * (i + 0.5), 0.1, 0.215, M('fronts', '#6b4a32', 0.45))
  box(g, Math.min(W, 1.9), 1.3, 0.04, 0, 0.6, -0.19, panel)
  const tv = part(g, 'tv'); box(tv, 1.45, 0.82, 0.04, 0, 0.95, -0.15, screen)
"""

BODIES['rug'] = r"""
  const W = P.w, D = P.d
  box(g, W, 0.012, D, 0, 0, 0, M('rug', P.color || '#b9a68c', 1))
  box(g, W - 0.25, 0.013, D - 0.25, 0, 0, 0, M('rugcentre', P.accent || '#d8ccb8', 1))
"""

BODIES['kitchen'] = r"""
  const W = P.w, D = 0.6
  const base = M('cabinet', P.color || '#2f3b35', 0.5), top = M('counter', '#ece7df', 0.2), steel = M('steel', '#b9bcbf', 0.25, 0.9), up = M('upper', '#e9e3d8', 0.45)
  box(g, W, 0.1, D - 0.06, 0, 0, -0.03, M('plinth', '#1f1f1f', 0.6))
  box(g, W, 0.76, D - 0.02, 0, 0.1, -0.01, base)
  const n = Math.max(2, Math.round(W / 0.6)), dw = W / n
  for (let i = 0; i < n; i++) { box(g, dw - 0.008, 0.72, 0.02, -W / 2 + dw * (i + 0.5), 0.12, D / 2 - 0.01, base); box(g, dw * 0.5, 0.012, 0.02, -W / 2 + dw * (i + 0.5), 0.78, D / 2 + 0.01, steel) }
  box(g, W, 0.04, D + 0.02, 0, 0.86, 0, top)
  box(g, W, 0.55, 0.015, 0, 0.9, -D / 2 + 0.01, M('backsplash', '#d9cfc0', 0.3))
  const uppers = part(g, 'uppers', 'panel')
  box(uppers, W, 0.7, 0.35, 0, 1.45, -D / 2 + 0.175, up)
  if (P.sink) { const s = part(g, 'sink'); box(s, 0.6, 0.02, 0.42, P.sink, 0.895, 0, steel); cyl(s, 0.015, 0.015, 0.3, P.sink, 0.9, -0.22, steel, 10) }
  if (P.hob) { const h = part(g, 'hob'); box(h, 0.6, 0.012, 0.5, P.hob, 0.9, 0, M('glass_hob', '#111111', 0.1, 0.2)); box(h, 0.7, 0.35, 0.45, P.hob, 1.45, -D / 2 + 0.225, steel) }
"""

BODIES['fridge'] = r"""
  const s = M('steel', '#c3c6c9', 0.25, 0.85), h = M('handle', '#7d8186', 0.3, 0.9)
  box(g, 0.8, 1.85, 0.68, 0, 0, 0, s)
  box(g, 0.003, 1.75, 0.01, 0, 0.05, 0.345, h)
  for (const sx of [-1, 1]) box(g, 0.02, 0.6, 0.03, sx * 0.05, 0.8, 0.36, h)
"""

BODIES['tall'] = r"""
  const W = P.w
  box(g, W, 2.3, 0.58, 0, 0, 0, M('cabinet', P.color || '#2f3b35', 0.5))
  box(g, W - 0.1, 0.4, 0.02, 0, 1.0, 0.29, M('steel', '#1a1a1a', 0.2, 0.5))
"""

BODIES['wc'] = r"""
  const c = M('ceramic', '#f7f7f5', 0.15)
  box(g, 0.36, 0.4, 0.16, 0, 0.35, -0.24, c)
  cyl(g, 0.17, 0.13, 0.4, 0, 0, 0.02, c)
  box(g, 0.38, 0.03, 0.5, 0, 0.4, 0.0, c)
"""

BODIES['vanity'] = r"""
  const W = P.w
  const wood = M('wood', '#6b4a32', 0.5), c = M('ceramic', '#f7f7f5', 0.15), chrome = M('chrome', '#d7d9db', 0.1, 1), mirror = M('glass', '#cfd8dc', 0.05, 0.9)
  box(g, W, 0.45, 0.48, 0, 0.35, 0, wood)
  box(g, W, 0.03, 0.5, 0, 0.8, 0, M('counter', '#ece7df', 0.2))
  cyl(g, 0.2, 0.17, 0.12, 0, 0.83, 0.02, c)
  cyl(g, 0.012, 0.012, 0.25, 0, 0.83, -0.18, chrome, 8)
  const m = part(g, 'mirror'); box(m, W * 0.8, 0.8, 0.02, 0, 1.05, -0.24, mirror)
"""

BODIES['shower'] = r"""
  const glass = new THREE.MeshPhysicalMaterial({ name: 'glass', color: '#e6f0f2', transparent: true, opacity: 0.25, roughness: 0.05 })
  const chrome = M('chrome', '#d7d9db', 0.1, 1)
  box(g, P.w, 0.03, P.d, 0, 0, 0, M('tray', '#e9e9e6', 0.3))
  box(g, 0.01, 2.0, P.d, P.w / 2, 0.03, 0, glass)
  cyl(g, 0.012, 0.012, 1.9, -P.w / 2 + 0.1, 0, -P.d / 2 + 0.06, chrome, 8)
  cyl(g, 0.12, 0.12, 0.02, -P.w / 2 + 0.25, 1.95, -P.d / 2 + 0.25, chrome)
"""

BODIES['washer'] = r"""
  box(g, 0.6, 0.85, 0.6, 0, 0, 0, M('enamel', '#f2f2f0', 0.3))
  const d = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.03, 12, 32), M('chrome', '#c8cacc', 0.2, 0.9)); d.position.set(0, 0.45, 0.31); g.add(d)
  cyl(g, 0.15, 0.15, 0.01, 0, 0.45, 0.3, M('glass', '#334', 0.05)).rotation.x = Math.PI / 2
"""

BODIES['plant'] = r"""
  const H = P.h || 1.2
  cyl(g, 0.17, 0.13, 0.35, 0, 0, 0, M('pot', '#c9bfb1', 0.7))
  const leaf = M('leaves', '#4f7a43', 0.8)
  cyl(g, 0.02, 0.02, H * 0.6, 0, 0.3, 0, M('stem', '#5a4632', 0.8), 6)
  for (let i = 0; i < 7; i++) { const a = i * 2.39, r = 0.14 + (i % 3) * 0.05; sph(g, 0.16 + (i % 2) * 0.04, Math.cos(a) * r, 0.35 + H * 0.45 + (i % 3) * H * 0.12, Math.sin(a) * r, leaf, 1, 0.8, 1) }
"""

BODIES['pendant'] = r"""
  const metal = M('metal', '#2b2824', 0.4, 0.6), glow = M('shade', '#f2d3a0', 0.6, 0.2, { emissive: '#ffcf8a', emissiveIntensity: 0.8 })
  const n = P.n || 1
  for (let i = 0; i < n; i++) {
    const x = (i - (n - 1) / 2) * 0.45
    cyl(g, 0.004, 0.004, 0.7, x, -0.7, 0, metal, 6)
    const s = new THREE.Mesh(new THREE.SphereGeometry(0.16, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), glow); s.position.set(x, -0.82, 0); g.add(s)
    const l = new THREE.PointLight('#ffd9a0', 1.4, 6); l.name = 'light:pendant_' + i; l.position.set(x, -0.9, 0); l.userData.glow = { size: 0.3, strength: 0.8 }; g.add(l)
  }
"""

BODIES['mandir'] = r"""
  const wood = M('wood', '#7a4e2d', 0.45), gold = M('gold', '#c9a23a', 0.3, 0.9)
  box(g, 0.9, 0.8, 0.45, 0, 0, 0, wood)
  box(g, 0.9, 0.9, 0.06, 0, 0.8, -0.2, wood)
  for (const sx of [-1, 1]) cyl(g, 0.03, 0.03, 0.85, sx * 0.4, 0.8, 0.15, gold, 12)
  const dome = new THREE.Mesh(new THREE.ConeGeometry(0.4, 0.45, 4), gold); dome.rotation.y = Math.PI / 4; dome.position.set(0, 1.9, -0.02); g.add(dome)
  box(g, 0.95, 0.06, 0.5, 0, 1.65, 0, wood)
  cyl(g, 0.04, 0.05, 0.06, 0, 0.8, 0.1, gold)
  const l = new THREE.PointLight('#ffb35c', 0.8, 3); l.name = 'light:diya'; l.position.set(0, 0.95, 0.1); l.userData.glow = { size: 0.15, strength: 1.2 }; g.add(l)
"""

BODIES['car'] = r"""
  const paint = M('paint', P.color || '#2e3b4e', 0.25, 0.6), glass = M('glass', '#1c242c', 0.05, 0.5), tyre = M('tyre', '#151515', 0.9), rim = M('rim', '#b5b8bb', 0.2, 0.9), lightm = M('lamp', '#fff6e0', 0.2, 0, { emissive: '#fff3d0', emissiveIntensity: 0.5 })
  const L = 4.5, W = 1.8
  const body = part(g, 'body')
  box(body, W, 0.55, L, 0, 0.3, 0, paint)
  const cab = new THREE.Mesh(new THREE.BoxGeometry(W - 0.15, 0.48, L * 0.5), glass); cab.position.set(0, 1.09, -0.1); g.add(cab)
  box(body, W - 0.2, 0.06, L * 0.48, 0, 1.33, -0.1, paint)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const w = new THREE.Mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.24, 24), tyre); w.rotation.z = Math.PI / 2; w.position.set(sx * (W / 2 - 0.08), 0.33, sz * 1.4); g.add(w)
    const r = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.25, 16), rim); r.rotation.z = Math.PI / 2; r.position.copy(w.position); g.add(r)
  }
  for (const sx of [-1, 1]) box(body, 0.35, 0.1, 0.04, sx * 0.6, 0.65, L / 2, lightm)
  for (const sx of [-1, 1]) box(body, 0.35, 0.1, 0.04, sx * 0.6, 0.65, -L / 2, M('tail', '#8b0d0d', 0.3))
"""

BODIES['desk'] = r"""
  const W = P.w
  const wood = M('wood', '#7a5538', 0.45), leg = M('metal', '#2b2824', 0.4, 0.6), chair = M('chair', '#3f4a52', 0.8)
  box(g, W, 0.04, 0.6, 0, 0.72, 0, wood)
  for (const sx of [-1, 1]) box(g, 0.04, 0.72, 0.55, sx * (W / 2 - 0.04), 0, 0, leg)
  const c = part(g, 'chair'); c.position.set(0, 0, 0.55); c.rotation.y = Math.PI
  box(c, 0.48, 0.08, 0.48, 0, 0.45, 0, chair); box(c, 0.46, 0.5, 0.06, 0, 0.53, -0.22, chair); cyl(c, 0.03, 0.03, 0.45, 0, 0, 0, leg, 8)
"""

BODIES['panel'] = r"""
  box(g, P.w, 0.9, 0.2, 0, 1.1, 0, M('panel', '#8e8f91', 0.4, 0.6))
"""

def code(kind, mount='floor', **params):
    return (PRELUDE.replace('%MOUNT%', mount)
            .replace('%PARAMS%', json.dumps(params))
            .replace('%BODY%', BODIES[kind]))
