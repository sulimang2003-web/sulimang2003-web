# resumable master queue: reads jobs.txt again after every job, exports when a reel is complete
while pgrep -f "queue.sh reel11" >/dev/null; do sleep 3; done
touch done.txt
while :; do
  j=$(grep -vxFf done.txt jobs.txt | grep . | head -1); [ -z "$j" ] && break
  set -- $j
  if [ "$1" = EXPORT ]; then (python3 edit2.py $2 && python3 check.py out/REEL_$2_*.mp4 stills/k$2.jpg | grep -v Parsed) > exp_$2.txt 2>&1
  elif [ "$1" = STILL ]; then python3 $2.py $3 1 40 > log_$2_$3.txt 2>&1
  else tag=r${1#reel}; python3 $1.py anim $2 0 $3 > log_$1_$2.txt 2>&1; [ -f frames/${tag}_$2/$(printf %04d $(($3-1))).png ] || echo "FAIL $j"; fi
  echo "$j" >> done.txt; echo "$(date +%T) $j"
done
