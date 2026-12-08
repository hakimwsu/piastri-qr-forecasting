"""Reproduce the self-contained notebook in a fresh working folder, offline."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sys

import nbformat
from nbclient import NotebookClient


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, help='New empty folder for this run.')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    source = root / 'notebooks/MATH420_Piastri_Final_Project.ipynb'
    run_dir = args.output_dir or root / '.reproduction' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    run_dir = run_dir.resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    if any(run_dir.iterdir()):
        raise SystemExit('Choose a new empty output directory.')
    target = run_dir / source.name
    shutil.copy2(source, target)
    initial_files = [p.name for p in run_dir.iterdir()]
    notebook = nbformat.read(target, as_version=4)
    client = NotebookClient(notebook, timeout=240, kernel_name='python3',
                            resources={'metadata': {'path': str(run_dir)}},
                            allow_errors=False, record_timing=False)
    # Use this command's Python environment, regardless of other installed kernels.
    km = client.create_kernel_manager()
    km.kernel_spec.argv = [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}']
    executed = client.execute()
    nbformat.validate(executed)
    codes = [c for c in executed.cells if c.cell_type == 'code']
    errors = [o for c in codes for o in c.outputs if o.output_type == 'error']
    inline = sum('image/png' in o.get('data', {}) for c in codes for o in c.outputs)
    summary_file = run_dir / 'math420_notebook_outputs/FINAL_RESULTS.json'
    summary = json.loads(summary_file.read_text(encoding='utf-8'))
    metrics = {row['predictor']: row for row in summary['abu_position_metrics']}
    if not (len(codes) == 44 and all(c.execution_count is not None for c in codes)
            and not errors and inline == 17):
        raise RuntimeError('Unexpected notebook execution state.')
    if abs(metrics['QR']['MAE_positions'] - 60/22) > 1e-10:
        raise RuntimeError('Abu Dhabi frozen-model result differs from the report.')
    if abs(metrics['grid']['MAE_positions'] - 58/22) > 1e-10:
        raise RuntimeError('Abu Dhabi baseline result differs from the report.')
    if (summary['abu_conditional_accepted_n'] != 0
            or summary['abu_conditional_MAE_seconds'] is not None
            or summary['qatar_evidence']['lap_experiment']['formal_accepted_n'] is not None
            or summary['qatar_evidence']['lap_experiment']['formal_metrics'] is not None
            or summary['forecasts_refit_after_outcomes'] is not False):
        raise RuntimeError('Evidence-status or frozen-model preservation check failed.')
    exported = list((run_dir / 'math420_notebook_outputs/figures').rglob('*.png'))
    if len(exported) != 17:
        raise RuntimeError('Expected all 17 graph exports.')
    nbformat.write(executed, target)
    record = {'status': 'passed', 'python': sys.version.split()[0],
              'initial_files': initial_files, 'executed_code_cells': len(codes),
              'inline_graphs': inline, 'exported_png_graphs': len(exported),
              'error_outputs': 0, 'network_or_login_required': False,
              'notebook_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
              'scientific_result_checks': 'passed'}
    (run_dir / 'execution_validation.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    print(json.dumps(record, indent=2))
    print('Reproduced files:', run_dir)


if __name__ == '__main__':
    main()
