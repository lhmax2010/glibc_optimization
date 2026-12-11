"""Collect exactly three private snapshots using a caller-supplied transport."""
import argparse
from pathlib import Path
import os
import subprocess
import time

from tv_capture_summary import analyze
import json


def run(args):
    if not args.capture or args.interval<=0:
        raise ValueError('supply a capture command and a positive interval')
    os.umask(0o077)
    if args.scenario=='ott':
        prompt='Start the reference OTT stream. Enter READY once playback is stable: '
    else:
        prompt='Confirm the idle window has elapsed and playback is stopped. Enter READY: '
    if input(prompt).strip()!='READY':
        raise SystemExit('capture cancelled')
    args.output.mkdir(mode=0o700,parents=True,exist_ok=False)
    paths=[]
    for number in range(1,4):
        start=time.monotonic()
        path=args.output/f'{number}.capture'
        with path.open('xb') as stream, (args.output/f'{number}.stderr').open('xb') as error:
            subprocess.run(args.capture,stdout=stream,stderr=error,timeout=args.timeout,check=True)
        paths.append(path)
        if number<3:
            time.sleep(max(0,args.interval-(time.monotonic()-start)))
    (args.output/'summary.json').write_text(json.dumps(analyze(paths),indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--interval',type=float,default=30)
    parser.add_argument('--timeout',type=float,default=90)
    parser.add_argument('scenario',choices=('idle','ott'))
    parser.add_argument('output',type=Path)
    parser.add_argument('capture',nargs=argparse.REMAINDER,help='Command that emits one tv_capture.sh stream')
    a=parser.parse_args()
    if a.capture[:1]==['--']:
        a.capture=a.capture[1:]
    run(a)
