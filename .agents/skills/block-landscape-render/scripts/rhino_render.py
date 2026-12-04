# -*- coding: utf-8 -*-
'''Rhino 8 render script for the block-landscape-render Skill.

Open a fresh copy of the project model before running this script in Rhino 8.
The default CONFIG reproduces the daylight view in the project records.
Set a new run ID when repeating a run to preserve prior PNGs and reports.
The renderer creates temporary surfaces in the open copy; close without saving.
'''
import json
import os
import datetime

import System.Drawing as sd
import Rhino
import scriptcontext as sc

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'examples', 'output')
CONFIG = {
    'out_dir': OUT,
    'run_id': 't1-daylight-v3',
    'camera': (440.0, -580.0, 505.0),
    'target': (13.0, -74.0, 32.0),
    'lens_mm': 38.0,
    'use_model_perspective': True,
    'size': (1280, 880),
    'layers': {
        u'\u56fe\u5c4201': (217, 207, 188),
        u'\u56fe\u5c4202': (145, 140, 132),
        u'\u56fe\u5c4203': (155, 153, 145),
        u'\u56fe\u5c4204': (155, 153, 145),
        u'\u56fe\u5c4205': (111, 159, 175),
        u'\u56fe\u5c42 02': (162, 155, 146),
    },
    'ground_layers': [u'\u56fe\u5c4205', u'\u56fe\u5c42 02'],
    'sun': (135.0, 55.0),
}
def stop(msg):
    raise SystemExit('STOP: ' + msg)


def check_config():
    if not CONFIG['layers']:
        stop('CONFIG["layers"] is empty. Fill the confirmed layer-material table first.')
    if tuple(CONFIG['camera']) == tuple(CONFIG['target']):
        stop('camera position is not set.')
    if not os.path.isdir(CONFIG['out_dir']):
        os.makedirs(CONFIG['out_dir'])


def find_layer(name):
    layers = [layer for layer in sc.doc.Layers if not layer.IsDeleted]
    layer = next((item for item in layers if item.Name == name), None)
    if layer is None:
        stop('missing layer {!r}; available: {!r}'.format(name, [item.Name for item in layers]))
    return layer


def paint_layers():
    for name, rgb in CONFIG['layers'].items():
        layer = find_layer(name)
        mat = Rhino.DocObjects.Material()
        mat.Name = 'mat_' + name
        mat.DiffuseColor = sd.Color.FromArgb(rgb[0], rgb[1], rgb[2])
        idx = sc.doc.Materials.Add(mat)
        layer.Color = mat.DiffuseColor
        layer.RenderMaterialIndex = idx
        sc.doc.Layers.Modify(layer, layer.Index, True)


def make_ground():
    tol = sc.doc.ModelAbsoluteTolerance
    made = 0
    for name in CONFIG['ground_layers']:
        layer = find_layer(name)
        for obj in list(sc.doc.Objects.FindByLayer(layer)):
            crv = obj.Geometry
            if not isinstance(crv, Rhino.Geometry.Curve):
                continue
            if not (crv.IsClosed and crv.IsPlanar()):
                continue
            for brep in (Rhino.Geometry.Brep.CreatePlanarBreps(crv, tol) or []):
                if name == u'\u56fe\u5c4205':
                    brep.Transform(Rhino.Geometry.Transform.Translation(0, 0, 0.03))
                attrs = obj.Attributes.Duplicate()
                attrs.MaterialSource = Rhino.DocObjects.ObjectMaterialSource.MaterialFromLayer
                sc.doc.Objects.AddBrep(brep, attrs)
                made += 1
    return made


def set_camera():
    view = sc.doc.Views.ActiveView
    vp = view.ActiveViewport
    if CONFIG['use_model_perspective']:
        vp = next(v.ActiveViewport for v in sc.doc.Views.GetViewList(True, False)
                  if v.ActiveViewport.Name == 'Perspective')
        sc.doc.Views.ActiveView = vp.ParentView
        if 'frame_applied' not in CONFIG:
            bounds = Rhino.Geometry.BoundingBox.Empty
            for obj in sc.doc.Objects:
                if isinstance(obj.Geometry, (Rhino.Geometry.Brep, Rhino.Geometry.Extrusion, Rhino.Geometry.Mesh)):
                    bounds.Union(obj.Geometry.GetBoundingBox(True))
            if not bounds.IsValid:
                stop('no renderable geometry to frame')
            bounds.Inflate(28.0)
            if not vp.ZoomBoundingBox(bounds):
                stop('could not frame the full street block')
            CONFIG['frame_applied'] = True
        CONFIG['camera'] = tuple(getattr(vp.CameraLocation, axis) for axis in 'XYZ')
        CONFIG['target'] = tuple(getattr(vp.CameraTarget, axis) for axis in 'XYZ')
        CONFIG['lens_mm'] = vp.Camera35mmLensLength
        return
    vp.SetProjection(Rhino.Display.DefinedViewportProjection.Perspective, 'Perspective', False)
    target = Rhino.Geometry.Point3d(*CONFIG['target'])
    camera = Rhino.Geometry.Point3d(*CONFIG['camera'])
    vp.SetCameraLocations(target, camera)
    vp.Camera35mmLensLength = CONFIG['lens_mm']
    view.Redraw()


def render(path):
    st = sc.doc.RenderSettings
    st.UseViewportSize = False
    st.ImageSize = sd.Size(CONFIG['size'][0], CONFIG['size'][1])
    sc.doc.RenderSettings = st
    sun = sc.doc.Lights.Sun
    sun.ManualControlOn = True
    sun.Azimuth, sun.Altitude = CONFIG['sun']
    sun.Enabled = True
    Rhino.RhinoApp.RunScript('_-Render', False)
    Rhino.RhinoApp.RunScript('_-SaveRenderWindowAs "%s"' % path, False)
    Rhino.RhinoApp.RunScript('_-CloseRenderWindow', False)


def main():
    check_config()
    png = os.path.join(CONFIG['out_dir'], CONFIG['run_id'] + '.png')
    if os.path.exists(png):
        stop('output exists, change run_id instead of overwriting: ' + png)
    paint_layers()
    ground = make_ground()
    set_camera()
    render(png)
    ok = os.path.exists(png) and os.path.getsize(png) > 0
    record = {
        'run_id': CONFIG['run_id'],
        'time': datetime.datetime.now().isoformat(),
        'rhino_version': str(Rhino.RhinoApp.Version),
        'model': sc.doc.Path,
        'config': CONFIG,
        'ground_surfaces_added': ground,
        'png': png,
        'png_exists': ok,
    }
    import io
    with io.open(os.path.join(CONFIG['out_dir'], CONFIG['run_id'] + '.json'), 'w', encoding='utf-8') as f:
        json.dump(record, f, ensure_ascii=True, indent=2, default=str)
    print('DONE' if ok else 'FAILED: PNG not found', png)


if __name__ == '__main__':
    main()
