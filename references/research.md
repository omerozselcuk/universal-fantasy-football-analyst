# Araştırma ve kaynak standardı
1. Önce resmî platform kuralı ve fikstür; sezon/oyun modu uyuşmalı. Ardından UEFA/lig maç raporları, izinli API-Football, FotMob, Sofascore, FBref gibi sağlayıcıların erişilebilir ve ilgili metrikleri. Üçüncü taraf metrikleri resmî fantasy istatistiği olarak varsayma.
2. İstatistik aday sıralamasından sonra haber: resmî kulüp ve federasyon, basın toplantısı, güvenilir muhabir/ajans; muhtemel 11 siteleri ikincil. Kaynak yayın tarihi, olay tarihi, erişim zamanı ve zaman dilimi. Birbirini kopyalayan haberler bağımsız kanıt değildir.
3. İstatistik eksikse `unknown`; model varsayımı açıkça etiketlenir. Yüzde kesinliği için veri veya kalibrasyon gerekir. Çelişkiyi saklama. Deadline öncesi yeniden kontrol öner, otomatik izleme iddiası yok.
4. Fantasy fiyatı ve mevkisi gerçek futbol mevkiinden farklı olabilir. Kullanıcı satış fiyatını kontrol et; mevcut fiyatla karıştırma.
## Başlangıç kaynakları (7 Aralık 2026)
- Agent Skills: https://agentskills.io/specification
- UCL 2026/27: https://www.uefa.com/uefachampionsleague/news/025f-0fd4b42cc0a7-74498b7df63b-1000/
- FPL 2026/27: https://www.premierleague.com/en/news/2174909/ ve https://fantasy.premierleague.com/help/faqs
- Kulüp platformları: `docs/CLUB-PLATFORMS.md` ve `platforms/catalog.json`.
- API-Football: https://www.api-football.com/documentation_v3 ; lig/sezon bazında veri kapsamını kontrol et.

## Anahtarsız araştırma sırası
- Fiyat/mevki/sahiplik: kullanıcının oyun ekranı veya izinli resmî platform kaynağı.
- Fikstür/sonuç/istatistik: UEFA, lig ve kulüp sayfaları; erişilebilir FotMob, Sofascore, Understat veya diğer kaynaklar yalnızca ilgili metrik tanımı doğrulanırsa.
- Haber: resmî kulüp ve basın toplantısı; güvenilir ajans/muhabir ile çapraz kontrol.
- Aynı sağlayıcıdan farklı sayfalar bağımsız kaynak sayılmaz. Erişilemeyen kaynakta izinli alternatife geç.
- Otomatik scraping, giriş engeli aşma ve ticari veri yeniden dağıtımı varsayılan değildir. Ticari kullanım hakları ayrıca doğrulanır.
- API çağrıları varsayılan olarak kapalıdır. Ücretsiz sağlayıcı araştırmaları, otomatik veri toplama, cache ve SaaS bu kişisel sürümün ön koşulu değildir.
