"""Verify distributed research materials; this is not a solver validation."""
from pathlib import Path
import argparse
import hashlib
import json
import sys


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assets-dir', type=Path, help='Directory containing downloaded Release assets')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root/'data/materials-manifest.json').read_text(encoding='utf-8'))
    checked = 0
    errors = []
    for record in manifest['copied_originals']:
        if record['distribution'] != 'repository':
            continue
        path = root/record['path']
        if not path.is_file() or sha256(path) != record['sha256']:
            errors.append(record['path'])
        checked += 1
    if args.assets_dir:
        for record in manifest['release_assets']:
            path = args.assets_dir/record['name']
            if not path.is_file() or path.stat().st_size != record['bytes'] or sha256(path) != record['sha256']:
                errors.append(record['name'])
            checked += 1
    print(json.dumps({'checked_original_materials': checked, 'mismatches': errors}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
