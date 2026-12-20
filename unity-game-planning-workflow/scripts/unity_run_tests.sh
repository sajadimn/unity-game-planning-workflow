#!/bin/bash
S=$(cd "$(dirname "$0")" && pwd)
for i in $(seq 1 120); do
  r=$(python3 -I "$S/unity_mcp.py" run_tests "$1")
  job=$(echo "$r" | python3 -c "import json,sys;d=json.loads(sys.stdin.read());print((d.get('data') or {}).get('job_id',''))" 2>/dev/null)
  [ -n "$job" ] && break; sleep 10
done
echo "job $job"
for i in $(seq 1 240); do
  out=$(python3 -I "$S/unity_mcp.py" get_test_job "{\"job_id\":\"$job\",\"include_failed_tests\":true}" 2>/dev/null)
  st=$(echo "$out" | python3 -c "import json,sys;d=json.loads(sys.stdin.read());print((d.get('data') or {}).get('status','?'))" 2>/dev/null)
  [ "$st" = "succeeded" -o "$st" = "failed" ] && break; sleep 10
done
echo "$out" > ${TMPDIR:-/tmp}/unity_last_job.json
python3 -c "
import json
d=json.load(open('${TMPDIR:-/tmp}/unity_last_job.json'))['data']
r=d.get('result') or {}
print(d.get('status'), r.get('summary'))
for t in r.get('results',[]) or []:
    print('-',t.get('state'), t.get('fullName') or t.get('name'), '\n   ', (t.get('message') or '')[:900])
"
