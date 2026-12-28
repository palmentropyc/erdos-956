# Section 1 of PROOF.md: the configuration with floor(n^2/4) pairs at distance 1.
# 80 digits. The distance to the polygon D is computed from the convex hull,
# independently of the formulas for N and P.
import signal, sys
import mpmath as mp
signal.alarm(600)
mp.mp.dps = 80
fails = 0

def config(m, eps, spread, curved=True):
    s = [eps*k for k in range(1, m+1)]
    t = [eps*spread*l for l in range(1, m+1)]
    c = 1 if curved else 0
    r2 = mp.sqrt(2)
    X = [(r2*a, 1 - c*a*a, a) for a in s]
    Y = [(r2*b, c*b*b - 1, -b) for b in t]
    return X, Y

def contact(x, y):
    q = tuple(x[i]-y[i] for i in range(3))
    psi = mp.sqrt(1 - q[2]**2)
    xi = q[0]/(1+psi)
    n = (xi, mp.sqrt(1-xi**2))
    return q, n, psi, (q[0]-psi*n[0], q[1]-psi*n[1])

def hull(pts):
    pts = sorted(set(pts))
    def half(p):
        h = []
        for c in p:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(c[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(c[0]-h[-2][0]) <= 0:
                h.pop()
            h.append(c)
        return h[:-1]
    return half(pts) + half(pts[::-1])

def dist_plane(p, H):
    # distance from the planar point p to the convex polygon with ccw vertex list H
    inside, best = True, mp.inf
    for i in range(len(H)):
        a, b = H[i], H[(i+1) % len(H)]
        ab = (b[0]-a[0], b[1]-a[1]); ap = (p[0]-a[0], p[1]-a[1])
        if ab[0]*ap[1] - ab[1]*ap[0] < 0:
            inside = False
        u = max(mp.mpf(0), min(mp.mpf(1), (ap[0]*ab[0]+ap[1]*ab[1])/(ab[0]**2+ab[1]**2)))
        best = min(best, mp.hypot(ap[0]-u*ab[0], ap[1]-u*ab[1]))
    return mp.mpf(0) if inside else best

def run(m, eps, spread, curved=True):
    """returns (smallest margin of (1.1) / eps^2, number of unit pairs, all translates of a class disjoint)"""
    X, Y = config(m, eps, spread, curved)
    C = [contact(x, y) for x in X for y in Y]
    margin = mp.inf
    for i, (q, n, psi, P) in enumerate(C):
        for j, (_, _, _, R) in enumerate(C):
            for sg in (1, -1):
                if sg == 1 and i == j:
                    continue
                margin = min(margin, psi*(n[0]*(P[0]-sg*R[0]) + n[1]*(P[1]-sg*R[1])))
    D = hull([c[3] for c in C] + [(-c[3][0], -c[3][1]) for c in C])
    unit = 0
    for (q, _, _, _) in C:
        d = mp.hypot(dist_plane((q[0], q[1]), D), q[2])
        unit += abs(d-1) < mp.mpf(10)**(-60)
    sep = min(abs(A[i][2]-A[j][2]) for A in (X, Y) for i in range(m) for j in range(i)) if m > 1 else mp.inf
    return margin/eps**2, unit, sep > 0

for m in range(1, 8):
    eps = mp.mpf(1)/(16*(m+1)**4)
    mar, unit, ok = run(m, eps, m+1)
    good = mar > 0 and unit == m*m and ok
    fails += not good
    print(f"m={m}: margin/eps^2 = {mp.nstr(mar, 6)}, pairs at distance 1: {unit} of {m*m}, {'ok' if good else 'FAIL'}")

# strictly convex version: the points +-P lie in all balls, each on its own sphere only
m = 3; eps = mp.mpf(1)/(16*(m+1)**4)
X, Y = config(m, eps, m+1)
C = [contact(x, y) for x in X for y in Y]
eta = eps/2; r = 100/eps**2
cen, own = [], []
for (q, n, psi, P) in C:
    for sg in (1, -1):
        cen.append(tuple(sg*v for v in (P[0]-r*psi*n[0], P[1]-r*psi*n[1], -r*q[2]))); own.append((sg*P[0], sg*P[1], mp.mpf(0)))
cen += [(0, 0, eta-r), (0, 0, r-eta)]
bad = 0
for i, p in enumerate(own):
    for j, c in enumerate(cen):
        g = r*r - sum((p[k]-c[k])**2 for k in range(3))
        bad += not (abs(g) < mp.mpf(10)**(-50) if i == j else g > mp.mpf(10)**(-20))
fails += bad
print("strictly convex version, m=3: wrong positions", bad)

# controls that must be rejected
for name, spread, curved in (("equal spacing (differences repeat)", 1, True), ("points on two lines", 4, False)):
    mar, unit, ok = run(3, mp.mpf(1)/4096, spread, curved)
    rej = not (mar > 0 and unit == 9)
    fails += not rej
    print(f"control, {name}: margin/eps^2 = {mp.nstr(mar, 6)}, pairs {unit} of 9, {'rejected' if rej else 'NOT REJECTED'}")
print("failures:", fails)
sys.exit(1 if fails else 0)
