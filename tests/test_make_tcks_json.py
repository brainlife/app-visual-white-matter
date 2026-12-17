import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src', 'connectomics'))
from make_tcks_json import make_tcks_json


def write_tck(path, count):
    header = 'mrtrix tracks\ndatatype: Float32LE\n'
    if count is not None:
        header += 'count: {}\n'.format(count)
    header += 'file: . 0\nEND\n'
    with open(path, 'wb') as f:
        f.write(header.encode() + b'\x00' * 12)


def test_lists_each_bundle_with_its_count(tmp_path):
    (tmp_path / 'tcks').mkdir()
    write_tck(str(tmp_path / 'tcks' / 'Arc_R.tck'), 98)
    write_tck(str(tmp_path / 'tcks' / 'Arc_L.tck'), 120)
    make_tcks_json(str(tmp_path))
    assert json.loads((tmp_path / 'tcks.json').read_text()) == [
        {'name': 'Arc_L', 'filename': 'Arc_L.tck', 'nfibers': 120},
        {'name': 'Arc_R', 'filename': 'Arc_R.tck', 'nfibers': 98},
    ]


def test_unknown_count_is_null(tmp_path):
    (tmp_path / 'tcks').mkdir()
    write_tck(str(tmp_path / 'tcks' / 'UF_L.tck'), None)
    make_tcks_json(str(tmp_path))
    assert json.loads((tmp_path / 'tcks.json').read_text())[0]['nfibers'] is None


def test_no_bundles_fails_and_writes_nothing(tmp_path):
    (tmp_path / 'tcks').mkdir()
    with pytest.raises(SystemExit):
        make_tcks_json(str(tmp_path))
    assert not (tmp_path / 'tcks.json').exists()
