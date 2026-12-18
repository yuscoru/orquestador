#!/usr/bin/env bash
# Estado de solo lectura del stack local (admiral). No para, arranca ni escribe nada.
set -u

echo "== fecha"
date -u
uptime

echo "== puertos"
for p in 3000 8000 8080; do
  code=$(curl -s -o /dev/null -m 5 -w '%{http_code}' "http://127.0.0.1:$p/" 2>/dev/null || true)
  echo "port $p: ${code:-000}"
done
echo "health 8000: $(curl -s -m 5 http://127.0.0.1:8000/health 2>/dev/null || echo no)"
echo "card 8080: $(curl -s -o /dev/null -m 5 -w '%{http_code}' http://127.0.0.1:8080/.well-known/agent-card.json 2>/dev/null || echo 000)"

echo "== listeners"
ss -ltnp 2>/dev/null | grep -E ':(3000|8000|8080)\b' | awk '{print $4, $6}' || echo "ninguno"

echo "== /tmp"
for d in /tmp/base-venv /tmp/deps /tmp/sre-judge-capture /tmp/soarplus-frontend-next; do
  if [ -e "$d" ]; then echo "existe   $d"; else echo "falta    $d"; fi
done
if [ -d /tmp/sre-judge-capture ]; then
  echo "entradas en /tmp/sre-judge-capture: $(ls -A /tmp/sre-judge-capture 2>/dev/null | wc -l) (solo contadas)"
fi

echo "== repos"
for r in /root/soarplus-agentics /root/soarplus-api /root/soarplus-frontend-app1; do
  b=$(git -C "$r" branch --show-current 2>/dev/null)
  h=$(git -C "$r" rev-parse --short HEAD 2>/dev/null)
  n=$(git -C "$r" status --short 2>/dev/null | wc -l)
  echo "$r: rama=${b:-?} HEAD=${h:-?} entradas_sin_commit=$n"
done
