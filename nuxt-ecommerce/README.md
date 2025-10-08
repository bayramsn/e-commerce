# Aurora Market · Nuxt 4 + Django REST E-Ticaret Şablonu

Aurora Market, Nuxt 4 ve Vue 3 ile hazırlanmış modern bir e-ticaret arayüzünü; Django REST Framework tabanlı bir ürün kataloğu API'sı ile birleştiren tam yığın bir örnek projedir. Tailwind CSS ile tasarlanmış arayüz, Pinia ile sepet yönetimi, arama ve filtreleme deneyimleri ile sıfırdan alışveriş deneyimi kurmanıza yardımcı olur.

## ✨ Öne Çıkanlar

- **Nuxt 4 frontend**: Dinamik ana sayfa, kategori filtreleri, ürün araması ve ürün detay sayfaları.
- **Pinia sepet store'u**: Kargo, indirim ve toplam hesaplamaları; Vitest ile birim testleri.
- **Django REST API**: Kategoriler, ürün listesi ve ürün detay uç noktaları; örnek veri seti ve hazır fixture.
- **Tailwind CSS & Nuxt Icon**: Modern, responsive kullanıcı arayüzü ve zengin ikon seçeneği.
- **Geliştirme proxy'si**: Nuxt dev sunucusunda `/api` çağrıları otomatik olarak Django'ya yönlendirilir.
- **JWT tabanlı üyelik**: E-posta ile kayıt/giriş, profil bilgisi ve token yenileme destekli oturum yönetimi.

## 🧰 Gereksinimler

- Node.js 18+ ve npm
- Python 3.11+ (veya uyumlu bir sürüm)

## 🚀 Kurulum

### 1. Frontend (Nuxt)

```bash
cd nuxt-ecommerce
npm install
```

Geliştirme sunucusunu çalıştırın (öndeğer olarak http://localhost:3000):

```bash
npm run dev
```

### 2. Backend (Django REST)

```bash
cd ../backend
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell için: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata catalog/fixtures/initial_data.json
python manage.py runserver 0.0.0.0:8000
```

Django sunucusu 8000 portunda çalışırken Nuxt tarafında `/api/*` istekleri otomatik olarak `http://localhost:8000/api` adresine proxy edilir. Gerekirse `NUXT_PUBLIC_API_BASE` veya `NUXT_DEV_PROXY_TARGET` çevre değişkenleri ile backend adresini güncelleyebilirsiniz.

## 🧪 Testler

Frontend Pinia store testleri için:

```bash
cd nuxt-ecommerce
npm test
```

## 📦 Prodüksiyon

Nuxt üretim paketini derlemek için:

```bash
npm run build
```

Statik çıktıyı yerelde önizlemek:

```bash
npm run preview
```

Django tarafında varsayılan SQLite veritabanı kullanılır; ihtiyaca göre `backend/aurora_backend/settings.py` dosyasında yapılandırabilirsiniz.

## 🔗 REST API Uç Noktaları

| Metot | URL                       | Açıklama                                     |
|-------|---------------------------|----------------------------------------------|
| GET   | `/api/categories/`        | Tüm kategorileri döndürür.                   |
| GET   | `/api/products/`          | Ürün listesi + filtreler.                    |
| GET   | `/api/products/?search=`  | İsim/etiket araması yapar.                   |
| GET   | `/api/products/{slug}/`   | Ürün detayını döndürür.                      |
| POST  | `/api/auth/register/`     | Yeni kullanıcı oluşturur (e-posta + şifre).  |
| POST  | `/api/auth/login/`        | JWT access/refresh token ve kullanıcı döner. |
| POST  | `/api/auth/refresh/`      | Refresh token ile yeni access token alır.    |
| GET   | `/api/auth/me/`           | JWT access token ile giriş yapan kullanıcı.  |

Sorgu parametreleri: `category`, `search`, `featured` (true/false).

## 🗂️ Proje Yapısı

- `nuxt-ecommerce/` – Nuxt 4 arayüzü, Pinia store'ları ve Vitest senaryoları.
- `backend/` – Django projesi (`aurora_backend`) ve `catalog` uygulaması.
- `backend/catalog/fixtures/initial_data.json` – Örnek ürün ve kategori datası.

## ⚙️ Yapılandırma Notları

- `nuxt.config.ts` dosyasında Tailwind, Pinia, VueUse ve Nuxt Icon modülleri etkinleştirilmiştir.
- `runtimeConfig.public.apiBase` değeri varsayılan olarak `http://localhost:8000/api` adresine işaret eder.
- CORS izinleri `backend/aurora_backend/settings.py` üzerinden yönetilir.

## 📚 Kaynaklar

- [Nuxt Belgeleri](https://nuxt.com/docs)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Pinia](https://pinia.vuejs.org/)
- [Tailwind CSS](https://tailwindcss.com/docs)
