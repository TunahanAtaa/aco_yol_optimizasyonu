# 🐜 Karınca Kolonisi Algoritması ile Yol Optimizasyonu

Bu projede, **Karınca Kolonisi Algoritması (Ant Colony Optimization – ACO)** kullanılarak
gerçek hayat tabanlı bir **yol optimizasyonu problemi** çözülmüştür.

## 👤 Öğrenci Bilgileri
- **Ad:** Tunahan  
- **Soyad:** Ata  
- **Okul Numarası:** 2212721040  
- **Ders:** Yapay Zeka Sistemleri  
- **Proje Türü:** Bireysel

---

## 📍 Senaryo 0 – Sağlık Bakanlığı Aşılama Ekibi

Sağlık Bakanlığı’na bağlı bir ekip, **Isparta ili kırsalında bulunan 15 köyde**
çocuklara aşı yapmakla görevlidir.

- Ekip **Isparta Merkez’den** çıkmaktadır
- Tüm köyleri **birer kez** ziyaret eder
- Tekrar **Isparta Merkez’e** döner

### 🎯 Amaç
Toplam yol mesafesini **minimum** yapan en kısa rotayı bulmak.

---

## 🧠 Kullanılan Yöntem

### 🔹 Karınca Kolonisi Algoritması (ACO)
Problem, **Gezgin Satıcı Problemi (TSP)** olarak modellenmiştir.
TSP, NP-zor bir problem olduğu için sezgisel bir yöntem olan ACO tercih edilmiştir.

Algoritmada kullanılan temel parametreler:
- **Alpha (α):** Feromon bilgisinin etkisi
- **Beta (β):** Mesafenin (sezgisel bilginin) etkisi
- **Rho (ρ):** Feromon buharlaşma oranı
- **Karınca Sayısı**
- **İterasyon Sayısı**

---

## 🗺️ Mesafe Hesaplama (Gerçek Yol)

- Mesafeler **kuş uçuşu değil**
- **Google Maps Distance Matrix API** kullanılmıştır
- `driving` modu ile **gerçek yol mesafeleri (km)** alınmıştır

Bu sayede sonuçlar gerçek hayata uygundur.

---

## 🖥️ Streamlit Arayüzü

Proje, **Streamlit** kullanılarak etkileşimli hale getirilmiştir.

Kullanıcı:
- Algoritma parametrelerini değiştirebilir
- Algoritmayı buton ile çalıştırabilir
- En kısa rotayı **harita üzerinde** görebilir
- Yakınsama grafiğini inceleyebilir

---

## 📊 Çıktılar
- En kısa toplam yol mesafesi (km)
- Ziyaret sırasına göre köy listesi
- İterasyonlara göre en iyi mesafe grafiği
- Harita üzerinde en kısa rota çizimi

---

## 🔐 Gizlilik ve Güvenlik
- Google Maps API anahtarı:
  - `.streamlit/secrets.toml` dosyasında tutulmuştur
  - GitHub reposuna eklenmemiştir

---

## ▶️ Uygulamayı Çalıştırma

```bash
pip install -r requirements.txt
streamlit run app.py
