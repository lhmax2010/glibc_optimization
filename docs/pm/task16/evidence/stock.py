"""Collect two stock boot controls and one stock memory/domain snapshot."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
PM = HERE.parents[1]
sys.path.insert(0, str(PM / 'task15/evidence'))
from transport import Board

def services(b):
    return b.shell('systemctl list-units --all --type=service --no-legend --no-pager --plain')

def failed(b):
    return sorted(line.split()[0] for line in b.shell(
        'systemctl list-units --failed --no-legend --no-pager --plain').splitlines() if line.strip())

def stock(endpoint, reg, out):
    with Board(endpoint, reg, out / 'stock-session') as board:
        board.root(True)
        for seq in (0, 1, 2):
            if seq:
                board.reboot()
                board.root(True)
            assert board.shell("rpm -q --qf '%{VERSION}-%{RELEASE}' glibc") == '2.40-1.14'
            board.shell('test ! -e /etc/glibc-shared-relro.conf && test ! -e /var/lib/glibc-trial')
            (out / f'units-{seq}').write_text(services(board))
            (out / f'failed-{seq}.json').write_text(json.dumps(failed(board)))
            board.shell('systemctl list-units --all --no-pager --plain; ps -eo pid,uid,comm,args',dest=out/f'inventory-{seq}')
        board.shell((HERE/'snapshot.sh').read_text(),240,out/'stock.smaps')
        board.shell((PM/'task13/evidence/headers.sh').read_text(),180,out/'stock.headers')
        (out/'stock-ok').write_text('Stock package verified on two distinct subsequent boots.\n')

if __name__=='__main__':
    stock(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
