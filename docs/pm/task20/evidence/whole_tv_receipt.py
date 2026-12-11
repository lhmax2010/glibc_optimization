"""Extract the public whole-TV trial receipt from locally retained measurements."""
import argparse
import json
from pathlib import Path
import re
import sys


def verify_captures(session, events, samples, aliases, cohorts):
    # Validate the summary against the returned smaps stream and both MainPID reads.
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'task19/evidence'))
    from tv_capture_summary import analyze, read

    outputs = {}
    for i, event in enumerate(events):
        args = event.get('args', [])
        if args and 'COVERAGE %s' in args[-1]:
            response = events[i + 1].get('stdout', '').replace('\r', '').strip()
            stream, trailer, status = response.rpartition('\nSTATUS')
            if trailer and status.endswith('=0'):
                outputs[stream.rstrip()] = i

    for label, summaries in samples.items():
        cohort = cohorts[label.split('-')[-1]]
        paths = [session / f'{label}-{i}.capture' for i in range(len(summaries))]
        for path, summary, independent in zip(paths, summaries, analyze(paths)):
            assert summary['system_pss_kib'] == independent['totals']['pss_kib']
            assert all(summary[k] == independent[k] for k in ('read', 'attempted', 'nonempty', 'sweep'))
            assert summary['between'] == independent['between_sweeps']
            i = outputs[path.read_text().strip()]
            process_rows = {p[0]: p for p in read(path)['processes']}
            observed = set()
            for n in range(len(cohort)):
                before = i - 2 * (len(cohort) - n)
                after = i + 2 * (n + 1)
                command = events[before]['args'][-1]
                unit = re.search(r'show -p MainPID ([^ ]+) \|', command)[1]
                assert 'show -p MainPID ' + unit + ' |' in events[after]['args'][-1]
                identities = [tuple(map(int, events[j + 1]['stdout'].splitlines()[0].split()))
                              for j in (before, after)]
                pid, start = identities[0]
                assert identities[0] == identities[1]
                proc = process_rows[pid]
                assert proc[1] == start and proc[2] > 0
                assert summary['selected'][aliases[unit]] == {'pss_kib': proc[4], 'private_dirty_kib': proc[5]}
                observed.add(aliases[unit])
            assert observed == set(cohort)


def extract(session):
    def load(name):
        return json.loads((session / name).read_text())

    trial = load('result.json')
    initial = load('initial.json')
    events = [json.loads(line) for line in (session / 'commands.jsonl').read_text().splitlines()]
    commands = [e['args'] for e in events if 'args' in e]
    endpoint = commands[0][1]
    assert all(cmd[:2] == ['-s', endpoint] or cmd == ['connect', endpoint] for cmd in commands)
    assert all(cmd[3] == endpoint for cmd in commands if cmd[:2] == ['-s', endpoint] and cmd[2] in ('connect', 'disconnect'))

    unselected_connects = []
    transport_log = session / 'host-connect.jsonl'
    if transport_log.exists():
        for line in transport_log.read_text().splitlines():
            record = json.loads(line)
            assert record['args'] == ['connect', endpoint]
            out = record.get('stdout', '')
            unselected_connects.append({'phase': record['phase'], 'poll': record['poll'],
                                        'connection_established': record.get('rc') == 0 and (
                                            'connected to ' + endpoint in out or
                                            endpoint + ' is already connected' in out)})

    checks = []
    connection_results = []
    for position, event in enumerate(events):
        args = event.get('args', [])
        if args[2:3] != ['connect'] and args != ['connect', endpoint]:
            continue
        response = events[position + 1]
        diagnostic = (response.get('stdout', '') + response.get('stderr', '')).lower()
        if 'target not found' in diagnostic or 'serial number' in diagnostic and 'wrong' in diagnostic:
            outcome = 'target unavailable to SDB selector'
        elif response.get('rc') == 0 and ('connected to ' in diagnostic or 'is already connected' in diagnostic):
            outcome = 'connected'
        else:
            outcome = 'connection not confirmed'
        connection_results.append({'elapsed_seconds': round(event['time'] - events[0]['time'], 1),
                                   'outcome': outcome})
    for i, event in enumerate(events):
        args = event.get('args', [])
        if args[2:] == ['shell', 'id']:
            response = events[i + 1]
            match = re.search(r'(?:^|\s)uid=(\d+)\b', response.get('stdout', ''))
            if response.get('rc') == 0 and match:
                checks.append(int(match[1]))

    boots = []
    for record in trial.get('boots', []):
        changed = 'new_id' in record and record['old_id'] != record['new_id']
        boots.append({
            'phase': record['phase'],
            'scheduled_connection_checks': record['tries'],
            'boot_change_verified': changed,
            'seconds_to_verified_boot': record.get('seconds_to_new_boot'),
            ('idle_health_verified' if 'environment_checks' in trial else 'eight_critical_services_verified'):
                record.get('critical_roles_verified', False)
        })

    aliases = json.loads((session.parent / 'reference-b/service-map.json').read_text())['selected']
    phase = None
    first_health_read = None
    phases = iter(boots)
    for position, event in enumerate(events):
        args = event.get('args', [])
        if args[2:] == ['shell', 'reboot']:
            phase = next(phases)
            first_health_read = None
        if phase is None or args[2:3] != ['shell'] or 'list-units --all --type=service' not in args[-1]:
            continue
        response = events[position + 1].get('stdout', '')
        if not re.search(r'STATUS[0-9a-f]+=0\s*$', response):
            continue
        states = {}
        for line in response.splitlines():
            fields = line.split()
            if len(fields) >= 4 and fields[0] in aliases:
                states[aliases[fields[0]]] = fields[2:4]
        if states:
            if first_health_read is None:
                first_health_read = event['time']
            phase['health_reads'] = phase.get('health_reads', 0) + 1
            phase['seconds_between_first_and_last_health_read'] = round(event['time'] - first_health_read, 1)
            phase['last_selected_service_states'] = states

    receipt = {
        'reference': 'TV-B',
        'method': 'whole-TV reboot',
        'entry_uptime_seconds': initial['uptime_seconds'],
        'pending_shutdown_at_entry': initial['pending'],
        'entry_loader_and_libc_match': trial.get('entry_core_match', False),
        'entry_trial_drop_ins_absent': trial.get('entry_drop_ins_absent', False),
        'all_device_commands_serial_selected': True,
        'host_connect_exception': unselected_connects,
        'shell_uids_in_order': checks,
        'connection_results': connection_results,
        'reboot_commands_issued': commands.count(['-s', endpoint, 'shell', 'reboot']),
        'boots': boots,
        'service_checks': trial['health'],
        'operator_confirmations': trial.get('manual', []),
        'samples': trial.get('samples', {}),
        'verified_off_environment': trial.get('off_environment_verified', False),
        'verified_stock_environment_and_sources': trial.get('stock_environment_verified', False)
            or trial.get('rollback_verified', False) and trial.get('applied', False),
        'configuration_write_attempted': trial.get('apply_attempt', False),
        'experimental_drop_ins_removed': trial.get('drop_ins_removed'),
        'created_device_scratch': trial.get('scratch_created', False),
        'scratch_removal_verified': trial.get('scratch_removed'),
        'ordinary_privileges_verified': trial['ordinary_verified'],
        'targeted_disconnect_verified': trial['disconnected'],
        'session_seconds': trial['session_seconds']
    }
    if 'environment_checks' in trial:
        receipt['stock_source'] = 'existing stock boot'
        receipt['selected_services'] = {'idle': ['S02', 'S03'], 'ott': ['S01', 'S02', 'S03']}
        receipt['environment_checks'] = trial['environment_checks']
        for phase_scene, samples in receipt['samples'].items():
            scene = phase_scene.split('-')[-1]
            assert len(samples) == 3
            assert all(sorted(s['selected']) == receipt['selected_services'][scene] for s in samples)
        verify_captures(session, events, receipt['samples'], aliases, receipt['selected_services'])
        receipt['verified_off_environment'] = all(
            trial['environment_checks'].get('off-' + scene) == selected
            for scene, selected in receipt['selected_services'].items())
        receipt['verified_stock_environment_and_sources'] = all(
            trial['environment_checks'].get('restored-' + scene) == selected
            for scene, selected in receipt['selected_services'].items())
        receipt['rollback_verified'] = trial.get('rollback_verified')
        receipt['completed'] = trial.get('completed', False)
        if trial.get('paused_for_operator'):
            receipt['awaiting_operator_ready'] = trial['paused_for_operator']
    if trial.get('stop'):
        reasons = {
            'no_verified_boot_within_six_minutes', 'critical_roles_not_running_after_boot',
            'unexpected_system_reboot', 'reboot_rejected', 'operator_window_expired',
            'insufficient_remaining_window', 'stock_environment_differs',
            'selected_process_changed_during_capture', 'device_command_failed', 'ott_service_check_failed',
            'selected_service_inactive', 'critical_service_inactive'
        }
        receipt['stop'] = trial['stop'] if trial['stop'] in reasons else 'measurement_check_failed'
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('private_session', type=Path)
    args = parser.parse_args()
    print(json.dumps(extract(args.private_session), indent=2))
