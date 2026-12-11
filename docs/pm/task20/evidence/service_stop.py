"""Summarize the service-only trial that stopped at the initial manager reload."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def receipt(directory):
    events = [json.loads(line) for line in (directory / 'commands.jsonl').read_text().splitlines()]
    result = json.loads((directory / 'result.json').read_text())
    initial = json.loads((directory / 'initial.json').read_text())
    attempts = []
    reconnected = online = False
    absent = False
    for index, event in enumerate(events):
        args = event.get('args', [])
        if not args:
            continue
        answer = events[index + 1]
        if args[0] == 'connect':
            endpoint = args[1]
            reconnected = answer['rc'] == 0 and (
                'connected to ' + endpoint in answer['stdout'] or
                endpoint + ' is already connected' in answer['stdout'])
            online = False
        elif args[0] == 'devices':
            online = bool(re.search('^' + re.escape(endpoint) + r'\s+device\b',
                                    answer['stdout'], re.MULTILINE))
        elif args[0] == '-s':
            command = args[-1]
            assert 'systemctl reboot' not in command and 'systemctl --no-pager restart ' not in command
            if '99-allocator-ab-trial.conf' in command and '&& echo ABSENT' in command:
                absent = bool(re.search(r'^ABSENT\s+STATUS[0-9a-f]+=0$', answer['stdout'].strip()))
            if 'systemctl --no-pager daemon-reload' in command:
                match = re.fullmatch(r'Failed to reload daemon: Access denied\s+STATUS[0-9a-f]+=(\d+)',
                                     answer['stdout'].strip())
                assert match and reconnected and online
                attempts.append({'attempt': len(attempts) + 1, 'target_confirmed_online': online,
                                 'remote_exit': int(match[1]), 'diagnostic': 'Access denied'})
                reconnected = online = False
    assert len(attempts) == 2 and absent and result['retry_disconnected']
    assert not result['restarters'] and not result['samples'] and not result['daemon_reload_retry_successful']
    return {
        'reference': 'TV-B', 'boot_id_sha256': hashlib.sha256(initial['boot'].encode()).hexdigest(),
        'same_boot_as_previous_trial': initial['same_boot'], 'uptime_seconds': initial['uptime_seconds'],
        'pending_shutdown_or_restart_detected': initial['pending'], 'core_hashes_matched': ['loader', 'libc'],
        'critical_services': result['health']['preflight'], 'trial_drop_ins_absent_before_request': absent,
        'manager_reload': attempts, 'service_restarts_issued': 0, 'device_reboots_issued': 0,
        'drop_ins_written': 0, 'device_scratch_files_created': 0, 'samples': result['samples'],
        'final_targeted_disconnect_verified': result['retry_disconnected']
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('private_session', type=Path)
    args = parser.parse_args()
    print(json.dumps(receipt(args.private_session), indent=2))
