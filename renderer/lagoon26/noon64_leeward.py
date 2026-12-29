"""Timing M. Two free curls, driven by the existing gust in head space.

Append after the current Apricate01, GentlePalm01 and SailDusk01 stacks.
Keep both the smile pass and the sidelight shader on the same head mesh.
"""
from functools import lru_cache, wraps
from types import SimpleNamespace

import cv2
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import block_diag, coo_matrix, diags, vstack
from scipy.sparse.linalg import splu

import endface as face
from paper import S
from stagebody import smooth


def _guides(x, y):
    # Small angular offsets, pinned above the temple. The two sides of the
    # lower loop share one continuous hinge that clears the fine return stroke.
    top = smooth(x, 479., 543.) * smooth(y, 208., 156.) * smooth(x, 650., 631.)
    b = smooth(x, 614., 671.)
    low = smooth(x, 520., 579.) * smooth(y, 241.+52.*b, 302.+31.*b) * smooth(x, 686., 661.)

    def turn(w, cx, cy, radius):
        return np.vstack((-w*(y-cy)/radius, w*(x-cx)/radius))

    return np.stack((turn(top, 487., 125., 136.), turn(low, 527., 270., 116.)), axis=-1)


def _curvature(xy, active, free):
    # Penalize changes in tangent along runs of collinear vertices.
    # An end vertex has no fictitious continuation outside its own lock.
    x = np.rint((xy[:, 0]-550.) / np.diff(np.unique(xy[:, 0])).min()).astype(int)
    y = np.rint(xy[:, 1] / np.diff(np.unique(xy[:, 1])).min()).astype(int)
    grid = np.full((max(y)+5, max(x)+5), -1, int)
    ids = np.arange(len(x))
    grid[y+2, x+2] = ids
    rows = []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (-1, 1)):
        a = grid[y+2-dy, x+2-dx]
        b = grid[y+2+dy, x+2+dx]
        ok = (a >= 0) & (b >= 0) & (active | active[a] | active[b])
        rows.append(np.stack((a, ids, b), axis=1)[ok])
    tr = np.concatenate(rows)
    m = len(tr)
    return coo_matrix((np.tile([1., -2., 1.], m),
                       (np.repeat(np.arange(m), 3), tr.ravel())),
                      shape=(m, len(x))).tocsr()[:, free]


def _lengths(head, active, free):
    # Linearized edge stretch. Stiffen inked edges including sub-pixel lines;
    # allow most of the small change in spacing to occur in the gaps.
    xy, f = head.coord, head.faces
    pairs = np.concatenate((f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]))
    pairs = np.unique(np.sort(pairs, axis=1), axis=0)
    a, b = pairs[active[pairs].any(1)].T
    u = xy[b]-xy[a]
    length = np.linalg.norm(u, axis=1)
    tangent = u/length[:, None]
    m = len(a)
    edges = coo_matrix((np.r_[np.ones(m), -np.ones(m)],
                        (np.tile(np.arange(m), 2), np.r_[a, b])),
                       shape=(m, len(xy))).tocsr()[:, free]
    alpha = cv2.dilate(np.asarray(face.source())[..., 3], np.ones((3, 3), np.uint8))

    def opacity(p):
        return alpha[p[:, 1].astype(int), p[:, 0].astype(int)]/255.

    mid = (xy[a]+xy[b])*.5
    ink = .21+.79*np.maximum(opacity(mid), .45*(opacity(xy[a])+opacity(xy[b])))
    w = ink*5./length
    return vstack([edges.T @ diags(w*axis) for axis in tangent.T]).T


@lru_cache(3)
def _bind(head):
    # Solve the two local motion fields just once per original mesh.
    active = (head.x > 1011.) & (head.y > 58.)
    free = np.flatnonzero(active)
    x, y = head.x[free]-550., head.y[free]
    guide = _guides(x, y)
    middle = smooth(y, 175., 209.) * smooth(y, 292., 244.)
    weight = .04+.15*(middle+smooth(x, 511., 478.))
    bend = _curvature(head.coord, active, free)
    stretch = _lengths(head, active, free)
    anchor = diags(weight**2) + .114*(bend.T @ bend)
    matrix = block_diag((anchor, anchor)) + stretch.T @ stretch
    rhs = guide*weight[None, :, None]**2
    out = splu(matrix.tocsc()).solve(rhs.reshape(-1, 2)).reshape(2, len(free), 2)
    keep = np.linalg.norm(out, axis=(0, 2)) > .0001
    return free[keep], out[:, keep, :].transpose(1, 0, 2)


@lru_cache(1)
def _wind():
    # Measure the existing movement of two guide hairs before projection.
    # Sampling in the skull's frame keeps the camera out of the wind.
    probe = face.Scalp(np.array([1172., 1190.]), np.array([173., 357.]))
    frames = np.arange(12324, 12870)
    track = []
    for n in frames:
        t = n/60.
        local = SimpleNamespace(t=t, up=face.LIFT(t), hold=0., breath=0., head=lambda p: p)
        track.append(probe.place(local)[:, 1])
    return CubicSpline(frames, np.asarray(track))


def _offset(t):
    # Lead the light arch. Let the lower curl finish after the main lock.
    # Only the difference from the original movement is applied.
    wind = _wind()
    n = t*60.
    h, k = wind(n)
    ease = S(t, 205.83, 206.475) * S(t, 214.13, 213.26)
    return ease*np.array([(wind(n+7.4)[0]-h)*1.71, (wind(n-13.)[1]-k)*1.15])


def install():
    base = face.Head.place
    if getattr(base, '_noon64_leeward', False):
        return

    @wraps(base)
    def follow(self, g):
        p = base(self, g)
        if 205.83 < g.t < 214.13:
            ids, guides = _bind(self)
            p[ids] += (guides @ _offset(g.t)) @ g.head.r[:, :2].T
        return p

    follow._noon64_leeward = True
    face.Head.place = follow
