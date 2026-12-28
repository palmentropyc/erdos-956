# Numerical tests of single steps of the proof of Theorem 2 (they do not prove anything).
# A: the second derivative used in Lemma 2 (symbolic).
# B: inequalities (1), (5), (6) and Lemma 5 for random polytopes D and random contacts.
# C: Lemma 4(i): search for a counterexample by optimization; the same search without z_0 > 0 finds one.
# D: the limit configurations of 6.1 and of section 7: the inequality n_b.T > 0.
import signal, sys
import numpy as np
import sympy as sp
from scipy.optimize import minimize, brentq
signal.alarm(600)
fails = 0
rng = np.random.default_rng(956)

def report(name, ok, text):
    global fails
    fails += not ok
    print(f"{name}: {text} -> {'ok' if ok else 'FAIL'}")

# ---- A
s, t = sp.symbols('s t'); r1, r2, v1, v2, w1, w2 = sp.symbols('r1 r2 v1 v2 w1 w2')
beta = sp.sqrt(1-(r1+s*v1+t*w1)**2-(r2+s*v2+t*w2)**2)
mixed = sp.diff(beta, s, t).subs({s: 0, t: 0})
b0 = sp.sqrt(1-r1**2-r2**2)
B = v1*w1+v2*w2+(r1*v1+r2*v2)*(r1*w1+r2*w2)/(1-r1**2-r2**2)
report("A", sp.simplify(mixed+B/b0) == 0, "mixed derivative of sqrt(1-|r|^2) equals -B/beta")
report("A control", sp.simplify(mixed-B/b0) != 0, "wrong sign rejected")

# ---- B
def contact(V):
    """V: vertices of a symmetric polytope. A random unit vector N, the point P of the polytope
    where N.p is largest (a random point of an edge in half of the cases), q = P + N."""
    if rng.random() < .5:
        i, j = rng.choice(len(V), 2, replace=False)
        for _ in range(200):          # a normal vector of the edge V_i V_j, if this is an edge
            N = np.cross(V[i]-V[j], rng.normal(size=3)); N /= np.linalg.norm(N)
            if (V@N).max() <= V[i]@N+1e-12:
                u = rng.random(); P = u*V[i]+(1-u)*V[j]
                return P+N, P, N
    N = rng.normal(size=3); N[2] *= rng.random(); N /= np.linalg.norm(N)
    P = V[np.argmax(V@N)]
    return P+N, P, N

w1_, w5, w6, wL, nL, cone0, noncone = 1., 1., 1., 1e9, 0, 0, 0
for trial in range(1500):
    k = rng.integers(1, 6)
    H = rng.normal(size=(k, 3))*np.array([3., 3., rng.choice([0., .02, .3])])*rng.choice([.1, 1., 10.])
    V = np.vstack([H, -H]); a = abs(V[:, 2]).max()
    cs = [contact(V) for _ in range(6)]
    for q, P, N in cs:
        w1_ = min(w1_, (N@P-V@N).min())
        for q2, P2, N2 in cs:
            D = q2-q
            w5 = min(w5, -(N@D))
            w6 = min(w6, -N@D-.5*((N-N2)**2).sum())
    for _ in range(40):
        (qa, Pa, Na), (qb, Pb, Nb), (qc, Pc, Nc) = (cs[i] for i in rng.choice(6, 3, replace=False))
        psi = [np.hypot(*N[:2]) for N in (Na, Nb, Nc)]
        if min(psi) < 1e-3:
            continue
        na, nb, nc = (N[:2]/p for N, p in zip((Na, Nb, Nc), psi))
        M = np.array([na, nc]).T
        if abs(np.linalg.det(M)) < 1e-3:
            continue
        lam, kap = np.linalg.solve(M, nb)
        tt = [N[2]/p for N, p in zip((Na, Nb, Nc), psi)]
        left = nb@(Na+Nb+Nc-qa-qb-qc)[:2]
        right = a*(abs(tt[1])+2*abs(lam*tt[0])+2*abs(kap*tt[2]))
        if lam >= 0 and kap >= 0:
            nL += 1; wL = min(wL, right-left); cone0 += left > 1e-9
        else:
            noncone += left > right+1e-9
report("B (1),(5),(6)", min(w1_, w5, w6) > -1e-9, f"smallest slack {min(w1_, w5, w6):.1e}")
report("B Lemma 5", wL > -1e-9 and nL > 3000, f"{nL} triples, smallest slack {wL:.1e}")
report("B control 1", cone0 > 0, f"with right side 0 the inequality fails in {cone0} of these triples")
report("B control 2", noncone > 0, f"without lambda, kappa >= 0 it fails in {noncone} triples")

# ---- C
rng = np.random.default_rng(1)
def geo(x):
    D1, D2, th, z, q0 = x[0:3], x[3:6], x[6:10], x[10:14], x[14:17]
    q = np.array([q0, q0+D1, q0+D2, q0+D1+D2]); ps = np.sqrt(np.maximum(1-z**2, 1e-12))
    N = np.stack([-ps*np.sin(th), ps*np.cos(th), z], 1)
    return D1, D2, th, z, N, q-N

def cons(x, a, zmin):
    # (1) for the symmetric hull of the four points P_nu, |P_e| <= a, heights of D_1, D_2 at least 4a + 0.05
    D1, D2, th, z, N, P = geo(x)
    G = N@P.T; d = np.diag(G)
    c = np.concatenate([(d[:, None]-G)[~np.eye(4, dtype=bool)], (d[:, None]+G).ravel(), a-P[:, 2], a+P[:, 2],
                        [D1[2]-4*a-.05, D2[2]-4*a-.05], z-zmin, .995-z, .7-abs(th)])
    return c

def best(a, zmin, starts, stop=np.inf):
    top, feas = -9., 0
    for _ in range(starts):
        if top > stop:
            break
        x0 = np.concatenate([rng.normal(size=6)*.5, rng.normal(size=4)*.4, rng.uniform(0, .9, 4), rng.normal(size=3)*2+np.array([0, 2, 0])])
        x0[2] = abs(x0[2])+.05; x0[5] = abs(x0[5])+.05
        sg = rng.choice([1, -1])
        def obj(x):
            D1, D2, th = geo(x)[:3]; g = sg*np.array([np.cos(th[0]), np.sin(th[0])])
            return -min(D1[:2]@g, D2[:2]@g)
        r = minimize(obj, x0, constraints=[{'type': 'ineq', 'fun': cons, 'args': (a, zmin)}], method='SLSQP', options={'maxiter': 200})
        if cons(r.x, a, zmin).min() > -1e-7:
            feas += 1; top = max(top, -r.fun)
    return top, feas

for a in (0., .02):
    top, feas = best(a, 0., 160)
    report(f"C a={a}", feas > 10 and top < 1e-4, f"{feas} admissible end points, largest min(A_1, A_2) = {top:.1e}")
top, feas = best(0., -.95, 600, .05)
report("C control", top > .05, f"with z_0 >= -0.95 allowed: largest min(A_1, A_2) = {top:.2f}")

# ---- D
rng = np.random.default_rng(2)
def side(u, v):
    """unit normal n of the line uv and t with n.w + t = 0 on the line, t > 0; psi and z"""
    n = np.array([u[1]-v[1], v[0]-u[0]]); n /= np.linalg.norm(n); t = -(n@u)
    if t < 0:
        n, t = -n, -t
    return n, t, 1/np.hypot(1, t), t/np.hypot(1, t)

cnt, low, conefail = 0, 1e9, 0
for _ in range(150000):
    a1 = rng.uniform(0, 2*np.pi); a3 = a1+rng.uniform(np.pi/2, 1.5*np.pi); w1v = rng.exponential(1.5)*np.array([np.cos(a1), np.sin(a1)]); w3v = rng.exponential(1.5)*np.array([np.cos(a3), np.sin(a3)])
    if w1v@w3v > -1:
        continue
    n13, t13, p13, z13 = side(w1v, w3v)
    a2 = rng.uniform(0, 2*np.pi); d = np.array([np.cos(a2), np.sin(a2)])
    if d@w1v >= 0 or d@w3v >= 0:
        continue
    lo = max(-1/(d@w1v), -1/(d@w3v))           # (12) holds for w_2 = rho d with rho >= lo
    f = lambda rho: side(w1v, rho*d)[3]+side(rho*d, w3v)[3]-z13
    if f(lo)*f(lo+50) >= 0:
        continue
    w2v = brentq(f, lo, lo+50)*d
    n12, _, p12, _ = side(w1v, w2v); n23, _, p23, _ = side(w2v, w3v)
    co = np.linalg.solve(np.array([n12, n23]).T, -n13)
    conefail += co.min() <= 0
    cnt += 1; low = min(low, -n13@(p12*n12+p23*n23-p13*n13)*t13)
report("D 6.1", cnt > 50 and conefail == 0 and low > 0, f"{cnt} configurations with z13 = z12 + z23, cone failures {conefail}, smallest value {low:.2e}")

cnt, low = 0, 1e9
while cnt < 5000:
    c = -rng.random()*.98; u1 = np.array([1., 0.]); u3 = np.array([c, np.sqrt(1-c*c)])
    n12 = (u3-c*u1)/np.sqrt(1-c*c); n23 = (u1-c*u3)/np.sqrt(1-c*c)
    z12 = rng.uniform(.01, .99); z23 = 1-z12
    al, be = rng.random(2); n31 = al*n12+be*n23; n31 /= np.linalg.norm(n31)
    T = np.sqrt(1-z12**2)*n12+np.sqrt(1-z23**2)*n23
    cnt += 1; low = min(low, n12@T, n23@T, n31@T)
report("D section 7", low > 0, f"{cnt} configurations, smallest n_b.T = {low:.2e}")
print("failures:", fails)
sys.exit(1 if fails else 0)
