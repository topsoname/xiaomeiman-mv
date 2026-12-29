"""#458. A breeze crosses the girl's sailor collar, then leaves the free corner.

Append after seabreeze433_pass on the two Petal97 reels. The two keys live in
the original rig's rib coordinates. No screen-space warp or alternate texture.
"""
from functools import lru_cache, wraps
from math import pi

import numpy as np


def _ease(x, a, b):
    w = np.clip((x-a)/(b-a), 0., 1.)
    return w*w*w*(10.+w*(6.*w-15.))


def _pulse(f, a, b, c):
    return _ease(f, a, b) * (1.-_ease(f, b, c))


@lru_cache(1)
def _forms(skin):
    """Relax two cloth keys while keeping the sleeve fixed and both trims narrow."""
    from scipy.sparse import coo_matrix, diags
    from scipy.sparse.linalg import splu
    from stagebody import AX, AY, FOCAL

    # Include the fixed vertices that share an edge with the back flap.
    x, y = skin.coord.T
    seam = np.interp(y, [632.,660.,680.,710.,750.,790.,830.,865.,901.],
                        [730.,730.,739.,758.,785.,802.,815.,819.,825.])
    free = (x > seam) & (x < 1007.) & (y > 635.) & (y < 910.)
    faces = skin.faces[np.any(free[skin.faces], axis=1)]
    edges = np.vstack([faces[:,[0,1]], faces[:,[0,2]], faces[:,[1,2]]])
    edges = np.unique(np.sort(edges, axis=1), axis=0)
    tags, inverse = np.unique(edges.reshape(-1), return_inverse=True)
    ids = np.flatnonzero(free[tags])
    active = tags[ids]
    base = skin.rest[tags]
    a, b = inverse.reshape(-1, 2).T
    length = base[b] - base[a]
    row = np.arange(len(a))
    D = coo_matrix((np.r_[-np.ones(len(row)), np.ones(len(row))],
                   (np.r_[row,row], np.r_[a,b])), shape=(len(row),len(tags))).tocsc()
    vertex_sum = abs(D).T.tocsr()
    J = D[:,ids]
    G = J.T.tocsr()

    x, y = x[active], y[active]
    reach = np.maximum(0., (x-809.+.25*(y-806.))/175.)
    loose = _ease(x-seam[active], 0., 81.) * _ease(y, 635., 720.)
    sail = _ease(reach, -.2, .81) * loose * (1.+.79*np.cos(pi*(reach-.31)))
    corner = _ease(reach, .03, 1.1) * loose * (1.+.16*_ease(y,761.,861.))
    corner += .86*np.sin(pi*np.clip(reach,0.,1.))*loose*_ease(y,736.,853.)
    hold = .012*(.34+1.14*reach**2)
    space = splu((G@J+diags(hold)).tocsc())

    # Preserve the drawn lengths more strongly along the two sewn white lines.
    origin = [AX, AY]
    back = base[:,2:]
    basis = (base[:,:2]-origin)/(1.-back/FOCAL)
    edge = basis[b]-basis[a]
    u, v = (basis+origin).T
    slope = np.interp(v, [635.,658.,680.,704.,730.,756.,783.,807.,830.,880.],
                         [704.,743.,771.,795.,819.,839.,857.,872.,885.,912.])
    run = np.interp(u, [868.,883.,907.,926.,946.,972.], [837.,832.,828.,828.,828.,831.])
    warp = _ease(np.abs(u-slope),38.,13.)*_ease(v,865.,830.)
    cross = _ease(np.abs(v-run),32.,13.)*_ease(u,856.,885.)
    tape = np.maximum(warp, cross)
    trim = G@diags(.02+.99*(tape[a]+tape[b]))
    drawn = splu(((G+trim)@J+diags(hold)).tocsc())

    def relax(target):
        force = hold[:,None]*target
        pos = base.copy()
        pos[ids] += target
        for _ in range(65):
            # Nearest local rotations on the native 3D mesh.
            pair = pos[b]-pos[a]
            cov = np.einsum('ei,ej->eij',pair,length).reshape(len(a),9)
            U, _, V = np.linalg.svd((vertex_sum@cov).reshape(-1,3,3))
            rot = U@V
            flip = np.linalg.det(rot) < 0.
            if np.any(flip):
                U[flip,:,-1] *= -1.
                rot[flip] = U[flip]@V[flip]
            wanted = np.einsum('eij,ej->ei',.5*(rot[a]+rot[b]),length)-length
            rhs = force+G@wanted
            disp = space.solve(rhs)

            # Keep the stripes on the surface, compensating for perspective.
            near = 1.-pos[:,2:]/FOCAL
            current = (pos[:,:2]-origin)/near
            angle = current[b]-current[a]
            turns = vertex_sum@np.column_stack([np.sum(angle*edge, axis=1),
                                                edge[:,0]*angle[:,1]-edge[:,1]*angle[:,0]])
            turns /= np.linalg.norm(turns, axis=1)[:,None]
            cs = .5*(turns[a]+turns[b])
            rotated = np.column_stack([cs[:,0]*edge[:,0]-cs[:,1]*edge[:,1],
                                       cs[:,1]*edge[:,0]+cs[:,0]*edge[:,1]])
            depth = (pos[:,2:]-back)/FOCAL
            dst = (rotated-edge)*.5*(near[a]+near[b])-(basis[b]*depth[b]-basis[a]*depth[a])
            disp[:,:2] = drawn.solve(rhs[:,:2]+trim@dst)
            pos[ids] = base[ids]+disp
        return disp

    return active, relax(sail[:,None]*[22.,-27.,8.]), relax(corner[:,None]*[-2.,-25.8,-4.])


def install():
    import breeze6_pearl as pearl
    prior = pearl.Skin.place
    if getattr(prior, '_breath458', False):
        return

    @wraps(prior)
    def place(self, q):
        pos = prior(self, q)
        f = q.t*60.
        if 3933.4 < f < 4010.:
            idx, middle, tip = _forms(self)
            swell = _pulse(f,3933.4,3958.4,3991.4)*(.832+.168*q.wind[4])
            lag = _pulse(f,3952.9,3978.9,4008.5)-.303*_pulse(f,3933.4,3956.,3978.)
            lag -= .05*_pulse(f,3990.5,4003.8,4010.)
            pos[idx] += (swell*middle+lag*tip)@q.rib.r.T
        return pos

    place._breath458 = True
    pearl.Skin.place = place
