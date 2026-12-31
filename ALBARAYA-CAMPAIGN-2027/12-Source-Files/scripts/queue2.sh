# worker: takes next job atomically from jobs list
cd /tmp/claude-0/s/912731435180/scratchpad/studio; mkdir -p locks
while true; do got=0
 while read -r out args; do [ -z "$out" ] && continue
  mkdir locks/$out 2>/dev/null || continue; got=1
  if [ "${out:0:2}" = st ]; then python3 clip.py still $args >logs/$out.txt 2>&1; elif [ "${out:0:2}" = hi ]; then python3 p1.py $args >logs/$out.txt 2>&1; else python3 clip.py ${args/OUT/$out} >logs/$out.txt 2>&1; fi
  echo "$out $(date +%T)" >>done.txt; break
 done < jobs.txt
 [ $got = 0 ] && { [ -f stop ] && exit; sleep 15; }
done
