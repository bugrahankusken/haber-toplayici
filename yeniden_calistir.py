#!/usr/bin/env python3
"""Veri bayatsa toplama workflow'unu başlatır ve bitmesini bekler.
Gerekli: GITHUB_TOKEN (bu repo için 'Actions: read/write' yetkili). Kullanım: python yeniden_calistir.py [YYYY-MM-DD]"""
import os, sys, time, json, urllib.request
REPO = "bugrahankusken/haber-toplayici"; WF = "haber.yml"
tok = os.environ["GITHUB_TOKEN"]
def api(yol, veri=None, yontem=None):
    r = urllib.request.Request(f"https://api.github.com/repos/{REPO}{yol}", method=yontem or ("POST" if veri else "GET"),
        data=json.dumps(veri).encode() if veri else None,
        headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(r) as x:
        b = x.read(); return json.loads(b) if b else {}
girdi = {"zorla": "true"}
if len(sys.argv) > 1: girdi["bitis"] = sys.argv[1]
oncesi = api(f"/actions/workflows/{WF}/runs?per_page=1")["workflow_runs"]
son_id = oncesi[0]["id"] if oncesi else 0
api(f"/actions/workflows/{WF}/dispatches", {"ref": "main", "inputs": girdi}, "POST")
for _ in range(120):
    time.sleep(15)
    runs = api(f"/actions/workflows/{WF}/runs?per_page=3")["workflow_runs"]
    yeni = [r for r in runs if r["id"] > son_id]
    if yeni and yeni[0]["status"] == "completed":
        print("Sonuç:", yeni[0]["conclusion"], yeni[0]["html_url"]); sys.exit(0 if yeni[0]["conclusion"] == "success" else 1)
print("Zaman aşımı"); sys.exit(2)
