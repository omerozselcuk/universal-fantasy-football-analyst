# Sprint backlog ve kabul kriterleri
Sprintler birer iş paketi; takvim tahmini değil. Bağımlılık sırası aşağıda. Her sprintte kod inceleme, test ve changelog zorunlu.

| Sprint | Hedef | Sorumlu rol | Bağımlılık | Kabul kriteri | Durum |
|---|---|---|---|---|---|
| S0 | Plan, mimari, rol sözleşmeleri | Lead + QA | — | MD belgeleri, veri sözleşmesi, riskler ve backlog | Tamam |
| S1 | Ortak puanlama, profil, senaryo xFP, transfer MVP | Rules + Projection + Optimizer | S0 | UCL/FPL örnekleri, eksik veri reddi, eşik, bütçe/limit testleri | İlk kapsam tamam |
| S2 | Web araştırma ve profil genişletme | Stats + News + Rules | S1 | Kulüp platform kataloğu; kaynak manifesti; kimlik ve sezon kontrolü; 3/5/10 maç normalize; canlı veri doğrulama | Kısmen tamam (offline çekirdek) |
| S3 | Olasılık ve fikstür modeli | Projection + Fixture + Lineup | S2 | Dakika dağılımı, xG/xA, CS, eşik olayları ve ortak senaryolar; kalibrasyon başlangıcı | Açık |
| S4 | Tam optimizasyon | Optimizer + Strategy | S3 | İlk 11 ve yedek, manuel/otomatik değişiklikler, kaptan, transfer bankası, chip ve çok haftalı plan; küçük havuz brute force karşılaştırması | Açık |
| S5 | Evrensel adaptörler | Rules + QA | S2/S4 | Bundesliga, LALIGA, Serie A, Türkiye; Ligue 1 ve UEL/UECL; draft ve Sorare için ayrı strateji; yeni kural DSL doğrulama | Açık |
| S6 | Backtest ve kalibrasyon | QA + Projection | S3/S4 | Kronolojik split, veri sızıntısı testi, MAE/RMSE/Brier ve baseline karşılaştırması | Açık |
| S7 | API/MCP ve istemci testi | Lead + Provider + QA | S4/S6 | İzinli veri sağlayıcı, cache, rate-limit, gizli anahtar yönetimi; Codex/Claude smoke test | Açık |

## S1 görev kırılımı
- S1.1 SKILL.md metadata, README, sürüm, proje planı; kabul: isim klasörle eşleşir ve aktivasyon açıklaması var.
- S1.2 Profil veri sözleşmesi; kabul: bilinmeyen/taslak profiller engellenir; kaynak ve sezon gerekli.
- S1.3 Puan motoru; kabul: pozisyon bazlı gol, clean sheet, eşik, negatif olaylar; 0 dakika ve kırmızı kart davranışı.
- S1.4 Senaryo xFP; kabul: ağırlıklar toplam 1, eksik skor metrikleri hata, beklenen puan ve kuantiller.
- S1.5 Transfer MVP; kabul: satış ve alış fiyatları farklı, tam sayı para, 0 transfer seçeneği, ücretsiz hak/ceza, banka, pozisyon, kulüp limiti, arama limiti.
- S1.6 Test/örnek/QA; kabul: bütün testler geçer, örnekler sentetik olarak işaretli, sınırlamalar belgeli.
## Definition of Done
Kod + belgeler + tekrar üretilebilir test; resmi kural kaynağı ve sezon; başarısız/eksik veri durumlarının test edilmesi; QA onayı gerçek çalıştırma ile kayıtlı. Kullanıcıdan onaylanmamış canlı işlem yok.

## S2 kapsam revizyonu — 2026-12-07
- S2.1 Kulüp platform kataloğu ve milli takım profillerini askıya alma: tamam.
- S2.2 Kaynak kanıtı, sezon/kimlik, duplicate ve zaman kesiti doğrulama: offline maç satırları tamam.
- S2.3 Son 3/5/10 ve sezon per90, örtüşmeyen form ağırlıkları, eksik veri/coverage: tamam; kalibrasyon açık.
- S2.4 Opsiyonel API-Football istemcisi, cache, çağrı bütçesi, null koruyan mapper: mock testleri tamam; canlı API ve kapsam doğrulaması açık.
- S2.5 Bundesliga, LaLiga, Fantacalcio, Türkiye: resmi/platform kaynakları tarandı, kısmi kural kaydı var; tam puanlama adaptörleri açık.
- S2.6 Web araştırma şablonu ile gerçek maç haftası uçtan uca doğrulaması: açık.
S3 öncesinde ilk lig adaptörlerinin kural engelleri ve gerçek veri kapsamı çözülmeli. S5'teki geniş format desteği ayrı kalır.

## v0.3.0 — Skill-first yayın paketi
Öncelik kişisel kullanım: mevcut S1/S2 offline çekirdeği koru, web araştırmasını varsayılan yap, harici API ve sunucu zorunluluğu getirme. Önce gerçek UCL/FPL kadrolarıyla manuel smoke test; ardından diğer kulüp liglerinin doğrulanmış profilleri. S3–S6 model ve optimizasyon geliştirmeleri veri kalitesiyle sınırlı. S7 canlı API/MCP ve SaaS ayrı ürün yol haritasında; bu yayın için gerekli değil.
