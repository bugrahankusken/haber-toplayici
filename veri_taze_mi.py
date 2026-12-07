#!/usr/bin/env python3
"""Tüketen taraf için: haberler.json bu hafta için güncel mi? Çıkış kodu 0=taze, 1=bayat.
Kullanım: python veri_taze_mi.py [haberler.json]"""
import json, sys
from datetime import datetime, timedelta, timezone
TR = timezone(timedelta(hours=3))
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "haberler.json", encoding="utf-8"))
bugun = datetime.now(TR).date()
beklenen = bugun if bugun.weekday() == 6 else bugun - timedelta(days=bugun.weekday() + 1)
ok = (d.get("hafta_bitis") == beklenen.isoformat() and d.get("hafta_dogrulandi", True) is True
      and datetime.fromisoformat(d["uretim_zamani"]).date() >= datetime.fromisoformat(d["hafta_bitis"]).date())
print(f"hafta {d.get('hafta_baslangic')} - {d.get('hafta_bitis')} | beklenen bitis {beklenen} | uretim {d.get('uretim_zamani_utc') or d.get('uretim_zamani')} | {'TAZE' if ok else 'BAYAT'}")
sys.exit(0 if ok else 1)
