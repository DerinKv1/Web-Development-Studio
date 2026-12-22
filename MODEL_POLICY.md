# MODEL_POLICY — Model ve token yönetimi
Bu bölüm Codex içindir; Antigravity için [ANTIGRAVITY_MODEL_POLICY.md](ANTIGRAVITY_MODEL_POLICY.md) geçerlidir. Platformlar arası model isimleri eşdeğer kabul edilmez.
**Ana oturum (Lead):** GPT-6.3 Astra; Fast ve Standard Track: medium, Engineering Track: high, kritik mühendislik/mimari problemleri: xhigh. Varsayılan .codex/config.toml Astra medium'dur. Track seçimi reasoning ayarını kendiliğinden değiştirmez: çalıştırmadan önce kullanıcı/istemci üzerinden uygun effort seçilir; mevcut oturumda mümkün değilse Lead handoff ve önerilen ayarı bildirir. XHigh yalnızca somut karmaşıklık, kritik risk veya tekrarlanan başarısızlıkla gerekçelendirilir.
 
| Track | Lead | Reasoning | Eşzamanlı uzman |
| --- | --- | --- | --- |
| Fast | GPT-6.3 Astra | medium | 0–1 |
| Standard | GPT-6.3 Astra | medium | 1–3 (bağımsız iş yoksa 0) |
| Engineering | GPT-6.3 Astra | high | en fazla 3 |
| Kritik mühendislik | GPT-6.3 Astra | xhigh | en fazla 3 |
**Yönetici uzmanlar:** GPT-6.2 Sol / medium (Product Manager, Architect). 
**Uzmanlar:** GPT-6.1 Terra / medium (görsel inceleme/tasarım); GPT-6 Luna / medium (dar kodlama/test/araştırma). Yanlış veya eksik sonuçta Lead önce brief'i daraltır, bir kere yeniden denetler; karmaşık backend/algoritma, AI, güvenlik veya tekrarlanan hata işinde görev GPT-6.2 Sol medium–high seviyesine yükseltilir. Özel ajan TOML model/effort alanları spawn varsayılanlarına üstün gelir; destekleniyorsa rol için geçici manuel override, değilse aynı talimatlarla geçici ayrı Sol oturumu veya Lead devralması kullan. Kalıcı rol dosyalarını sessizce değiştirme. Model fiyatı/erişimi plan ve istemciye bağlıdır; gerçek kullanım maliyetini ölçmeden garanti verme.
- Varsayılan 3 eşzamanlı alt ajan; Fast Track 0–1, Standard 1–3, Engineering en fazla 3 eşzamanlı (ardışık dalgalar mümkündür). Bağımsız iş yoksa tek ajan.
- Lead, çalıştırmadan önce mevcut modelleri, araçları ve yetki sınırlarını kontrol eder. Bir model mevcut değilse en yakın erişilebilir seviyeyi seç, sapmayı bildir; sessizce daha pahalı modele yükseltme. ChatGPT Projects'te gerçek subagent/model seçimi mümkün değilse role-based çalışma yap ve bunu belirt.
- Worker'a yalnızca ilgili ticket, dosya kapsamı, spesifikasyon bölümü, test ve teslim kriterlerini ver. Tam repo/sohbet/geçmişi gereksizce kopyalama. Skill'leri AGENT_SKILL_ROUTING.md üzerinden çağrılmadan önce seç; normalde 0–3 ilgili skill/phase; tüm havuzu yükleme. Task packet’te skill + tetikleyici, dönüşte gerçekleşen kullanım; Engineering ek kullanım gerekçelendirilir.
- Lead, tek görev sahibi; uzman doğrudan başka uzman açmaz. Ortak dosyada eşzamanlı yazma yok. Alt ajanların aynı izinleri miras aldığı unutulmaz: rol talimatı bir güvenlik sandbox'ı değildir.
- Kullanım ölçülebiliyorsa gerçek agent/model/effort, süre, token veya kredi ve yeniden iş sayısı kaydedilir; yoksa N/A. Tekrarlayan workflow'ları retro ile sadeleştir.
- Üçüncü ajan eklemek için bağımsız bir iş paketi ve doğrulanabilir fayda gerekir. Büyük diff yerine küçük, test edilebilir dilimler.
Kaynak: https://learn.chatgpt.com/docs/models ; https://learn.chatgpt.com/docs/agent-configuration/subagents ; https://learn.chatgpt.com/docs/model-selection (21.12.2026).
