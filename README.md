# PatiTakip 🐾

PatiTakip, evcil kedi sahiplerinin can dostlarına ait bilgileri ve kullandıkları malzemelerin (mama, kum vb.) stok durumlarını kolayca yönetebilecekleri modern bir "Kedi ve Stok Takip Sistemi"dir.

## 🚀 Teknolojiler
Bu proje, modern web geliştirme standartlarına uygun olarak aşağıdaki teknolojilerle inşa edilmiştir:
- **Backend:** Python, Flask (Web Çerçevesi)
- **Veritabanı:** SQLAlchemy (ORM), SQLite
- **Kimlik Doğrulama:** Flask-Login, Werkzeug Security
- **Frontend / Arayüz:** HTML5, CSS3, Bootstrap 5 (Modern ve duyarlı tasarım)

## 🛠️ Kurulum ve Çalıştırma Adımları

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları sırasıyla izleyin:

### 1. Gereksinimler
- Bilgisayarınızda Python 3.x yüklü olmalıdır.

### 2. Projeyi Klonlayın
```bash
git clone <proje-url>
cd PatiTakip
```

### 3. Sanal Ortam (Virtual Environment) Oluşturma ve Aktifleştirme
```bash
# Windows İçin
python -m venv venv
venv\Scripts\activate

# macOS / Linux İçin
python3 -m venv venv
source venv/bin/activate
```

### 4. Gerekli Kütüphanelerin Kurulumu
```bash
pip install -r requirements.txt
```

### 5. Çevresel Değişkenleri Ayarlama (.env)
Proje kök dizininde `.env` isimli bir dosya oluşturun ve içerisine aşağıdaki bilgileri ekleyin:
```env
FLASK_APP=run.py
SECRET_KEY=sizin_guvenli_gizli_anahtariniz
```

### 6. Veritabanını Başlatma
Veritabanını oluşturmak için terminalden Python kabuğunu açın:
```bash
flask shell
>>> from app import db
>>> db.create_all()
>>> exit()
```

### 7. Uygulamayı Çalıştırma
```bash
flask run
```
Uygulama başarıyla başladığında tarayıcınızdan `http://127.0.0.1:5000` adresine giderek sistemi kullanmaya başlayabilirsiniz!
