"""Circle packing for the homepage ecosystem diagram (index.html, svg.eco-map; see STYLE.md, Diagrams).

A six-circle Steiner chain in the unit disc, moved off-centre by a disc automorphism so the six
circles differ a little in size and the inner circle is no longer a centred hub; the gaps are filled
by the Apollonian recursion, and the inner circle gets a small three-circle gasket of its own.

usage: python scripts/gen_eco_packing.py T ANGLE_DEG ROT_DEG [MIN_R] > packing.json
  T          distance the inner circle moves from the centre (0 = concentric, six equal circles)
  ANGLE_DEG  direction it moves (SVG convention, y down: 90 = straight down)
  ROT_DEG    rotation of the chain before the move (0 puts ring0 at 3 o'clock)
The live diagram uses: 0.16 65 0 0.014 (max/min radius 1.53). Roles in the output: ring0..ring5
(ring0 at 3 o'clock, counting clockwise on screen), inner, fill. The homepage maps
Position ring4, Benchmark ring3, Theory ring5, Method ring0, Software ring2, Media ring1.
"""
import cmath
import json
import math
import sys

T, ANG, ROT = float(sys.argv[1]), math.radians(float(sys.argv[2])), math.radians(float(sys.argv[3]))
MIN_R = float(sys.argv[4]) if len(sys.argv) > 4 else 0.012
a = -T * cmath.exp(1j * ANG)          # the automorphism sends a to 0, so the old centre goes to -a


def mob(z):
    return (z - a) / (1 - a.conjugate() * z)


def circ3(p, q, s):
    """circumcircle of three points -> (centre, radius)"""
    ax, ay, bx, by, cx, cy = p.real, p.imag, q.real, q.imag, s.real, s.imag
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    c = complex(ux, uy)
    return c, abs(p - c)


def image(c, r):
    pts = [mob(c + r * cmath.exp(1j * t)) for t in (0.3, 2.4, 4.4)]
    return circ3(*pts)


r_in = 1 / 3
rho, d = (1 - r_in) / 2, (1 + r_in) / 2
ring = [image(d * cmath.exp(1j * (ROT + i * math.pi / 3)), rho) for i in range(6)]
inner = image(0j, r_in)
out = [dict(x=c.real, y=c.imag, r=r, role=f"ring{i}") for i, (c, r) in enumerate(ring)]
out.append(dict(x=inner[0].real, y=inner[0].imag, r=inner[1], role="inner"))


def terr(kn, z, others):
    r = 1 / kn
    return max(abs(abs(z - zz) - (abs(1 / kk) - r if kk < 0 else 1 / kk + r)) for kk, zz in others)


def child(A, B, C):
    (k1, z1), (k2, z2), (k3, z3) = A, B, C
    k4 = k1 + k2 + k3 + 2 * math.sqrt(max(0.0, k1 * k2 + k2 * k3 + k3 * k1))
    w1, w2, w3 = k1 * z1, k2 * z2, k3 * z3
    root = 2 * cmath.sqrt(w1 * w2 + w2 * w3 + w3 * w1)
    z4 = min([(w1 + w2 + w3 + root) / k4, (w1 + w2 + w3 - root) / k4], key=lambda z: terr(k4, z, [A, B, C]))
    return (k4, z4)


def fill(A, B, C):
    D = child(A, B, C)
    if 1 / D[0] < MIN_R:
        return
    out.append(dict(x=D[1].real, y=D[1].imag, r=1 / D[0], role="fill"))
    fill(A, B, D); fill(B, C, D); fill(A, C, D)


O = (-1.0, 0j)
R = [(1 / r, c) for c, r in ring]
I = (1 / inner[1], inner[0])
for i in range(6):
    fill(O, R[i], R[(i + 1) % 6])
    fill(I, R[i], R[(i + 1) % 6])
# a three-circle gasket inside the inner circle
ci, ri = inner
k3 = 1 + 2 / math.sqrt(3)
seeds = [(k3 / ri, ci + (ri - ri / k3) * cmath.exp(1j * (math.radians(-90) + j * 2 * math.pi / 3))) for j in range(3)]
for kk, zz in seeds:
    out.append(dict(x=zz.real, y=zz.imag, r=1 / kk, role="fill"))
Iin = (-1 / ri, ci)
fill(Iin, seeds[0], seeds[1]); fill(Iin, seeds[1], seeds[2]); fill(Iin, seeds[2], seeds[0]); fill(seeds[0], seeds[1], seeds[2])
print(json.dumps(out))
rr = [r for _, r in ring]
print(f"{len(out)} circles; ring r " + ", ".join(f"{r:.3f}" for r in rr) + f"; max/min {max(rr) / min(rr):.2f}; inner r {inner[1]:.3f} at ({inner[0].real:.2f},{inner[0].imag:.2f})", file=sys.stderr)
