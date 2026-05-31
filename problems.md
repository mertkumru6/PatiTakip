# PatiTakip - Yapay Zeka (AI) Geliştirme Günlüğü

## 1. Oturum: Proje İskeleti ve Veritabanı Sorunları
Projeyi başlatırken sanal ortam (venv) kurulumunda Windows PowerShell'in güvenlik kalkanına takıldım. `DriveNotFoundException` ve komut dosyası çalıştırma hataları aldım.

**Karşılaşılan Sıkıntı:** AI sadece Flask komutlarını verdi ama Windows'un terminal kısıtlamasını hesaba katmadı.
**Benim Çözümüm:** İnisiyatif alarak ExecutionPolicy ayarlarını manuel olarak `Set-ExecutionPolicy Unrestricted -Scope Process` komutuyla aştım. 
![Terminal Hatası ve Çözümü](resimler/terminal_hatasi.jpg)

---

## 2. Oturum: Kimlik Doğrulama ve 500 Internal Server Error
Kayıt olma sayfasını (Auth) kodlattıktan sonra, test ederken site çöktü ve 500 İç Sunucu Hatası aldım.

**Karşılaşılan Sıkıntı:** AI bana formu oluşturdu ama Flask'in güvenlik için zorunlu kıldığı `SECRET_KEY` değerini ve `.env` dosyasını yaratmayı unuttu. Form şifre bulamayınca çöktü.
**Benim Çözümüm:** Hatayı analiz edip sorunun eksik çevre değişkenlerinden kaynaklandığını tespit ettim. AI'a komut vererek kök dizine gerçek bir `.env` dosyası inşa ettirdim ve sunucuyu yeniden başlatarak (Ctrl+C ve flask run) sorunu çözdüm.
![500 Sunucu Hatası](resimler/500_hatasi.jpg)

---

## 3. Oturum: Veritabanı Tablo Eksikliği (OperationalError)
Sisteme giriş yapmaya çalışırken `OperationalError: no such table: user` hatası ile karşılaştım.

**Karşılaşılan Sıkıntı:** Migrate işlemi yapılmıştı ama tablolar `app.db` içine henüz yazılmamıştı.
**Benim Çözümüm:** Sunucuyu durdurup manuel olarak `flask db upgrade` komutunu çalıştırdım ve eksik tabloları veritabanına işledim. Sonrasında sistem sorunsuz açıldı.
![Tablo Hatası](resimler/tablo_hatasi.jpg)

---

## 4. Oturum: Vitrin ve Tasarım (UI/UX)
Sitenin ilk hali çok yavan olduğu için, arka plan mimarisini (veritabanı modellerini) hiç bozmadan, sadece HTML şablonlarını güncelleyerek projeye Bootstrap Grid sistemi, kartlar ve API üzerinden rastgele kedi görselleri çeken bir dinamik yapı ekledim.
![Başarılı Sonuç](resimler/basarili_ekran.jpg)