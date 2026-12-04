"""Run T3, then T1 and T2 on a fresh copy of the project model in Rhino 8."""
import hashlib
import os
import runpy

import Rhino
import scriptcontext as sc

MODEL_SHA256 = '214c76c281d0f10e4d07daf2a70eabdc3b2acac6d587514127906278fc93663b'


def verify_copy(root):
    model = sc.doc.Path
    source = os.path.join(root, 'examples', 'input', 'block-model.3dm')
    if not model or not os.path.isfile(model) or os.path.normcase(os.path.abspath(model)) == os.path.normcase(source):
        raise RuntimeError('Open a fresh copy of the input 3DM before running the tests.')
    checksum = hashlib.sha256()
    with open(model, 'rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            checksum.update(block)
    if checksum.hexdigest() != MODEL_SHA256 or sc.doc.Modified:
        raise RuntimeError('The active 3DM must be an unmodified copy of the project model.')


def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    runtime = runpy.run_path(os.path.join(folder, 'rhino_render.py'))
    config = runtime['CONFIG']
    root = os.path.dirname(os.path.dirname(config['out_dir']))
    verify_copy(root)

    original_layers = config['layers']
    config['layers'] = {}
    try:
        runtime['main']()
        raise AssertionError('T3 continued without the material table')
    except SystemExit as exc:
        if 'CONFIG["layers"] is empty' not in str(exc):
            raise
        print('T3 PASS: {}'.format(exc))
    finally:
        config['layers'] = original_layers

    runtime['main']()
    config.update(run_id='t2-afternoon-v3', sun=(225.0, 24.0), ground_layers=[])
    runtime['main']()


if __name__ == '__main__':
    main()
