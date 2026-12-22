# Antigravity — Gemini model ve kredi politikası v1.4.3

Codex primary, Antigravity secondary, cloud-first. Derin'in onayladığı iki seviyeli model politikası: **Lead Gemini Neon High; bütün alt ajanlar Gemini Helium Medium.** Product Manager ve Software Architect dahil tüm uzmanlar aynı ekonomik seviyede; kritik mimari, ürün kararı, güvenlik ve entegrasyon sorumluluğu Lead'de. Model kataloğu hesap, bölge, plan ve istemciye bağlıdır; yeni ücretli kapasite veya API harcamasını otomatik etkinleştirme.

## Model settings and Adaptive Development
| Track | Lead / planner | Executor / all custom workers | Eşzamanlı custom worker |
| --- | --- | --- | --- |
| Fast | Neon High | Helium Medium | 0–1 |
| Standard | Neon High | Helium Medium | 0–3 |
| Engineering | Neon High | Helium Medium | 0–3 |
| Critical | Neon High (Lead direct review) | Helium Medium | 0–3 |

Track yalnızca işin planlama, test, doğrulama ve delegasyon derinliğini belirler; modeli kendiliğinden değiştirmez. Extra/Max veya üst worker modeli kullanma ancak Derin açıkça isterse. Lead için Neon yoksa Helium High, Helium yoksa Hydrogen High; worker için Helium yoksa Hydrogen Medium. Fallback'i açıkça raporla, ücretli plan otomatik seçme. Google AI Free/Plus'ta Neon bulunmayabilir; ChatGPT Plus Google AI Pro değildir. Carbon veya üçüncü taraf modeller varsayılan değil.

Google AI Pro/Ultra veya uygun başka planlarda native Orchestrator destekleniyorsa planner Neon High ve executor Helium Medium seç. Fast görevlerde kısa plan ve doğrudan uygulama; gereksiz native handoff ve ek custom worker açma. Native planner/executor ikinci bir Studio Lead veya custom subagent değildir. Remote preset özelleştirmesi mevcut değilse fiili preset'i raporla; direkt Neon High seçeneğini kullanabilirsin.

## Native role bindings
Native custom agent YAML alanı yalnız `pro`, `flash`, `inherit` model tier seviyelerine göre yapılandırılır. Lead pro, tüm worker'lar flash. Bu tier'ların Neon/Helium veya effort'a birebir çözümlendiğini varsayma. Kesin model hedefi ve Medium/High ayarı gerçek istemci seçicisinde doğrulanır. Belgelenmemiş model ID veya effort alanı ekleme. Native model/effort gösterilemiyorsa bilinmiyor diye raporla; kesin kontrol gereken görevde desteklenen ayrı oturumla hedef modeli seç veya Lead devralır. Model hedefi uyuşmuyorsa otomatik pahalı modele yükseltme.
| Role ID | Native name | YAML tier | Model hedefi | Effort |
| --- | --- | --- | --- | --- |
| lead | lead | pro | Gemini Neon | High |
| ui_ux_designer | ui-ux-designer | flash | Gemini Helium | Medium |
| frontend_developer | frontend-developer | flash | Gemini Helium | Medium |
| backend_developer | backend-developer | flash | Gemini Helium | Medium |
| motion_designer | motion-designer | flash | Gemini Helium | Medium |
| qa_engineer | qa-engineer | flash | Gemini Helium | Medium |
| seo_performance | seo-performance | flash | Gemini Helium | Medium |

## Token and quality controls
- Lead tek entegratör. Worker yalnız bağımsız, sınırlandırılmış iş paketi olduğunda çağrılır; aynı dosyada tek yazar. En çok 3 custom worker politika sınırı, platform ayarı olduğu varsayılmaz. Alt ajanlar başka ajan başlatmaz.
- Worker'a yalnız task ID, base SHA, gerekli dosyalar, 0–3 seçili skill, kabul kriteri ve bütçe. Tüm repo/sohbeti tekrar kopyalama. Sonuçları test kanıtıyla dön; Lead nihai incelemeyi yapar.
- Hata halinde brief'i daralt, bir kez Medium worker ile yeniden dene; tekrar eden hata veya kritik karar için Lead High incelemesi. Kritik risk çözülemezse release BLOCKED. Üretim, yeni izin ve ücretli kapasite ayrı onaya bağlı.
- Orchestrator native planner/executor mevcutsa aynı slice için ikinci planlama zinciri kurma. Gerçek model, effort, token/kredi, süre ve kaliteyi istemci erişiminden kaydet; bilinmiyorsa N/A. Maliyet tasarrufu oranı garanti edilmez.
- Settings > Models (Models & Usage) > Orchestrator Settings: Planner Gemini Neon High; Executor Gemini Helium Medium. Model picker'dan gerçek modeli onayla; Remote preset bunu desteklemiyorsa farkı raporla. Yeni konuşmada harmless native invocation testiyle tier/model/effort ve skill aktifliğini doğrula.
Official sources: https://antigravity.google/docs/models/ ; https://antigravity.google/docs/subagents/ ; https://antigravity.google/docs/remote-agents/
