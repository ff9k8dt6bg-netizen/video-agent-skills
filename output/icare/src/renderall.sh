cd /tmp/claude-0/hub/myth
D=43.6; N=4
for i in $(seq 0 $((N-1))); do s=$(python3 -c "print(round($D*$i/$N*30)/30)"); e=$(python3 -c "print(round($D*($i+1)/$N*30)/30)"); node render.js frames $s $e parts/p$i.mp4 & done; wait
for i in 0 1 2 3; do echo "file p$i.mp4"; done > parts/list.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i parts/list.txt -c copy video.mp4; echo DONE
