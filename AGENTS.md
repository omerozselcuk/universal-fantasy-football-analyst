# Agent orkestrasyonu
Lead bağımlılıkları yönetir; iş emri: görev ID, kaynaklar, dosya sahipliği, kabul kriteri, test, çıktı. Gerçek alt ajan özelliği varsa bağımsız araştırmaları paralel yürüt; değilse aynı rolleri sıralı uygula. Aynı dosyaya eşzamanlı yazma yok. Her ajan kaynak manifesti, varsayımlar, belirsizlikler ve test sonucu döndürür. Lead birleştirir; QA bağımsız denetim yapabiliyorsa uygular, değilse self-review olduğunu belirtir.

| Rol | Dosya alanı | Handoff |
|---|---|---|
| Rules | platforms/ | doğrulanmış profil |
| Statistics | providers/, scripts/research.py, schemas/ | normalize veri |
| Fixture | fixture modeli (gelecek) | rakip etkisi |
| News | araştırma kanıtı | güncel risk |
| Lineup | dakika senaryosu | olasılıklar |
| Projection | scripts/engine.py | xFP |
| Optimizer | scripts/optimizer.py | geçerli kombinasyon |
| Strategy | rapor | kaptan/chip |
| QA | tests/, docs/STATUS.md | test ve eksikler |

S2 görev dağılımı: Rules = kulüp profili kataloğu, Statistics = veri sözleşmesi ve form, Provider (Statistics rolü altında) = API istemcisi, QA = offline test ve eksik profil blokajı. Milli takım iş emirleri askıda.

## v0.3.0 çalışma ilkesi
Web araştırması varsayılan; istatistik → ön projeksiyon → güncel haber → revize projeksiyon → optimizasyon → QA. Alt ajan aracı yoksa sıralı çalışma; canlı API veya sunucu kurma zorunluluğu yok.
