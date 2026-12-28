#!/usr/bin/env bash
# Fresh Ubuntu 24.04 host only. No service or files changed without --install.
set -euo pipefail
cd "$(dirname "$0")"
for file in regional.py sync.py v4_engine.py harvest.py source_insights.py streamtv-hk.service; do
  test -s "$file"
done
if [[ "$#" != 1 || "$1" != --install ]]; then
  echo "Source files present. Pass --install on a new Hong Kong host to install."
  exit 0
fi
[[ $EUID == 0 && -t 0 ]] || { echo "Run interactively with sudo"; exit 1; }
for path in /opt/streamtv-hk /etc/streamtv-hk.env /etc/systemd/system/streamtv-hk.service; do
  if [[ -e "$path" || -L "$path" ]]; then echo "Already exists: $path"; exit 1; fi
done
read -rsp "Private relay only, fine-grained GitHub token: " token
echo
[[ "$token" =~ ^github_pat_[A-Za-z0-9_]+$ ]] || exit 1
apt-get update
apt-get install -y python3 ffmpeg gh ca-certificates
GH_TOKEN="$token" gh api repos/QingYan1012/streamtv-relay/releases/tags/streamtv-node --jq .id >/dev/null
[[ "$(GH_TOKEN="$token" gh api repos/QingYan1012/streamtv-relay --jq .private)" == true ]]
install -d -m 755 /opt/streamtv-hk
install -m 644 regional.py sync.py v4_engine.py harvest.py source_insights.py /opt/streamtv-hk/
(cd /opt/streamtv-hk && python3 -B -c 'import sync, regional')
install -m 644 streamtv-hk.service /etc/systemd/system/
(umask 077
 printf 'REGION_TOKEN=%s\n' "$token" > /etc/streamtv-hk.env)
unset token
systemctl daemon-reload
systemctl enable --now streamtv-hk.service
systemctl is-active streamtv-hk.service
