# Read the program header prefix of each mapped shared library. The host
# rejects truncated program tables and mismatching inode numbers.
awk '/^[[:xdigit:]]+-[[:xdigit:]]+ / && $6 ~ /^\// && $6 ~ /\.so([.]|$)/ && NF == 6 {print $6}' /proc/[0-9]*/maps 2>/dev/null |
sort -u | while IFS= read -r file; do
    [ -f "$file" ] && [ -r "$file" ] || continue
    identity=$(stat -Lc '%D %i' "$file") || continue
    echo "%ELF $identity $file"
    dd if="$file" bs=4096 count=1 2>/dev/null | base64
    echo %END_ELF
done
echo %SYSTEM_LIBC_COMMENT
if command -v readelf >/dev/null 2>&1; then
    for f in /lib/libc.so.6 /usr/lib/libc.so.6; do
        [ -f "$f" ] || continue
        readelf -p .comment "$f" 2>/dev/null || :
        break
    done
fi
echo %END_COMMENT
