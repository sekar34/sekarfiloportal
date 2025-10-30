# Mini Flask Uygulaması (Temizlenmiş Tam Sürüm)

Bu paket, gönderdiğiniz projenin **yalnızca ana .html şablonlarını** içerecek şekilde sadeleştirilmiş, çalışır durumdaki tam sürümdür.

## Kurulum
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
# Tarayıcı: http://127.0.0.1:5000/
```

## Yönlendirmeler
- `/` → `templates/index.html`
- `/onayno` → `templates/onayno.html` (varsa)
- `/arac-takip` → `templates/aractakip.html` (varsa)
- `/lastik-takip` → `templates/lastiktakip.html` (varsa)
- `/arac-satis` → `templates/aracsatis.html` (varsa)
- `/arac-teslim` → `templates/aracteslim.html` (varsa)
- `/ikame` → `templates/ikame.html` (varsa)
- Diğer mevcut şablonlar için: `/sayfa/<dosya_adi>` (ör. `/sayfa/rapor` → `templates/rapor.html`)

## Notlar
- Sadece **ana** `.html` dosyaları dahil edilmiştir; varyant (final/updated/fixed/noauth) kopyaları dahil edilmemiştir.
- `404.html` eksiktiyse eklendi.
- `requirements.txt` boş veya eksikse `Flask>=3.0` yazıldı.
