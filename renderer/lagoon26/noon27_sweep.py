"""Lift the blue pleat between the hip seam and the pinched corner.

Add after stitch_cut+shore9_scene. Work in the existing fitting mesh, before
perspective, so the original hand/hip keys, camera, hem, feet and face stay put.
"""
from functools import lru_cache

import numpy as np
import fitting as F
import stagebody as S

def load_at(t):
    frame = 60. * (t + 116.917)
    return F.S(frame, 7039., 7067.) * F.S(frame, 7169., 7130.)

def reconstruction(uv, out, area, radii):
    """Affine resampling matrix in the rest metric, one solve per mesh."""
    result = np.empty((len(out), len(uv)))
    for j in range(0, len(out), 48):
        delta = (uv[None] - out[j:j + 48, None]) / radii
        x, y = np.moveaxis(delta, -1, 0)
        w = area[None] * np.exp(-.5 * (x*x + y*y))
        basis = np.stack((np.ones_like(x), x, y), axis=-1)
        kernel = (basis.transpose(0, 2, 1) * w[:, None]) @ basis
        c = np.linalg.inv(kernel)[:, 0]
        result[j:j + 48] = w * (c[:, 0:1] + c[:, 1:2] * x + c[:, 2:3] * y)
    return result

class Suspended:
    def __init__(self, mesh):
        smooth = S.smooth
        x, y = mesh.coord.T
        # The two sides of the elbow slot have separate attachment vertices.
        gap = F.arm_gaps(y)[1] - x
        cloth = np.maximum(gap > .1, smooth(y, 797., 817.))
        grip = np.hypot(x - 790., y - 800.)
        stripe = y + .32 * np.maximum(x - 660., 0.)
        central = smooth(x, 515., 586.) * smooth(x, 825., 724.)
        free = cloth * central * smooth(y, 646., 705.) * smooth(grip, 76., 133.)
        free *= smooth(stripe, 1047., 917.)
        idx = self.ids = np.flatnonzero(free > .00001)
        self.weight = free[idx, None]
        self.rest = mesh.cloth
        pos = mesh.coord[idx]
        self._edge(pos)

        # Share the imposed change with neighbouring folds in both directions.
        # The lower pleats retain the original delayed movement.
        hem = smooth(stripe, 1046., 956.)
        keep = cloth * smooth(x, 509., 563.) * smooth(y, 650., 687.) * hem
        self.shared = (keep * smooth(grip, 70., 104.))[idx, None]
        area = np.bincount(mesh.faces.ravel(), np.repeat(abs(mesh.refarea), 3),
                           minlength=len(x))
        alpha = np.asarray(mesh.image)[..., 3]
        area *= alpha[np.rint(y).astype(int), np.rint(x).astype(int)] / 255.
        area *= (305. < x) & (x < 879.) & (624. < y) & (y < 1180.)
        area *= np.maximum(smooth(gap, -2., 5.), smooth(y, 807., 830.))
        self.source = use = np.flatnonzero(area > .2)[::4]
        self.silk = reconstruction(mesh.coord[use], pos, area[use], (69., 91.))
        self.bend = reconstruction(pos[::3], pos, np.maximum(.01, area[idx[::3]]),
                                   (28., 32.))

    def _edge(self, points):
        # Samples of the drawn upper edge, from waistband to the grip patch.
        ux = np.arange(570., 751., 10.)
        uy = (654., 669., 685., 704., 724., 744., 765., 783., 796., 802.,
              807., 810., 812., 813., 813., 812., 809., 807., 804.)
        edge = np.column_stack((ux, uy))
        self.waist = S.local(570., 654., 4.)
        self.pinch = S.local(750., 804., 11.)
        length = np.r_[0., np.cumsum(np.linalg.norm(np.diff(edge, axis=0), axis=1))]
        axis = edge[-1] - edge[0]
        xp = (edge - edge[0]) @ axis
        value = (points - edge[0]) @ axis
        self.u = np.interp(value, xp, length) / length[-1]
        cx, cy = np.interp(value, xp, ux), np.interp(value, xp, uy)
        self.off = self.rest[self.ids] - S.local(cx, cy, 4. + 7. * self.u)
        distance = np.linalg.norm(points - np.column_stack((cx, cy)), axis=1)
        edge_weight = S.smooth(points[:, 0], 545., 595.) * S.smooth(distance, 82., -2.)
        self.tension = edge_weight[:, None]
        h = np.linspace(0., 1., 81)[:, None]
        self.travel = h*h*(3. - 2.*h)
        self.left = 3.*h*(1. - h)**2
        self.right = 3.27*h*h*(1. - h)

    def span(self, t):
        hip, _, _, _, arm = F.pose(t)
        grip = arm[1]
        a = hip(self.waist)
        b = grip(self.pinch)
        d = b - a
        # Lift and forearm rotation supply both tangents. Solve handle length
        # rather than stretching the entire crease as the grip rises.
        depart = hip(self.waist + (.46, .89, 0.)) - a
        arrive = grip(self.pinch + (.97, -.24, 0.)) - b
        depart[2] = arrive[2] = d[2] / 286.
        line = a + self.travel * d
        arc = self.left * depart - self.right * arrive
        dv = np.diff(arc, axis=0)
        base = np.diff(line, axis=0)
        span = 269.4 + 2. * F.rise(t)
        k = 84.
        for _ in range(5):
            run = base + k * dv
            lengths = np.linalg.norm(run, axis=1)
            slope = np.sum((run * dv).sum(axis=1) / lengths)
            k -= (lengths.sum() - span) / slope
        curve = line + k * arc
        length = np.r_[0., np.cumsum(np.linalg.norm(np.diff(curve, axis=0), axis=1))]
        support = np.column_stack([np.interp(self.u * length[-1], length, c)
                                   for c in curve.T])
        turned = S.align(self.pinch - self.waist, d)
        return support + self.off + .37 * (self.off @ (turned - np.eye(3)).T)

    def place(self, pos, t, amount):
        rest = self.rest
        local = rest[self.ids]
        delta = pos[self.ids] - local
        filtered = self.silk @ (pos[self.source] - rest[self.source])
        goal = filtered + .706 * self.tension * (self.span(t) - local - filtered)
        change = (goal - delta) * self.weight
        proposed = delta + change
        smooth = self.bend @ proposed[::3]
        pos[self.ids] += amount * (change + .62 * self.shared * (smooth - proposed))
        return pos

@lru_cache(maxsize=1)
def suspension(mesh):
    return Suspended(mesh)

def install():
    original = F.Top.place
    if getattr(original, '_noon27', False):
        return
    def lift(self, t):
        pos = original(self, t)
        amount = load_at(t)
        if amount > 0.:
            return suspension(self).place(pos, t, amount)
        return pos
    lift._noon27 = True
    F.Top.place = lift
