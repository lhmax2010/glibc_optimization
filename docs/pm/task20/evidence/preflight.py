"""Read the product identity and service baseline through an existing SDB server."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import time


def run(args):
    os.umask(0o077)
    base = args.private
    expected = json.loads((args.reference / 'image-reference.json').read_text())
    paths = dict(line.split(maxsplit=1) for line in
                 (args.reference / 'tv-stage/images').read_text().splitlines())
    archive = args.reference / 'tv-followup/result'
    recorded = dict(line.split() for line in (archive / 'digests').read_text().splitlines())
    assert len(expected) == 22 and recorded == expected and set(paths) == set(expected)
    build = (archive / 'build').read_text().strip()
    assert build.startswith('BUILD_ID=') and len(build.splitlines()) == 1
    archived_id = next(line for line in args.identity.read_text(errors='replace').splitlines()
                       if line.startswith('BUILD_ID='))
    def build_value(line):
        return line.split('=', 1)[1].strip().strip('"')
    assert build_value(archived_id) == build_value(build)
    start = time.time()
    base.mkdir(parents=True, exist_ok=True)
    receipt = {'archive_comparisons': len(expected), 'distinct_files': len(set(paths.values()))}

    def command(argv, timeout=60):
        listening = any(line.split()[1].endswith(':65F3') and line.split()[3] == '0A'
                        for table in ('tcp', 'tcp6')
                        for line in Path('/proc/net', table).read_text().splitlines()[1:])
        if not listening:
            raise RuntimeError('shared SDB server unavailable')
        result = subprocess.run(['sdb', *argv], capture_output=True, text=True, timeout=timeout)
        output = result.stdout.strip()
        with (base / 'commands.jsonl').open('a') as log:
            print(json.dumps(dict(time=time.time(), args=argv, rc=result.returncode,
                                  stdout=output, stderr=result.stderr)), file=log)
        return result.returncode, output

    def shell(script):
        rc, output = command(['-s', args.endpoint, 'shell', '(\n' + script + '\n); echo %RC=$?'], 120)
        output = output.replace('\r', '')
        if rc or not output.endswith('%RC=0'):
            raise RuntimeError('device read incomplete')
        return output[:-5].strip()

    try:
        rc, message = command(['connect', args.endpoint])
        connected = any(line.strip() in ('connected to ' + args.endpoint,
                                               args.endpoint + ' is already connected')
                        for line in message.splitlines())
        if rc or not connected:
            receipt['stop'] = 'targeted_connection_unavailable'
            return
        receipt['connected'] = True
        current = shell("grep '^BUILD_ID=' /etc/os-release")
        if not current.startswith('BUILD_ID=') or len(current.splitlines()) != 1:
            raise RuntimeError('invalid device build identifier')
        (base / 'build-id').write_text(build_value(current) + '\n')
        receipt['build_id_sha256'] = hashlib.sha256(build_value(current).encode()).hexdigest()
        receipt['build_matches'] = build_value(current) == build_value(build)
        output = shell('sha256sum ' + shlex.join(sorted(set(paths.values()))))
        actual = {name: digest for digest, name in (line.split(maxsplit=1) for line in output.splitlines())}
        receipt['file_matches'] = {alias: actual.get(path) == expected[alias] for alias, path in paths.items()}
        accepted = all(receipt['file_matches'][name] for name in ('loader', 'libc'))
        if not args.core_only:
            accepted = accepted and receipt['build_matches'] and all(receipt['file_matches'].values())
        if not accepted:
            receipt['stop'] = 'image_identity_mismatch'
            return
        for name, script in {
                'services': 'systemctl list-units --all --type=service --no-legend --no-pager --plain',
                'failed': 'systemctl list-units --failed --no-legend --no-pager --plain',
                'mounts': 'cat /proc/self/mountinfo',
                'credentials': 'id -u',
                'config-path': "for d in /etc/systemd/system /var/lib; do readlink -f \"$d\"; done",
                'path-access': 'for d in /etc/systemd/system /var/lib; do test -w "$d" && echo writable || echo unwritable; done',
                'boot': 'cat /proc/sys/kernel/random/boot_id'}.items():
            (base / name).write_text(shell(script)+'\n')
        receipt['service_baseline_collected'] = True
        receipt['failed_unit_count'] = len((base / 'failed').read_text().strip().splitlines())
    finally:
        if receipt.get('connected'):
            rc, _ = command(['disconnect', args.endpoint])
            status, devices = command(['devices'])
            receipt['targeted_disconnect'] = (rc == status == 0 and 'List of devices' in devices
                                              and args.endpoint not in devices)
        receipt['session_seconds'] = round(time.time() - start, 1)
        receipt['start_unix'] = start
        (base / 'preflight.json').write_text(json.dumps(receipt, indent=2)+'\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--core-only', action='store_true', help='Use loader and libc digests as the identity gate')
    p.add_argument('endpoint')
    p.add_argument('reference', type=Path)
    p.add_argument('identity', type=Path)
    p.add_argument('private', type=Path)
    run(p.parse_args())
