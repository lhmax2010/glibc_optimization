"""Publish aliased observations and the identity checks for the service-restart run."""
import argparse
import json
from pathlib import Path
import re


def summarize(directory):
    def read(name):
        return json.loads((directory / name).read_text())

    result = read('result.json')
    initial = read('initial.json')
    method = read('method.json')
    events = [json.loads(line) for line in (directory / 'commands.jsonl').read_text().splitlines()]
    aliases = json.loads((directory.parent / 'reference-b/service-map.json').read_text())['selected']
    connections = []
    restart_attempts = []
    absent_checks = 0
    selected_config_touched = False
    manager_reloaded = False
    for position, event in enumerate(events):
        args = event.get('args', [])
        if not args:
            continue
        if args[0] == 'connect':
            response = events[position + 1]
            assert response['rc'] == 0
            assert events[position + 2]['args'] == ['-s', args[1], 'shell', 'id']
            identity = events[position + 3]
            match = re.search(r'(?:^|\s)uid=(\d+)\b', identity['stdout'])
            assert match and identity['rc'] == 0
            connections.append({'first_shell_command': 'id', 'uid': int(match[1])})
        elif args[0] == '-s' and 'systemctl --no-pager restart ' in args[-1]:
            unit = re.search(r'systemctl --no-pager restart ([^ ]+) &&', args[-1])[1]
            response = events[position + 1]['stdout']
            exit_code = int(re.search(r'STATUS[0-9a-f]+=(\d+)\s*$', response)[1])
            restart_attempts.append({'service': aliases[unit], 'remote_exit': exit_code,
                                     'timeout_reported': 'timed out' in response.lower()})
        elif args[0] == '-s' and '99-allocator-ab-trial.conf' in args[-1] and '&& echo ABSENT' in args[-1]:
            if 'ABSENT' in events[position + 1]['stdout'].splitlines():
                absent_checks += 1
        elif args[0] == '-s' and 'CONFIG_OK' in args[-1]:
            selected_config_touched = True
        elif args[0] == '-s' and 'daemon-reload' in args[-1]:
            response = events[position + 1].get('stdout', '').splitlines()
            if 'RELOADED' in response:
                manager_reloaded = True
    assert method == 'service_restarts' and manager_reloaded
    receipt = {
        'reference': 'TV-B',
        'method': method,
        'connections': connections,
        'daemon_reload_succeeded': manager_reloaded,
        'restart_attempts': restart_attempts,
        'drop_in_absence_checks_passed': absent_checks,
        'configuration_command_issued': selected_config_touched,
        'uptime_at_entry_seconds': initial['uptime_seconds'],
        'pending_system_shutdown': initial['pending'],
        'same_boot_as_previous_service_trial': initial['same_boot'],
        'critical_services': result['health'],
        'verified_service_restarts': result['restarters'],
        'operator_confirmations': result['manual'],
        'samples': result['samples']
    }
    for key in ('apply_attempt', 'off_environment_verified', 'stock_environment_verified',
                'scratch_created', 'scratch_removed', 'removed', 'completed', 'recovery_needed',
                'recovery_verified', 'disconnected', 'session_seconds'):
        if key in result:
            receipt[key] = result[key]
    if result.get('stop'):
        # Device output and unit names stay in the command log.
        public_reasons = {
            'critical_service_inactive', 'device_command_failed', 'operator_window_expired',
            'manager_reload_failed', 'manager_reload_denied', 'restart_no_effect',
            'selected_process_changed_during_capture', 'uid_gate', 'insufficient_remaining_device_time'
        }
        receipt['stop'] = result['stop'] if result['stop'] in public_reasons else 'trial_check_failed'
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('private_session', type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.private_session), indent=2))
