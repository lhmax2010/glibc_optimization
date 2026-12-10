#!/bin/sh
# Execute in the private, root-owned trial directory on the original runtime.
set -eu
umask 077
cd /var/lib/glibc-trial
. ./manifest.sh
test "$(id -u)" = 0
test "$(stat -Lc '%u:%a' .)" = 0:700
rpm -q --dump glibc > installed.dump
rpm -qp --dump original.rpm > supplied.dump
same_file installed.dump supplied.dump
rpm -q --qf '%{NAME} %{ARCH} %{VERSION}-%{RELEASE} %{VCS}\n' glibc > installed.id
rpm -qp --qf '%{NAME} %{ARCH} %{VERSION}-%{RELEASE} %{VCS}\n' original.rpm > supplied.id
same_file installed.id supplied.id
sha256sum -c transfer.sha256
rpm -ql glibc > all.paths
b=/usr/.glibc-trial-rollback
test ! -e "$b" && test ! -L "$b"
mkdir -m 700 "$b" "$b/stock" "$b/ready"
: > existing.paths
: > absent.paths
while IFS= read -r f; do
    case "$f" in /*) ;; *) exit 11;; esac
    if [ -e "$f" ] || [ -L "$f" ]; then
        echo "${f#/}" >> existing.paths
    else
        echo "$f" >> absent.paths
    fi
done < all.paths
same_file absent.paths expected-absent.paths
# Keep directories, symlink targets, ownership, access-control labels and
# original hard links; never descend into unrelated directories.
tar -C / --numeric-owner --no-recursion --xattrs --acls -cpf "$PWD/stock.tar" -T "$PWD/existing.paths"
tar -C "$b/stock" --numeric-owner --xattrs --acls -xpf "$PWD/stock.tar"
cp -al "$b/stock/." "$b/ready/"
# Hash link text separately; sha256sum on a symlink would follow it.
manifest / > before.sha256
manifest "$b/stock" > backup.sha256
same_file before.sha256 backup.sha256
while IFS= read -r f; do
    test -f "$f" || test -L "$f"
    test "$(stat -c '%d' "$(dirname "$f")")" = "$(stat -c '%d' "$b/ready$(dirname "$f")")"
    test "$(stat -c '%d:%i' "$b/stock$f")" = "$(stat -c '%d:%i' "$b/ready$f")"
done < paths
sync
