#!/bin/sh
# Called by the Task 15 watchdog after replacing the original runtime.
set -eu
if test -f /etc/systemd/system/glibc-trial-cache-policy.service; then
    systemctl stop glibc-trial-cache-policy.service
fi
rm -f /etc/glibc-shared-relro.conf \
      /etc/systemd/system/multi-user.target.wants/glibc-trial-cache-policy.service \
      /etc/systemd/system/glibc-trial-cache-policy.service \
      /var/lib/glibc-trial/smack-additions
for directory in /run/shared-relro /run/shared-relro.preparing; do
    if test -d "$directory"; then
        find "$directory" -xdev -depth -delete
    fi
done
sync
# The subsequent reboot discards the volatile Smack grants.
