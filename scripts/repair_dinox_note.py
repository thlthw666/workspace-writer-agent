#!/usr/bin/env python3
import argparse
import subprocess
import sys


def run(cmd: list[str]) -> str:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit(f"command failed: {' '.join(cmd)}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
    return proc.stdout.strip()


def main() -> int:
    ap = argparse.ArgumentParser(
        description='Publish a repaired Dinox note into a target box and immediately read it back for acceptance.'
    )
    ap.add_argument('--title', required=True)
    ap.add_argument('--content-file', required=True)
    ap.add_argument('--target-box', required=True)
    ap.add_argument('--source-note-id', help='Original bad note id, only used for logging')
    args = ap.parse_args()

    create_cmd = [
        'dinox', 'note', 'create',
        '--title', args.title,
        '--content', f'@{args.content_file}',
        '--type', 'note',
        '--boxes', args.target_box,
    ]
    new_id = run(create_cmd).splitlines()[-1].strip()
    detail = run(['dinox', 'note', 'detail', new_id, '--offline'])

    if args.source_note_id:
        print(f'source_note_id: {args.source_note_id}')
    print(f'new_note_id: {new_id}')
    print(detail)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
