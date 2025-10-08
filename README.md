# E-Ticaret Platformu

Tam teşekküllü bir Nuxt 3 + Django REST e-ticaret platformu. Frontend, modern bir cam-efektli (glassmorphism) arayüze sahipken; backend, JWT tabanlı kimlik doğrulama, sipariş yönetimi ve harici veri kaynakları (HTTP, CSV/JSON dosyaları, SFTP) ile ürün senkronizasyonu sağlar.

## 🚀 Özellikler

- **Nuxt 3 (Vue 3)** ile responsive vitrin, sepet ve ödeme akışı
- **Pinia** ile durum yönetimi, **Tailwind CSS** ile stil sistemi
- **Django REST Framework** ile ürün, sipariş ve kimlik doğrulama API’leri
- **SimpleJWT** ile access/refresh token altyapısı
- **Dış veri entegrasyonları**: HTTP, CSV/JSON dosyaları ve SFTP üzerinden ürün/akış çekme
- Yönetici panelinden harici feed tetikleme ve içerik önizleme
- Otomatik testler (Vitest & Django test runner)

## 📦 Proje Yapısı

```
.
├── backend/          # Django 5.1.2 + DRF backend
├── nuxt-ecommerce/   # Nuxt 3 storefront
├── .gitignore
└── README.md
```

## 🛠️ Kurulum

### Gereksinimler

- Node.js 18+
- Python 3.12+
- Git

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # opsiyonel
python manage.py loaddata catalog/fixtures/initial_data.json
python manage.py runserver
```

### Frontend

```powershell
cd nuxt-ecommerce
npm install
npm run dev
```

Nuxt dev sunucusu varsayılan olarak `http://localhost:3000`, Django ise `http://127.0.0.1:8000` adresinden ulaşılabilir.

## ✅ Testler

```powershell
# Backend
cd backend
.\.venv\Scripts\python.exe manage.py test

# Frontend
cd ../nuxt-ecommerce
npx vitest run
```

## 🔌 Harici Feed Yönetimi

- Django admin arayüzünden ( `/admin` ) yeni harici veri kaynakları tanımlanabilir.
- HTTP / CSV / JSON / SFTP bağlantı türleri desteklenir.
- İndirilen dosyalar `media/feeds/` altında saklanır ve içerikleri yönetici panelinden önizlenebilir.

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Detaylar için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına göz atın.

## 📄 Lisans

Bu proje MIT lisansı ile lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 📧 İletişim

Sorularınız için GitHub Issues kullanabilirsiniz.
