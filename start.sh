#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum -c SHA256SUMS
for f in receipt.json receipt-verify.json return-*.zip; do [[ ! -e "$f" ]] || { echo "Use a fresh extracted copy";exit 2; }; done
command -v cotutorial >/dev/null || { echo "CoTutorial absent; run unittest as described";exit 2; }
set +e
cotutorial run cotutorial.json --executor standard --allow-shell-probes --command-timeout 60 --receipt-out receipt.json --json
rc=$?
vr=125
if [[ -f receipt.json ]]; then cotutorial receipt verify receipt.json --json > receipt-verify.json;vr=$?;fi
set -e
python3 -B - "$rc" "$vr" <<'PY'
import datetime,json,pathlib,zipfile,sys
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d-%H%M%SZ')
p=pathlib.Path('run-status.json');p.write_text(json.dumps({'cotutorial_exit':int(sys.argv[1]),'receipt_verify_exit':int(sys.argv[2]),'status':'FIXTURE_ONLY','execution_authority':False,'production_gate':'HOLD'}))
with zipfile.ZipFile('return-sessionflow-'+stamp+'.zip','x',zipfile.ZIP_DEFLATED) as z:
 for n in ('receipt.json','receipt-verify.json','run-status.json'):
  if pathlib.Path(n).is_file():z.write(n)
PY
exit "$rc"
