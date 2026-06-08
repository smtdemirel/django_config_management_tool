# Kampanya Yönetim Sistemi (KYS)

Django 5 + PostgreSQL ile geliştirilmiş, kampanya bazlı kullanıcı kayıt yönetim sistemi.

## Teknoloji Stack

- Python 3.12+
- Django 5.1
- PostgreSQL
- Bootstrap 5
- Class-Based Views

## Kurulum

### 1. Sanal ortam oluştur ve bağımlılıkları yükle

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Ortam değişkenlerini ayarla

```bash
cp .env.example .env
# .env dosyasını düzenle
```

### 3. Veritabanını oluştur

```bash
createdb campaign_db
```

### 4. Migration'ları çalıştır

```bash
python manage.py migrate
```

### 5. Grupları ve izinleri kur

```bash
python manage.py setup_groups
```

### 6. Superuser oluştur

```bash
python manage.py createsuperuser
```

### 7. Uygulamayı çalıştır

```bash
python manage.py runserver
```

## Yapı

```
├── config/              # Django proje ayarları ve URL yapılandırması
├── apps/
│   ├── accounts/        # Login/Logout + grup yönetimi
│   ├── campaigns/       # Kampanya modeli, view'lar, formlar
│   ├── users/           # UserRecord modeli, view'lar, formlar
│   ├── dashboard/       # Ana panel
│   └── audit/           # Denetim log sistemi
├── templates/           # HTML template'leri
└── static/              # CSS/JS dosyaları
```

## Roller

| Rol      | Kampanya Oluştur | Kullanıcı Ekle | Görüntüle |
|----------|:----------------:|:--------------:|:---------:|
| Admin    | ✓                | ✓              | ✓         |
| Operator | ✗                | ✓              | ✓         |
| ReadOnly | ✗                | ✗              | ✓         |

## Özellikler

- **Kampanya Yönetimi**: Oluşturma, listeleme, detay görüntüleme, arşivleme
- **Kullanıcı Kaydı**: Kampanyaya bağlı kayıt oluşturma, arama, listeleme
- **Denetim Logu**: Tüm giriş/çıkış ve CRUD işlemleri IP adresiyle kaydedilir
- **Dashboard**: Toplam kullanıcı, kampanya dağılımı, son kayıtlar
- **Türkçe Arayüz**: Bootstrap 5 ile responsive tasarım
