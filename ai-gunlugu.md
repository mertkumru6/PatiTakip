# Yapay Zeka (AI) ile Geliştirme Günlüğü 🤖

Bu dosya, PatiTakip uygulamasının AI destekli kodlama asistanı ile adım adım nasıl geliştirildiğini özetlemektedir.

### 1. Oturum: Proje İskeleti
Projenin temel "Application Factory" mimarisine uygun olarak klasör yapısı kuruldu. Başlangıç rotaları ve temel konfigürasyon dosyaları oluşturuldu.

### 2. Oturum: Veritabanı Modelleri
Veritabanı tabloları SQLAlchemy ORM ile kodlandı.
> **Önemli Not:** Windows PowerShell kısıtlaması nedeniyle venv kurulumunda `DriveNotFoundException` hatası aldım. İnisiyatif alarak `ExecutionPolicy` ayarını manuel değiştirdim ve sanal ortam ile Flask migrasyonlarını terminalden kendim çalıştırdım.

### 3. ve 4. Oturum: Auth (Giriş/Kayıt) Sistemi ve Ana Uygulamanın Kodlanması
Kullanıcı güvenliği ön planda tutularak Flask-Login ve Werkzeug kullanıldı. Kullanıcıların kayıt olabileceği, giriş ve çıkış yapabileceği Auth sistemi kuruldu. Ayrıca ana kontrol panelinde kedilerin ve stok malzemelerinin eklenmesi için form ve rotalar bağlandı. Gelişmiş CRUD işlemleri ile şifre güncelleme entegre edildi.

### 5. Oturum (Hata Çözümü)
> **Karşılaşılan Sorun:** Kayıt olurken *500 Internal Server Error* aldım.
> **Çözüm:** Sorunun `.env` dosyasındaki `SECRET_KEY` eksikliğinden kaynaklandığını tespit ettim ve AI ile bu dosyayı oluşturarak sorunu çözdüm.

### 6. Oturum: Arayüz (UI) ve Kullanıcı Deneyimi Geliştirmeleri
Arayüz tamamen şıklaştırıldı:
- Sade ve şık Bootstrap Kartları eklendi.
- Herhangi bir veritabanı değişikliğine gerek kalmadan Placecats API ile kedi kartlarına otomatik rastgele kedi fotoğrafları entegre edildi. 
- Stok kartları büyük ve renkli Bootstrap ikonları (mama kabı, kutu vb.) ile desteklendi.
- Kartlara estetik hover (üzerine gelince belirginleşme) efektleri uygulandı.
