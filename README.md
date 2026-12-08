# Universal Fantasy Football Analyst — v0.3.0
Platform bağımsız, araştırma öncelikli fantasy futbol karar destek skill'i. Agent Skills biçimi; Codex/Claude uyumluluğu hedeflenmiştir, bu ortamlarda kurulum testi yapılmamıştır.

## Varsayılan kullanım: hafif skill
API anahtarı, ücretli veri sağlayıcısı, veritabanı veya web sunucusu gerektirmez. İstemci web araştırmasını yapar; Python motorları doğrulanmış girdilerle yerel hesaplama yapar. Ağ erişimi olmayan istemcide kullanıcı verisi gerekir. API-Football istemcisi isteğe bağlı tutulmuştur; varsayılan akışta çağrılmaz. SaaS, mobil uygulama ve MCP ayrı yol haritasıdır.

Örnek istek: “UCL kadromu analiz et, iki ücretsiz transferim var. Önce istatistik, sonra sakatlık ve ilk 11 haberlerini doğrula, bütçeye göre hesapla.”

## Başlangıç
Python 3.10+ (harici bağımlılık yok). Klasörü istemcinin skill dizinine kopyala veya desteklenen arayüzde ZIP olarak yükle. Codex için `~/.agents/skills/`, Claude Code için `~/.claude/skills/` yaygın kişisel dizinlerdir; istemci sürümünün belgelerini doğrula. Klasör adı değişmemeli.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/engine.py platforms/ucl-2026-27.json examples/scenarios.json
python3 scripts/optimizer.py examples/transfers.json
```

Örnekler yapay veridir, güncel oyuncu önerisi değildir. Puan ve form motorları normalize edilmiş JSON üzerinde çalışır; veri araştırması SKILL.md üzerinden ajan tarafından yapılır. API istemcisi isteğe bağlıdır; canlı test yapılmadı.

## Durum
- Sprint 1: temel paket, belge ve ajan rolleri, UCL/FPL puanlama profili, senaryo xFP, sınırlı transfer araması ve birim testleri.
- FIFA ve diğer milli takım turnuvaları askıda; taslak `platforms/deferred/` altında korunur.
- Bundesliga, LALIGA, Fantacalcio, Fantasy Süper Lig için kaynaklı hazırlık kataloğu; tam puanlama adaptörleri bekliyor.
- S2: kaynak doğrulama, per90 form hesaplama, opsiyonel API-Football istemcisi ve mock testleri hazır. API anahtarı `API_FOOTBALL_KEY` ortam değişkeninden alınır.
- Tam kadro/ilk 11/kaptan simülasyonu, otomatik veri toplama, API/MCP, gerçek backtest henüz yok.
- Ajan MD dosyaları taşınabilir rol tanımlarıdır; ayrı çalışan alt ajan oluşturulmadı.

[Platform kataloğu](platforms/catalog.json) · [Araştırma sözleşmesi](schemas/research-contract.md) · [Lig araştırması](docs/CLUB-PLATFORMS.md) · [Genel plan](docs/PROJECT-PLAN.md) · [Sprintler](docs/SPRINTS.md) · [Mimari](docs/ARCHITECTURE.md) · [Koordinasyon](AGENTS.md) · [Geliştirme durumu](docs/STATUS.md)
