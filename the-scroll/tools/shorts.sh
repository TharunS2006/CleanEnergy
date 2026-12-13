#!/usr/bin/env bash
# Cuts three vertical 1080x1920 Shorts from the final film.
# Layout: blurred, darkened film as background, the 16:9 film centred, title on top, tag at the bottom.
set -e
IN=renders/the-scroll-1080p.mp4; OUT=renders/shorts; mkdir -p "$OUT"
FONT=$(ls /usr/share/fonts/opentype/inter/Inter-Black.otf 2>/dev/null || echo C:/Windows/Fonts/arialbd.ttf)
cut() { # name start duration top_line
  ffmpeg -hide_banner -loglevel error -y -ss "$2" -t "$3" -i "$IN" -filter_complex "
    [0:v]split=2[a][b];
    [a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg];
    [b]scale=1080:-2[fg];
    [bg][fg]overlay=(W-w)/2:(H-h)/2,
    drawtext=fontfile=$FONT:text='$4':fontcolor=white:fontsize=78:x=(w-text_w)/2:y=300:shadowcolor=black@0.7:shadowx=0:shadowy=3,
    drawtext=fontfile=$FONT:text='THE SCROLL  ·  full film on the channel':fontcolor=0x00E5FF:fontsize=40:x=(w-text_w)/2:y=1560,
    fade=t=in:st=0:d=0.4,fade=t=out:st=$(python3 -c "print($3-0.5)"):d=0.5[v];
    [0:a]loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($3-0.6)"):d=0.6[au]" \
    -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$OUT/$1.mp4"
  echo "made $OUT/$1.mp4"
}
cut short1_the_trap      15.0 37.5 "Just one more."
cut short2_the_blackout  75.0 30.0 "What if it just stopped?"
cut short3_look_up      135.0 45.0 "Where does your time go?"
