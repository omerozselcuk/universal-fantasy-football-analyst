# Genel proje planı
## Amaç ve kapsam
Her futbol fantasy uygulamasında ilgili sezon ve oyun moduna özgü kurallar altında, kaynaklı veriyle tekrar üretilebilir tahmin ve kadro kararı. Codex, Claude ve Agent Skills uyumlu istemciler; web modu ana yol, opsiyonel API/MCP. Hedef kullanıcı mevcut kadro, fiyat ve transfer hakkı verebilir; çıktıda istatistik, haber, puan hesabı ve kısıt doğrulaması bulunur.
## Öncelikler
P0: ortak çekirdek, UEFA UCL, FPL, Bundesliga, LALIGA, Serie A (Fantacalcio), Fantasy Süper Lig; P1: Ligue 1 (MPG), UEL/UECL için mevcut fantasy uygulamaları; P2: draft, Sorare, kullanıcı tanımlı kulüp kuralları. FIFA World Cup, EURO, Copa América ve diğer milli takım organizasyonları askıda; yeni sprintlerde geliştirilmez. Destek durumu doğrulanmış profil + test + erişilebilir veri ile ilan edilir. Kapsam dışı: otomatik transfer işlemi, bahis önerisi, erişim engeli aşma.
## Karar akışı
Girdi ve kural doğrulama → istatistik toplama → ön xFP → haber/ilk 11 inceleme → dakika/senaryo güncelleme → transfer optimizasyonu → kaptan/yedek planı → QA → rapor → tarihli sonuç arşivi.
## Başarı ölçütleri
- Her sayısal metrik için kaynak, sezon, örneklem, veri zamanı; model tahminleri açık etiketli.
- Kural ve bütçe ihlali sıfır; pozisyon ve kulüp limitleri testlerle doğrulanır.
- Öngörü başarısı: MAE, RMSE, Brier, ilk 11 kalibrasyonu, transfer getirisi; basit sezon ortalaması ile kıyas.
- Platform eşitliği: aynı JSON ve sürüm aynı çıktıyı üretir.
- Kaynak yoksa kesin rakam üretmeme; uygun veri yoksa aday havuzu daraltma ve açık uyarı.
## Yayın yönetimi
SemVer, her sprint değişiklik kaydı, test raporu ve kabul kriteri. Varsayılan risk dengeli; kullanıcı stratejisi, minimum banka ve analiz ufku özelleştirilebilir. Gerçek performansla kalibrasyon yapılmadan kesin başarı iddiası yok.

## Skill-first ürün kararı (2026-12-08)
Önce kişisel Codex/Claude skill'i paketle ve sürümle. Web/mobil abonelik ürünü ayrı gelecekteki girişimdir; merkezi veri lisansları, servis altyapısı, API ve MCP bu sürümün koşulu değildir.
