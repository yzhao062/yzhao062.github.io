"""Apollonian gasket from the integer curvature quadruple (-6, 11, 14, 15), outer radius 1.

Circles are placed with the complex Descartes theorem and expanded by Soddy flips
(k' = 2(k1 + k2 + k3) - k4, the same for w = k * z) down to a minimum radius.
Writes a static SVG and prints the tangency error of the initial four circles.

images/gasket.svg, the homepage background, is the output of
    python scripts/gen_gasket.py images/gasket.svg 0.004
(541 circles; rerunning it reproduces the file byte for byte). images/gasket-mark.svg, the
heading mark, draws the first four circles of the same output in the accent colour.
"""
import cmath
import math
import sys

min_r = float(sys.argv[2]) if len(sys.argv) > 2 else 0.006
out = sys.argv[1]
theta = float(sys.argv[3]) if len(sys.argv) > 3 else 2.65

k0, k1, k2 = -1.0, 11 / 6, 14 / 6
r0, r1, r2 = 1.0, 6 / 11, 6 / 14
z0 = 0j
z1 = cmath.rect(r0 - r1, theta)
d01, d02, d12 = r0 - r1, r0 - r2, r1 + r2
alpha = math.acos(max(-1, min(1, (d01**2 + d02**2 - d12**2) / (2 * d01 * d02))))
z2 = cmath.rect(r0 - r2, theta + alpha)

k3 = k0 + k1 + k2 - 2 * math.sqrt(k0 * k1 + k1 * k2 + k2 * k0)  # 15/6
w0, w1, w2 = k0 * z0, k1 * z1, k2 * z2
root = 2 * cmath.sqrt(w0 * w1 + w1 * w2 + w2 * w0)
r3 = 1 / k3


def tang_err(z):
    return max(abs(abs(z - z0) - (r0 - r3)), abs(abs(z - z1) - (r1 + r3)), abs(abs(z - z2) - (r2 + r3)))


z3 = min(((w0 + w1 + w2 + root) / k3, (w0 + w1 + w2 - root) / k3), key=tang_err)
init = [(k0, z0), (k1, z1), (k2, z2), (k3, z3)]
pair_err = max(
    abs(abs(za - zb) - abs(1 / ka + 1 / kb if ka > 0 and kb > 0 else abs(1 / ka) - abs(1 / kb)))
    for i, (ka, za) in enumerate(init) for (kb, zb) in init[i + 1:]
)
print(f"k3 = {k3:.12f} (expect {15/6:.12f}); initial pairwise tangency error = {pair_err:.2e}")

circles = list(init)
queue = [((k0, k0 * z0), (k1, k1 * z1), (k2, k2 * z2), (k3, k3 * z3), -1)]
while queue:
    *quad, last = queue.pop()
    for i in range(4):
        if i == last:
            continue
        others = [quad[j] for j in range(4) if j != i]
        kn = 2 * sum(o[0] for o in others) - quad[i][0]
        wn = 2 * sum(o[1] for o in others) - quad[i][1]
        if kn <= 0 or 1 / kn < min_r:
            continue
        circles.append((kn, wn / kn))
        nq = list(quad)
        nq[i] = (kn, wn)
        queue.append((*nq, i))

print(f"circles: {len(circles)} (min radius {min_r})")

parts = []
for k, z in circles:
    r = abs(1 / k)
    # long outlines carry the layer; small circles recede
    w = 1.35 if r > 0.12 else 1.0 if r > 0.03 else 0.7
    parts.append(f'<circle cx="{z.real:.5f}" cy="{z.imag:.5f}" r="{r:.5f}" stroke-width="{w}"/>')
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1.005 -1.005 2.01 2.01">'
    '<g fill="none" stroke="#1f1f1f" vector-effect="non-scaling-stroke" style="vector-effect:non-scaling-stroke">'
    + "".join(p.replace("/>", ' vector-effect="non-scaling-stroke"/>') for p in parts)
    + "</g></svg>"
)
open(out, "w").write(svg)
print(f"wrote {out}: {len(svg)/1024:.0f} KB")
