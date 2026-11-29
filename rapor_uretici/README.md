# Rapor üretici (TDV + DP haftalık raporlar)

- `build/` : ortak paket. `common.py` (font/stil yardımcıları), `iller.py` (30 büyükşehir listesi),
  `build_tdv.py`, `build_dp.py` (rapor içeriği + PDF üretimi), `tdv_logo.png`, `dp_logo.png`.
- `hafta48_ornek/` : 48. hafta (23–29 Kasım 2026) için doldurulmuş betikler (`build_*48.py`, `il_a/b/c.py`). Yeni hafta için şablon olarak kullanılır.

Veri kaynağı: kökteki `haberler.json` (haber_topla.py çıktısı; GitHub Actions her Pazar toplar).
Betikler `/tmp/w9/build` yolunu bekler: önce `build/` içeriğini oraya kopyala. Python `-I` ile çalıştırılır.
Fontlar: Carlito ve DejaVuSans gerekir.
