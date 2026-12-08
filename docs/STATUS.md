# Geliştirme raporu — 2026-12-07 / v0.2.0
S0 ve S1 önceki pakette tamamlanmış temel kapsam; S2 offline araştırma katmanı kısmen tamamlandı.
- Aktif kapsam kulüp futbolu; FIFA taslağı deferred klasörüne taşındı. UCL/FPL profilleri korunuyor.
- Bundesliga, LALIGA, Fantacalcio, Fantasy Süper Lig kaynakları tarandı ve katalogda kısmi/ayara bağlı durumla kaydedildi. Eksik profiller engelleniyor.
- Kaynak ve zaman kesiti doğrulama, sezon/kimlik, tekrar maç, 3/5/10 ve sezon per90, eksik metrik coverage. Çakışmasız ağırlıklandırma sadece yeterli veriyle hesaplanır.
- API-Football isteğe bağlı istemci: endpoint izin listesi, anahtar env, çağrı bütçesi, bellek cache, pagination, temel fixture/players mapper. Gerçek ağ testi yapılmadı; mock testleri var. xG/xA/ball recovery için eşdeğer veri uydurulmaz.
- 32/32 unittest başarılı (16 eski +16 yeni). Testler sentetik/mocked. Gerçek subagent çalıştırma aracı bulunmadı; roller üzerinden sıralı geliştirme.
## Açık işler
Tam Bundesliga katsayıları uygulamadan; LALIGA sezon ve 60 dk sınırı; Fantacalcio lig ayarları; Fantasy Süper Lig tam kuralları. UCL/FPL mevcut puanlama profilleri tam oyun/transfer/chip adaptörü değildir. Canlı API anahtarı ve izinli canlı veri, fantasy kimlik eşleme, gerçek fixture/news pipeline, istatistiklerden otomatik xFP, kalibrasyon, tam kadro/ilk 11/kaptan ve chip motorları, Git commit/push, gerçek Codex/Claude kurulum testi yapılmadı. Optimizasyon hâlâ verilen aday havuzunda en fazla 3 transfer ve squad xFP proxy. Platforma özel özel olay normalizasyonu gerekir.
## Sonraki adım
S2 kalan: canlı izinli veri testi, gerçek hafta araştırma manifesti, kulüp platformlarında tam kural doğrulama. S3 istatistikten olasılık/xFP; S4 tam optimizasyon. Milli takım işi askıda.

## 2026-12-08 / v0.3.0
Skill-first packaging and documentation updated. Existing 32 offline tests and both CLI examples rerun; see TEST-RESULTS.txt. No new data collection service, scoring adapter or calibrated model. Live client and data tests remain open. GitHub connector authenticated account checked; target repository returned 404 and repository creation not available through connector. Local Git commit/bundle prepared for publication. Actual GitHub push not performed.
