"""Verify distributed files, evidence hashes and saved scientific results."""
import ast
import base64
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile


def require(condition, message):
    if not condition:
        raise SystemExit('FAIL: ' + message)


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / 'PUBLIC_MANIFEST.json').read_text(encoding='utf-8'))
    for entry in manifest['files']:
        path = (root / entry['file']).resolve()
        require(path.is_relative_to(root) and path.is_file(), entry['file'] + ' missing')
        require(hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'],
                entry['file'] + ' byte mismatch')
    nb = json.loads((root / 'notebooks/MATH420_Piastri_Final_Project.ipynb').read_text(encoding='utf-8'))
    records = 0
    for cell in nb['cells']:
        source = ''.join(cell['source']) if isinstance(cell['source'], list) else cell['source']
        if cell['cell_type'] != 'code':
            continue
        for variable, hash_variable, manifest_name in [
                ('EMBEDDED_BUNDLE_BASE64', 'EMBEDDED_BUNDLE_SHA256', 'EMBEDDED_MANIFEST.json'),
                ('FINAL_BUNDLE_BASE64', 'FINAL_BUNDLE_SHA256', 'manifest.json')]:
            if variable + ' =' not in source:
                continue
            values = {node.targets[0].id: ast.literal_eval(node.value)
                      for node in ast.parse(source).body
                      if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                      and node.targets[0].id in (variable, hash_variable)}
            raw = base64.b64decode(values[variable])
            require(hashlib.sha256(raw).hexdigest() == values[hash_variable], 'archive digest')
            with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                for entry in json.loads(archive.read(manifest_name)):
                    raw_record = archive.read(entry['file'])
                    require(hashlib.sha256(raw_record).hexdigest() == entry['sha256'], entry['file'])
                    require(not re.search(r'[A-Za-z]:[\\/]+Users[\\/]', raw_record.decode('utf-8-sig')),
                            entry['file'] + ' contains a workstation path')
                    records += 1
    require(records == 40, 'expected 40 embedded records')
    codes = [c for c in nb['cells'] if c['cell_type'] == 'code']
    require(len(codes) == 44 and all(c['execution_count'] is not None for c in codes), 'saved execution counts')
    require(not any(o['output_type'] == 'error' for c in codes for o in c['outputs']), 'notebook error output')
    require(sum('image/png' in o.get('data', {}) for c in codes for o in c['outputs']) == 17, '17 inline graphs')
    result = json.loads((root / 'results/FINAL_RESULTS.json').read_text(encoding='utf-8'))
    metrics = {r['predictor']: r for r in result['abu_position_metrics']}
    require(abs(metrics['QR']['MAE_positions'] - 60/22) < 1e-10, 'QR ordinal MAE')
    require(abs(metrics['grid']['MAE_positions'] - 58/22) < 1e-10, 'grid ordinal MAE')
    require(result['abu_conditional_accepted_n'] == 0 and result['abu_conditional_MAE_seconds'] is None,
            'known scenario mismatch must have n=0 and null error')
    require(result['qatar_evidence']['lap_experiment']['formal_accepted_n'] is None,
            'unverified Qatar count must stay unknown')
    require(result['forecasts_refit_after_outcomes'] is False, 'no outcome refit')
    print(f"PASS: {len(manifest['files'])} file hashes, {records} embedded records, 44 executed cells, 17 graphs and final result checks.")


if __name__ == '__main__':
    main()
