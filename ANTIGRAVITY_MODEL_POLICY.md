# Antigravity — Model ve kredi politikası
Codex primary; Antigravity secondary. Ana ajan için model seçicisinde erişilebilir Pro seviyesini seç. Native agent model alanı pro/flash/inherit sınıflarıdır; kesin model sürümü ve düşünme seçenekleri istemci/plan tarafından belirlenir. Codex medium/high/xhigh parametrelerini Antigravity YAML'ına yazma.
| Track | Lead hedefi | Düşünme hedefi (desteklenirse) | Eşzamanlı uzman |
| --- | --- | --- | --- |
| Fast | Pro | Medium/normal | 0–1 |
| Standard | Pro | Medium/normal | 0–3 |
| Engineering | Pro | High/deep | En fazla 3 |
| Critical | Pro | Mevcut en derin uygun seviye, gerekçeli | En fazla 3 |
Medium seçeneği yoksa normal varsayılanı kullan; gerçek ayarı raporla, eşdeğer olduğunu iddia etme. Track seçimi model/effort ayarını otomatik değiştirmez.

## Native rol eşleştirmesi
| Role ID | Native agent name | Tier |
| --- | --- | --- |
| lead | lead | pro |
| ui_ux_designer | ui-ux-designer | flash |
| frontend_developer | frontend-developer | flash |
| backend_developer | backend-developer | flash |
| motion_designer | motion-designer | flash |
| qa_engineer | qa-engineer | flash |
| seo_performance | seo-performance | flash |

- Lead tek entegratör; bağımsız iş yoksa subagent yok. En fazla üç paralel uzman politika sınırıdır, platform ayarı olduğu varsayılmaz.
- Flash uzman bir kez daraltılmış brief ile yeniden denenebilir; kritik mimari, güvenlik, karmaşık algoritma veya tekrar eden hata halinde Lead Pro düzeyinde kendisi inceleyebilir veya mevcut istemcinin desteklediği geçici Pro uzmanı kullanabilir. Kalıcı ajan ayarını sessizce değiştirme.
- Her worker: yalnız ilgili görev paketi, base SHA, dosya sahipliği, 0–3 ilgili skill, kabul kriteri, test ve bütçe. Alt ajan başka ajan başlatmaz. Gerçek kullanımı /usage veya istemci göstergelerinden kontrol et; erişilemiyorsa N/A.
- Native rol çağrısı / model seçimi desteklenmiyorsa sıralı role-based fallback ve gerçek model raporu. Model veya MCP erişimi varmış gibi raporlama yapma.
- Ücretli kapasite, dış servis, gizli veri, deploy ve yetki değişiklikleri ayrı açık onay gerektirir. Kredi tüketimi garanti edilmez.
Sources: https://antigravity.google/docs/subagents/ ; https://antigravity.google/docs/remote-agents/
