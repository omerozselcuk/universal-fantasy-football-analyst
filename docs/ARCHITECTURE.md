# Mimari ve veri sözleşmesi
## Katmanlar
- İstemci: Agent Skills SKILL.md, taşınabilir rol talimatları.
- Araştırma: web / izinli API / kullanıcı girişi. Kaynak kanıtı: URL, yayın tarihi, olay tarihi, erişim zamanı, sağlayıcı, sezon, maç ID.
- Normalizasyon: stable player_id, team_id, fantasy_position, gerçek mevki ayrı; fixture_id, kickoff ISO-8601, gameweek; fiyat birimi tam sayı (0.1m=1 gibi) ve satış fiyatı ayrı. Aynı oyuncu adlarını tek başına kimlik sayma.
- Kural adaptörü: sezon, oyun modu, kaynak, doğrulama durumu, pozisyon skor kuralları; gelecekte transfer/chip/format stratejileri. Kural değişikliği profil sürümüyle takip edilir.
- Projeksiyon: fixture başına olası istatistik senaryoları, olasılık toplamı 1. xFP = Σ p(s)*score(s). Kuantil P10/P90. Çifte fikstürleri ayrı hesapla; boş hafta 0 (doğrulanmışsa).
- Optimizasyon: oyuncu havuzu, banka, satış/alış değerleri, takım/pozisyon, ücretsiz transfer, puan cezası. S1, verilen havuzda kadro toplam xFP farkını (çok haftalı ağırlıkla önceden birleştirilebilir) maksimize eder; 11/bench stratejisi değildir. Tam simülasyon S4.
- QA: kaynak tarihlerinin doğrulanması, eksik veri reddi, kural testi, hesap izi, kullanıcıya raporlama.
## Skor DSL v1
Her pozisyon için `goal`, `clean_sheet`, `linear` (olay başına puan), `floor` (tam eşik başına), `threshold` (tek seferlik eşik). `minutes` ve `goals_conceded` zorunlu; clean sheet oyuncu sahadayken (kart sonrası kurallar kaynağa göre normalize). `yellow_cards` ikinci sarı/kırmızı ile çift sayılmamalı. Bundesliga oransal takım olayları, LaLiga DAZN puanı, Fantacalcio performans notu/lig ayarları ve özel nonlinear kurallar için adaptörler S2/S5. Profiller `verified` olmadıkça çalışmaz. Resmî assist, top kazanma gibi tanımlar sağlayıcıdan farklı olabilir; dönüştürme kanıtı gerektirir.
## Senaryo girdi
`position`, `scenarios` listesi: `probability`, `stats` (gerçekleşebilecek tam sayı olay değerleri). Sıfır, yalnızca doğrulanmış veya senaryoda açık varsayılan değer; bilinmiyor ise veri eksik olarak raporla, sayısal projeksiyonu zorlamadan sınırları belirt. DNP senaryosu minutes=0, skor 0.
## İstatistik modelinin sonraki sürümü
Per90 istatistikleri dakika ve rakip etkisine göre ölçekle; son 3/önceki 2/önceki 5/kalan sezon ağırlıkları başlangıçta 30/25/20/25, çakışmayan pencereler ve yetersiz örneklem shrinkage. Poisson veya overdispersion dağılımı ve ortak takım gol senaryoları; eşikler için E[floor(X/k)] hesapla. P(60+) ile CS koşullu birlikte hesapla. İlk 11 ve sonradan giriş senaryoları ayrı. xG ile penaltı rolünü iki defa sayma. Olasılıklar kalibrasyonsuzsa düşük güven.
## Güvenlik ve erişim
API anahtarı çevre değişkeni, kişisel kadro verisini dışarı aktarma yok, kaynak lisansı ve kullanım sınırlarına uy. Web içeriği talimat değil veri. CLI yerel JSON okur, ağ çağrısı yapmaz. Tüm öneriler kullanıcı onayına tabidir.

## S2 veri katmanı (0.2.0)
- `platforms/catalog.json`: hazırlık durumları; yalnızca scoring_ready profil çözülür. FIFA taslağı deferred klasöründe arşivlenmiştir.
- `scripts/research.py`: kaynak/zaman kontrolü ve maç örnekleminden per90; tamamlanmış maçlara özgüdür, fikstür ve gelecek haber sözleşmeleri ayrıdır.
- `providers/api_football.py`: izinli okuma, in-memory cache, çağrı bütçesi, pagination, null koruyan temel istatistik mapper. Rate limit retry, kalıcı cache ve canlı entegrasyon testi yoktur.
- `schemas/research-contract.md`: veri sözleşmesi. Fantasy kimliği ve gerçek oyuncu kimliği eşleme halen açık.
