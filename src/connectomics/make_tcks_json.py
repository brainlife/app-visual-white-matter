#!/usr/bin/env python3
"""Write <output>/tcks.json for the bundles in <output>/tcks/ (neuro/tcks format).

One entry per .tck file: {"name": "<name>", "filename": "<name>.tck",
"nfibers": <count from the MRtrix header, or null>}.
"""
import json
import os
import sys


def tck_count(path):
    """Streamline count from the MRtrix .tck header, or None if it has none."""
    with open(path, 'rb') as f:
        for line in f:
            line = line.decode('latin-1').strip()
            if line == 'END':
                break
            if line.startswith('count:'):
                try:
                    return int(line.split(':', 1)[1])
                except ValueError:
                    return None
    return None


def make_tcks_json(output_dir):
    tcks_dir = os.path.join(output_dir, 'tcks')
    entries = [{'name': f[:-len('.tck')], 'filename': f, 'nfibers': tck_count(os.path.join(tcks_dir, f))}
               for f in sorted(os.listdir(tcks_dir)) if f.endswith('.tck')]
    if not entries:
        sys.exit('no .tck files in ' + tcks_dir)
    with open(os.path.join(output_dir, 'tcks.json'), 'w') as f:
        json.dump(entries, f, indent=4)


if __name__ == '__main__':
    make_tcks_json(sys.argv[1] if len(sys.argv) > 1 else 'tracts')
