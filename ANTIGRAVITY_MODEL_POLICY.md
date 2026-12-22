# Antigravity — Gemini model ve kredi politikası v1.4.2

Codex primary, Antigravity secondary, cloud-first. Kaynak kontrolü: 2026-12-22. Model kataloğu hesap, Google planı, istemci, bölge ve yönetici ayarına bağlıdır. ChatGPT Plus, Google AI Pro erişimi anlamına gelmez. Ücretli plana geçiş/API kredisi kullanma kararı Derin'e aittir.

## Model kataloğu ve kullanım
- Gemini Neon: Lead/planner ve kritik inceleme hedefi; Medium, High, Extra seçenekleri mevcut katalogda desteklenir. Paid Google AI Pro/Ultra veya uygun enterprise/trial erişimi gerekir.
- Gemini Carbon: Product Manager / Software Architect için üst seviye alternatif planlama ve inceleme hedefi, Medium (desteklenirse); Neon yedeği. Fiyat veya kalite sıralaması garanti edilmez.
- Gemini Helium: odaklı uygulama, kodlama, UI/UX, QA ve paralel worker işleri için varsayılan hedef. Tüm bireysel planlarda listelenir; model varsayılanı High olabildiğinden Medium hedefini seçiciden doğrula.
- Gemini Hydrogen: Helium kullanılamadığında yedek uygulama modeli. Tüm bireysel planlarda listelenir. Medium hedefi; gerektiğinde High.
- Orchestrator: uygun hesaplarda tek oturumda planner ve executor arasında native görev devri. Varsayılan planner Neon, executor Helium (Helium yoksa Hydrogen). Özel seçim destekleniyorsa ayarla; desteklenmeyen Remote veya managed istemcide gösterilen preset ve gerçek model ile çalış. Native Orchestrator, Studio Lead rolünün ürün/kalite sorumluluğunu ortadan kaldırmaz; executor ayrı bir custom sub-agent olarak sayılmaz.
- Gemini Argon, Gemini 3.8/3.7/3.6 Flash, Gemini 3.1 Pro güncel katalogda Enterprise seçenekleri olarak listeleniyor, kişisel hesapta varsayma. Claude modellerini varsayılan olarak seçme; kullanıcının ayrı tercihi gerekir.

## Adaptive track policy (önerilen hedefler)
| Track | Lead / planner | Executor / worker hedefi | Eşzamanlı custom worker |
| --- | --- | --- | --- |
| Fast | Neon Medium (direkt; plan gerekmezse kısa uygulama) | Helium Medium (gerektiğinde) | 0–1 |
| Standard | Orchestrator: Neon Medium | Helium Medium | 0–3 |
| Engineering | Orchestrator: Neon High | Helium Medium; karmaşık slice High gerekçeli | 0–3 |
| Critical | Neon Extra (desteklenirse), yoksa High; native Orchestrator uygun ise | Helium High veya Lead doğrudan denetim | 0–3 |

Neon/Orchestrator erişimi yoksa Lead Helium Medium (Fast/Standard), Helium High (Engineering), Helium Extra veya High (Critical); Helium yoksa Hydrogen aynı erişilebilir seviyede. Carbon erişimi varsa Neon alternatifi olarak kullanılabilir. Free/Google AI Plus kullanıcıları Helium/Hydrogen ile çalışabilir; otomatik ücretli yükseltme yok. Medium yoksa en yakın uygun erişilebilir seviyeyi kullanıcıya bildir. Orchestrator yapılandırma seçeneği yoksa doğrudan Lead modelini seç ve native specialist çağrısını yalnız doğrulanabilir şekilde kullan. Track sınıflandırması UI/model ayarını otomatik değiştirmez.

## Native model bindings
Antigravity custom subagent YAML model alanı resmi olarak `pro`, `flash`, `inherit` seviyelerini destekler. Bu YAML'a gemini-neon, gemini-helium veya thinking/effort gibi belgelenmemiş alanlar ekleme. Aşağıdaki model isimleri hedef, tier ise gerçek yapılandırmadır. Platformun pro/flash çözümlemesi için sabit model eşleştirmesi varsayılmaz. Native çağrı sırasında gerçek model/effort gösteriliyorsa kaydet; farklıysa raporla. Kesin model zorunluysa istemci seçicisinde desteklenen ayrı oturumla role-based görev ver veya Lead devralır; bunu otomatik native model yönlendirmesi olarak raporlama.
| Role ID | Native name | YAML tier | Tercih edilen gerçek model | Effort hedefi |
| --- | --- | --- | --- | --- |
| lead | lead | pro | Gemini Neon | Medium |
| ui_ux_designer | ui-ux-designer | flash | Gemini Helium | Medium |
| frontend_developer | frontend-developer | flash | Gemini Helium | Medium |
| backend_developer | backend-developer | flash | Gemini Helium | Medium |
| motion_designer | motion-designer | flash | Gemini Helium | Medium |
| qa_engineer | qa-engineer | flash | Gemini Helium | Medium |
| seo_performance | seo-performance | flash | Gemini Helium | Medium |

## Execution and budget
- Fast/Standard Medium her iki tier için hedef; Engineering/Critical yalnız risk gerektirirse yükseltilir. Model sağlayıcı ve kullanıcı planına göre gerçek kredi tüketimini /usage veya istemci göstergeleri üzerinden ölç; veri yoksa N/A. Hiçbir tasarruf oranı garanti edilmez.
- Tek Lead/entegratör. Native Orchestrator etkinse gereksiz ikinci planlama ayağı veya aynı iş için ekstra worker açma. Ayrı custom agents sadece bağımsız, paralel, sınırlı task packet gerektiğinde; iç içe sub-agent yok. En fazla 3 custom worker politika sınırı, doğrudan ürün concurrency ayarı değil.
- Her worker için base SHA, write scope, kabul kriterleri, bağımlılık, bütçe ve 0–3 seçili skill. Aynı dosyada tek yazar. Modelin otomatik seçiminden bağımsız olarak gerçekte kullanılan skill ve test kanıtı dön.
- Bir worker hatasında önce brief'i daralt, bir kez tekrar dene; karmaşık auth, algoritma, güvenlik, AI veya mimari risklerinde Lead/üst model incelemesi. Tekrar hata veya kritik risk varsa release BLOCKED. Ücretli kapasite ve yeni izin için açık onay, prod deploy için ayrı onay.
- Yerleşik native roller desteklenmiyorsa sırayla aynı role-contract ile çalış ve gerçek model/araç eksikliklerini açıkla.

## Gerçek ortam ayarı
Antigravity App: Settings > Models (veya Models & Usage) > Orchestrator Settings. Erişiliyorsa Planner Gemini Neon, Medium; Executor Gemini Helium, Medium. Fast doğrudan Neon Medium veya free fallback; Standard varsayılan Orchestrator, Engineering/Critical için model/effort seçicisinden gerekçeli yükselt. Remote preset ayarlanamıyorsa fiili preset'i raporla. CLI /model veya /effort yalnız desteklendiği yerde kullan. Sonraki konuşmada seçili model/effort ve native ajan çağrısını test et.
Official reference: https://antigravity.google/docs/models/ ; https://antigravity.google/docs/subagents/ ; https://antigravity.google/docs/remote-agents/
