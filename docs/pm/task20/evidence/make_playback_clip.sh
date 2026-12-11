#!/usr/bin/env bash
# Run in an empty private directory under the shared host build lock.
set -eu
set -o pipefail
FF=ffmpeg
"$FF" -version | sed -n '1p' > encoder.txt
"$FF" -hide_banner -nostats -n -filter_threads 1 \
  -f lavfi -i 'testsrc2=size=1920x1080:rate=30:duration=10' -an \
  -c:v libx264 -pix_fmt yuv420p -preset ultrafast -profile:v high -level:v 4.1 -threads:v 1 \
  -b:v 8M -minrate 8M -maxrate 8M -bufsize 16M -g 60 -keyint_min 60 -sc_threshold 0 \
  -x264-params 'cabac=1:8x8dct=1:nal-hrd=cbr:force-cfr=1:lookahead-threads=1:asm=0' \
  -map_metadata -1 -fflags +bitexact pattern.mp4
"$FF" -hide_banner -nostats -n -stream_loop 62 -i pattern.mp4 \
  -f lavfi -i 'sine=frequency=1000:sample_rate=48000:duration=630' -t 630 \
  -map 0:v -map 1:a -c:v copy -af volume=0.1 -c:a aac -ac 2 -b:a 128k -threads:a 1 \
  -flags:a +bitexact -map_metadata -1 -fflags +bitexact -movflags +faststart clip.mp4
"$FF" -hide_banner -ss 629 -i clip.mp4 -t 1 -f null - 2>&1 | tail -2
sha256sum clip.mp4 | tee clip.sha256
ls -l clip.mp4
