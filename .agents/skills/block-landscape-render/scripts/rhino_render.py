'''Rhino 8 render script for the block-landscape-render Skill.

STATUS: UNTESTED DRAFT. It has not been run in Rhino yet. Some RhinoCommon
calls may need fixing on the first run; record every fix in tests/test-log.md.

How to use (Rhino 8, Script Editor, Python 3):
1. Open a COPY of the .3dm. Never run this on the original file.
2. Fill CONFIG below from the author-confirmed tables in references/.
3. Run once per fresh copy (ground surfaces are added to the document).
4. The PNG and a run record (.json) are written to CONFIG["out_dir"].
'''
import json
import os
import datetime

import System.Drawing as sd
import Rhino
import scriptcontext as sc

CONFIG = {
    'out_dir': r'C:\renders',
    'run_id': 'run-01',
    'camera': (0.0, 0.0, 0.0),
    'target': (13.0, -74.0, 0.0),
    'lens_mm': 35.0,
    'size': (2400, 1600),
    'layers': {},
    'ground_layers': [],
}
# layers: {'layer name': (R, G, B)} from references/layer-material-table.md
# camera: TODO, must be chosen and checked by the author (references/cameras.md)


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
    layer = sc.doc.Layers.FindName(name)
    if layer is None:
        stop('layer not found in the model: ' + name)
    return layer


def paint_layers():
    for name, rgb in CONFIG['layers'].items():
        layer = find_layer(name)
        mat = Rhino.DocObjects.Material()
        mat.Name = 'mat_' + name
        mat.DiffuseColor = sd.Color.FromArgb(rgb[0], rgb[1], rgb[2])
        idx = sc.doc.Materials.Add(mat)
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
                sc.doc.Objects.AddBrep(brep, obj.Attributes.Duplicate())
                made += 1
    return made


def set_camera():
    view = sc.doc.Views.ActiveView
    vp = view.ActiveViewport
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
    with open(os.path.join(CONFIG['out_dir'], CONFIG['run_id'] + '.json'), 'w') as f:
        json.dump(record, f, ensure_ascii=False, indent=2, default=str)
    print('DONE' if ok else 'FAILED: PNG not found', png)


main()
