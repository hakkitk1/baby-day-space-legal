"""Bump Space yasal sayfaları (Baby Day Space ailesi, GitHub Pages /bump-space/).
Kaynak: kaynak/*.md (uygulama deposu store/ kopyası). `python uret.py` HTML'leri yazar.
Baştaki "> İç not" kutusu yayından çıkarılır."""
import importlib.util
from pathlib import Path

import markdown

KOK = Path(__file__).parent
ust = importlib.util.spec_from_file_location("ust", KOK.parent / "uret.py")
u = importlib.util.module_from_spec(ust)
ust.loader.exec_module(u)
EPOSTA = u.EPOSTA
SAYFALAR = {"privacy": ("privacy-policy-en.md", "gizlilik-politikasi-tr.md"), "terms": ("terms-en.md", "kullanim-kosullari-tr.md")}
AD = {"tr": {"index": "Destek", "privacy": "Gizlilik", "terms": "Kullanım koşulları"},
      "en": {"index": "Support", "privacy": "Privacy", "terms": "Terms of use"}}


def dosya(s, dil):
    return f"{s}.html" if dil == "en" else f"{s}-tr.html"


def kalip(dil, sayfa, baslik, govde):
    nav = "".join(f'<a href="{dosya(s, dil)}">{a}</a>' for s, a in AD[dil].items() if s != sayfa)
    return f"""<!doctype html><html lang="{dil}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{baslik} · Bump Space</title>
<meta name="description" content="Bump Space — {baslik}"><style>{u.CSS}</style></head><body><main>
<header><span class="brand">Bump Space</span><span class="langs">
<a href="{dosya(sayfa, 'tr')}" class="{'on' if dil == 'tr' else ''}">Türkçe</a><a href="{dosya(sayfa, 'en')}" class="{'on' if dil == 'en' else ''}">English</a></span></header>
{govde}
<nav class="pages">{nav}</nav>
<footer>Bump Space · Baby Day Space ailesi · <a href="mailto:{EPOSTA}">{EPOSTA}</a></footer></main></body></html>
"""


def md(yol):
    satirlar = (KOK / "kaynak" / yol).read_text(encoding="utf-8").splitlines()
    while satirlar and (satirlar[0].startswith(">") or not satirlar[0].strip()):
        satirlar.pop(0)  # iç not kutusu
    return markdown.markdown("\n".join(satirlar), extensions=["tables"])


for s, (en, tr) in SAYFALAR.items():
    for dil, yol in (("en", en), ("tr", tr)):
        (KOK / dosya(s, dil)).write_text(kalip(dil, s, AD[dil][s], md(yol)), encoding="utf-8")
destek = {
    "tr": "<h1>Bump Space destek</h1><section><p>Bump Space ücretsiz, hesapsız bir hamilelik takibi uygulamasıdır; tüm veriler yalnız telefonunda kalır. "
          f"Soru, öneri ya da sorun için: <a href=\"mailto:{EPOSTA}\">{EPOSTA}</a></p><p>Verilerini silmek için: Ayarlar › Tüm verilerimi sil.</p></section>",
    "en": "<h1>Bump Space support</h1><section><p>Bump Space is a free pregnancy tracker with no account; all data stays on your phone. "
          f"Questions, ideas or problems: <a href=\"mailto:{EPOSTA}\">{EPOSTA}</a></p><p>To delete your data: Settings › Delete all my data.</p></section>",
}
for dil, g in destek.items():
    (KOK / dosya("index", dil)).write_text(kalip(dil, "index", AD[dil]["index"], g), encoding="utf-8")
print("ok")
