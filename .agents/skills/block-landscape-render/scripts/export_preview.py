#!/usr/bin/env python3
'''Export grey-model preview images (top and axo) from a Rhino .3dm file.

Read-only: the model is never modified. This is a PREVIEW, not a rendering.
Usage: python export_preview.py <model.3dm> <output_dir>
Requires: rhino3dm, numpy, matplotlib
'''
import os
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection
import rhino3dm

# name: (elevation, azimuth) in degrees
VIEWS = {'top': (90, -90), 'axo': (35, -60)}


def add_mesh(me, tris):
    vs = np.array([[me.Vertices[i].X, me.Vertices[i].Y, me.Vertices[i].Z] for i in range(len(me.Vertices))])
    for i in range(len(me.Faces)):
        f = me.Faces[i]
        tris.append(vs[[f[0], f[1], f[2]]])
        if f[2] != f[3]:
            tris.append(vs[[f[0], f[2], f[3]]])


def load(path):
    model = rhino3dm.File3dm.Read(path)
    if model is None:
        sys.exit('cannot read model: ' + path)
    tris, lines = [], []
    for o in model.Objects:
        g = o.Geometry
        if isinstance(g, rhino3dm.Extrusion):
            g = g.ToBrep(True)
        if isinstance(g, rhino3dm.Brep):
            for face in g.Faces:
                me = face.GetMesh(rhino3dm.MeshType.Any)
                if me is not None:
                    add_mesh(me, tris)
        elif isinstance(g, rhino3dm.Curve):
            d = g.Domain
            pts = [g.PointAt(d.T0 + (d.T1 - d.T0) * k / 80.0) for k in range(81)]
            lines.append(np.array([[p.X, p.Y, p.Z] for p in pts]))
    return np.array(tris), lines


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    tris, lines = load(sys.argv[1])
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n = n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
    light = np.array([0.4, -0.5, 0.75])
    light = light / np.linalg.norm(light)
    shade = 0.5 + 0.45 * np.abs(n @ light)
    cols = np.stack([shade, shade, shade, np.ones_like(shade)], axis=1)
    lo = tris.reshape(-1, 3).min(axis=0)
    hi = tris.reshape(-1, 3).max(axis=0)
    print('triangles', len(tris), 'curves', len(lines))
    print('bbox min', np.round(lo, 1), 'max', np.round(hi, 1))
    for name, (elev, azim) in VIEWS.items():
        fig = plt.figure(figsize=(12, 10), dpi=130)
        ax = fig.add_subplot(111, projection='3d')
        ax.set_proj_type('ortho')
        ax.add_collection3d(Poly3DCollection(tris, facecolors=cols, edgecolors='none'))
        if lines:
            ax.add_collection3d(Line3DCollection(lines, colors='#c0392b', linewidths=0.4))
        ax.set_xlim(lo[0], hi[0])
        ax.set_ylim(lo[1], hi[1])
        ax.set_zlim(lo[2], max(hi[2], lo[2] + 1))
        ax.set_box_aspect((hi[0] - lo[0], hi[1] - lo[1], max(hi[2] - lo[2], 1.0)))
        ax.view_init(elev=elev, azim=azim)
        ax.set_axis_off()
        path = os.path.join(out, 'preview_' + name + '.png')
        fig.savefig(path, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        print('saved', path)


if __name__ == '__main__':
    main()
