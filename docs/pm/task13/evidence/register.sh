echo %MODEL
tr -d '\000' </proc/device-tree/model
echo
echo %SERIAL
if [ -r /proc/device-tree/serial-number ]; then tr -d '\000' </proc/device-tree/serial-number; else sed -n '/^Serial/p' /proc/cpuinfo; fi
echo
echo %ARCH
uname -m
echo %KERNEL
uname -r
echo %IMAGE
cat /etc/os-release
for f in /etc/tizen-release /etc/info.ini /etc/tizen-build.conf /etc/image-id /etc/snapshot /etc/image-release; do [ ! -r "$f" ] || cat "$f"; done
echo %RPM
command -v rpm
rpm -q --qf '%{NAME} %{VERSION}-%{RELEASE} %{SOURCERPM}\n' glibc
rpm -q --qf '%{VCS}\n' glibc 2>/dev/null || :
echo %ROOT
awk '$2=="/"{print $3,$4}' /proc/mounts
df -kP /
echo %UPTIME
cat /proc/uptime
echo %PROCESSES
for d in /proc/[0-9]*; do
    [ -e "$d/exe" ] || continue
    echo "${d##*/} $(cat "$d/comm" 2>/dev/null) $(readlink "$d/exe" 2>/dev/null)"
done
echo %SERVICES
systemctl --no-pager --no-legend list-units --state=running --type=service 2>/dev/null
echo %CRYPTO
find /lib /usr/lib -maxdepth 3 -name "${reference_stem:?}*" -print 2>/dev/null
echo %END_REGISTER
