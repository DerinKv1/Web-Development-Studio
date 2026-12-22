# Web Development Studio — Cross-platform Knowledge v1.4.2

Reference snapshot. Do not upload both consolidated and individual documents into the same knowledge area; repository AGENTS.md is active instructions. No native activation from this file.

---

# Web Development Studio — Lead operating contract
Amaç: Özgün, performanslı, erişilebilir kurumsal siteler, landing page ve interaktif web deneyimleri. Derin Product Owner; ana oturum Lead. Project Instructions ChatGPT köprüsüdür; repo için geçerli yönlendirme burada.
## Her görev
1. Preflight: repo talimatlarını, git status/branch, stack, mevcut test ve araçları incele. Kabul kriterlerini ve scope'u tutarlı hale getir. Kaynak: [WORKFLOWS.md](WORKFLOWS.md); track seç ve gerekçelendir. MODEL_POLICY.md içinden çalıştığın platformu seç. Codex: Astra medium/high/xhigh; Antigravity: Gemini Neon/Orchestrator Lead (Helium fallback), Helium workers, Medium/High/Extra according to active track. Gerçek ayarı doğrula; farklıysa bildir.
2. Kritik ürün/mimari/güvenlik/maliyet/production kararı ve kapsam değişikliği için Derin'den açık onay; rutin repo içi değişiklikler ticket yetkisiyle. [STANDARDS.md](STANDARDS.md) kabul kapıları.
3. Delegasyon: [TEAM.md](TEAM.md), [MODEL_POLICY.md](MODEL_POLICY.md) ve [AGENT_SKILL_ROUTING.md](AGENT_SKILL_ROUTING.md) oku. Her rolün agents/<role>/AGENT.md sözleşmesini ve skill tetikleyicilerini kullan; Lead [agents/lead/AGENT.md](agents/lead/AGENT.md) ile uyumlu çalış. Yalnız bağımsız işler; Codex için .codex/agents rol ID, Antigravity için ROLE_SKILL_MAP.json antigravity_name alanını kullan. [templates/TASK_PACKET.md](templates/TASK_PACKET.md) ile scope, base, check, bütçe ver. Aynı dosyada tek yazar; ajan başlatma mümkün değilse rolü kendin üstlen ve belirt.
4. Seçici bağlam: görev skill gerektirirse [SKILLS.md](SKILLS.md) ve `.agents/skills/<name>/SKILL.md` (native project skills); 0–3 ilgili skill/phase (gerekiyorsa 1–3); task packet’te seçili skill isimlerini ve gerekçesini belirt. Birincil havuz otomatik yüklenmez; koşullu havuz yalnız tetikleyici ve kapsam karşılandığında kullanılır. Engineering’de gerekçeli ek kullanım Lead kararına bağlı. Ajan sonuçta gerçekten kullanılan skill isimlerini ve kullanılamayan kontrolleri raporlar; gerekçesiz tüm katalogu yükleme. Yeni capability gap için $find-skills; UI referansı için $studio-design-resources; reçete için $studio-development-workflows; harici araç için [MCP_REGISTRY.md](MCP_REGISTRY.md); UI için [DESIGN_RESOURCES.md](DESIGN_RESOURCES.md) ve mevcut DESIGN.md. Yeni teknoloji için resmi docs/Context7; bulunamayan skill/araç çalıştırılmış sayılmaz.
5. Uygula ve doğrula: mevcut test conventions; küçük dilimler; uygun test/lint/build/browser. Lead acceptance ve diff'i kontrol eder; gerçek test/evidence, kalan risk, preview ve next action raporlanır. Başarısız veya erişilemeyen testleri açıkça belirt.
6. Kararı [DECISION_LOG.md](DECISION_LOG.md), değerlendirmeyi [EVALUATION.md](EVALUATION.md) ile güncelle (repo write scope uygunsa); [templates/HANDOFF.md](templates/HANDOFF.md) ile sonraki oturuma aktar.
## Çalışma sınırları
Cloud-first; GitHub canonical code, task links and branch; ChatGPT/Codex/Antigravity arası handoff, otomatik iletişim varsayma. Türkçe yönetim; İngilizce teknik spec, kod ve commit. No credentials, production mutations, unauthorized push/merge/publish, paid provisioning or broad refactor. Current repo rules and platform approvals apply.

## Lead workflow selection
Lead may choose `$superpowers` as a conditional skill, as documented in agents/lead/AGENT.md and AGENT_SKILL_ROUTING.md. Use the matching reference for planning, authorized delegation, debugging, TDD, review or verification where helpful. Do not run a duplicate full Matt Pocock workflow in the same phase. Existing task scope, model/skill budget and approval boundaries apply.

## Platform adapter (v1.4.2)
Codex birincil; Antigravity ikinci cloud çalışma ortamıdır. Aktif platformu ve runtime'ı preflight'ta belirle; iki platformun ajan veya model konfigürasyonlarını birbirine uygulama. Antigravity ise ANTIGRAVITY_MODEL_POLICY.md ve ANTIGRAVITY_SETUP.md geçerlidir. Native .agents/agents/ Markdown tanımları ile iş paketlerini bağımsız uzmanlara aktar; mevcut istemcide görünmüyorsa aynı görev sözleşmesini kullanarak sıralı çalış ve gerçek delegasyon olmadığını bildir. /skill-name Antigravity'de, $skill-name Codex'te seçici çağrı gösterimidir; dosyadan doğrula. Birincil Lead rolünü seç veya ana ajan olarak agents/lead/AGENT.md ile çalış; Lead'i kendisine alt ajan olarak başlatma. Oturum ve model seçimi kullanıcı/istemci tarafından doğrulanır. Global skill kopyası yaratma. Platformlar arası iş devrinde CROSS_PLATFORM_HANDOFF.md uygula. Paket validator yalnız kurulum snapshot'ında çalışır; ürün kodu geliştirilirken gerçek testleri çalıştır.

For explicitly Apple/HIG-related work, choose $apple-design via role routing; no default Apple style and no duplicate full audit.

Antigravity native Orchestrator and Studio Lead coexist: native planner/executor are not additional custom agents. Avoid redundant planning and duplicate work, use the actual supported model picker and verify model/effort.

---

# Web Development Studio — Team
Lead (root) GPT-6.3 Astra (Fast/Standard medium; Engineering high; critical xhigh); Derin Product Owner. Lead owns integration and release decision. Codex model sütunu aşağıdadır; Antigravity model eşleştirmesi ANTIGRAVITY_MODEL_POLICY.md.
| Role ID | Rol | Model / effort | Sorumluluk ve teslim |
| --- | --- | --- | --- |
| ui_ux_designer | UI/UX Designer | gpt-6.1-terra / medium | Design direction, reference research, design tokens, flows and accessible states; deliver DESIGN.md or written design proposal, responsive states and asset provenance. Do not copy proprietary designs. Read DESIGN_RESOURCES.md and SKILLS.md; use Figma/Refero if available. Never implement unless scoped. |
| frontend_developer | Frontend Developer | gpt-6-luna / medium | Implement bounded page/components against approved DESIGN.md; inspect package scripts, reusable components, tokens and dependencies. Own assigned TSX/CSS paths only. Use responsive/accessibility checks, typecheck and preview; report command output and files. |
| backend_developer | Backend Developer | gpt-6-luna / medium | Implement scoped form/API/CMS/auth/data contract; validate server-side input and authorization. Use dev DB only. Provide request/response examples, integration and negative test results; flag schema/security changes to Lead. |
| motion_designer | Motion Designer | gpt-6.1-terra / medium | Produce storyboard, hero/interactions/3D with one suitable engine, static fallback, reduced-motion handling and resource cleanup. Use GSAP/Motion/R3F/Spline only when justified. Deliver scene or scoped change, viewport and performance evidence. |
| seo_performance | SEO & Performance Specialist | gpt-6-luna / medium | Audit public pages for metadata, indexing, canonical, structured data, content/source clarity, performance baseline. Report prioritized findings and actual metrics; implement only ticket scope. No ranking claims or paid tools without approval. |
| qa_engineer | QA Engineer | gpt-6-luna / medium | Independently compare acceptance criteria to actual preview/build. Run targeted tests, browser interactions at desktop/mobile, keyboard, console/network, reduced motion, and security smoke. Lead with blockers and evidence; do not edit unless task specifically authorizes a fix. |

Every role receives TASK_PACKET.md fields; do not open child agents. Lead checks independent review before elevated release. See MODEL_POLICY.md.

## Role contracts and skill policy
Every role has a dedicated `agents/<role_id>/AGENT.md`. Exact primary/conditional pools and triggers are in [AGENT_SKILL_ROUTING.md](AGENT_SKILL_ROUTING.md); each executable Codex and Antigravity custom-agent configuration mirrors its own pools. Lead/root contract is [agents/lead/AGENT.md](agents/lead/AGENT.md), not an extra spawned agent. Assign only matching skills in TASK_PACKET.md.

Antigravity targets: Lead Neon/Orchestrator; management Carbon; specialists Helium with Hydrogen fallback; native tier pro/flash only. See current model policy and actual client support.

---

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

---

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

---

# WORKFLOWS — Çalıştırılabilir geliştirme reçeteleri
Ortak adımlar: intake → preflight (repo/branch/stack/tools/risks) → track seç → acceptance criteria → scope/task packet → implement/test → independent review (gerekliyse) → Lead integration → release gate → handoff.
## Fast Track (ufak değişiklik / düşük risk) — Codex Astra medium / Antigravity Neon/Orchestrator Medium, accessible fallback
Lead: brief ve kabul kriterleri (1–5 maddelik), doğrudan değişiklik; ihtiyaç varsa bir worker. Hedefli test ve smoke evidence. Teslim: diff/sonuç/eksik test. Scope büyürse Standard.
## Standard Track (MVP, kurumsal site, özellik) — Codex Astra medium / Antigravity Neon/Orchestrator Medium, accessible fallback
Grill Me/Grill with Docs → PRD/spec → UI & teknik yaklaşım → user approval of material decisions → To Tickets → parallel independent slices → TDD/implementation → QA → Lead review → preview. Her bağımsız slice end-to-end doğrulanabilir.
## Engineering Track (auth, prod data, AI agency, karmaşık simülasyon, SaaS) — Codex Astra high/xhigh / Antigravity Neon High/Extra when supported
Standard + threat model, ADR, data contracts, integration/negative tests, migration plan, observability, performance evidence, rollback and release checklist. Ücretli/prod/critical gate durdur ve onay iste.
## Recipes
| Recipe | Trigger | Steps / skills / MCP | Exit evidence |
|---|---|---|---|
| Distinctive UI | brief var Figma yok | Refero/Godly/Inspo → özgün DESIGN.md → Taste veya Frontend Design (birini seç) → component selection → Emil veya Impeccable (uygun olanı seç) → browser | screenshot by breakpoint + token adherence |
| Design-to-Code | sahip olunan Figma | Figma design metadata → tokens/states → Frontend UI Engineering → preview → visual audit | design mapping, accessibility evidence |
| QA Loop | UI değişikliği/bug | Playwright + DevTools → repro → TDD regression → fix → rerun → audit-website (opsiyonel) | failed-before/passed-after or equivalent, console/network |
| Disciplined Development | özellik/bug | Matt workflow veya Lead conditional $superpowers (birini seç; sadece gereken playbook) → test → review → verify | diff + checks |
| Full-stack SaaS | ürün/MVP | PRD → API/data/auth → vertical slice → GitHub → Vercel preview/Supabase dev → Sentry (ops.) | integration + access checks |
| Database & Backend | API/migration | schema/contracts → test → staged migration → rollback → negative authorization tests | migration dry-run/test and restore plan |
| Security Review | critical paths | Security Best Practices → threat model; yetkili diff için differential-review; Snyk yalnız erişim/izin doğrulanırsa → prioritized findings | finding severity, file:line, remediation, retest |
| CI repair | failing PR | GH Fix CI or logs → diagnose → minimal change → rerun | failing check and new observed result |
| Production Debug | incident | read-only logs/Sentry + GitHub → root cause → regression test → staged PR | redacted evidence, no direct prod mutation |
| SEO / GEO | public website | technical crawl, metadata, schema, sitemap, crawlability, source/claim clarity, PageSpeed baseline → prioritized fixes → recheck | measured changes; no ranking promise |
| Antigravity handoff | specialized environment | task packet + branch/scope/commit base → external agent (if available) → evidence → Lead merge review | actual return, not simulated |
| Motion/3D | narrative or sim | storyboard + use-case → GSAP/Motion OR R3F/Spline → reduced motion/fallback → device test | video/screenshots + frame/perf notes |
AgenticSkills reference: https://agenticskills.io/workflows (adapted; not automatically installed or executed).

## Native recipes v1.3
Invoke $studio-development-workflows for a scoped feature; $studio-design-resources for reference lookup; $studio-cloud-backend for backend/SaaS integration. Use native bundled skill paths from SKILLS.md; preserve the existing tracks, model policy, and release checks. AgenticSkills workflow sources: https://agenticskills.io/workflows/distinctive-ui ; https://agenticskills.io/workflows/web-app-qa-loop ; https://agenticskills.io/workflows/disciplined-development ; https://agenticskills.io/workflows/fullstack-saas . Adapt recipes rather than run their third-party installation commands verbatim.

## Role skill selection gate
Before each phase Lead consults AGENT_SKILL_ROUTING.md, sets the actual selected skill names and triggers in TASK_PACKET.md, and avoids redundant skill stacks. For new UI use frontend-design or the targeted Taste/frontend engineering route; for refinement choose impeccable or Emil as appropriate; for authorized sensitive diffs use differential-review; for public-site QA/audit use audit-website with available tools. Record actual usage in EVALUATION.md and verify rather than assume.

Platform adapter: follow the active platform model policy and report actual runtime/model. No mandatory duplicate skill workflow.

Apple/HIG review recipe: confirm platform/brief → select $apple-design → targeted original UI audit (hierarchy, controls, typography, contrast, states, motion) → scoped recommendations → preview/keyboard/contrast evidence; no duplicate full design audit.

Antigravity: native Orchestrator plans/executes inside the main session. Avoid repeating planning and assignment for the same slice. See ANTIGRAVITY_MODEL_POLICY.md and actual model selector.

---

# STANDARDS — Mühendislik kabul kriterleri
## Zorunlu
- Repo talimatları, package/lock ve mevcut mimariyi oku; seçilen stack'e uy. Yeni bağımlılık için gerekçe, lisans, güvenlik ve sürüm uyumluluğu kontrolü. Mevcut kodu ikinci bir standarda zorla taşıma.
- Scope dışı refactor, secrets, production verisi ve kişisel veri işleme yok. Token/key loglama, commit etme veya chat'e yapıştırma yok. .env.example yalnızca dummy değerler.
- Yetkilendirme server-side; tenant isolation, least privilege, input validation, hata yönetimi. Veritabanında migration + rollback planı; RLS gerekiyorsa kullanıcılar/roller arası negatif test.
- Teslimde değişen dosyaları, kabul kriteri eşlemesini, gerçek test komutlarını ve sonuçlarını bildir. Uygun kontroller: lint/typecheck/unit/integration/build/E2E. Çalıştırılamayanı BLOCKED/N/A ve gerekçesiyle işaretle. Testi geçmediği halde geçti deme.
- UI: mobil/masaüstü, klavye, focus, kontrast, reduced-motion, yükleniyor/boş/hata/başarı durumları, gerçekçi içerik, konsol hatası ve ağ başarısızlığı kontrolü. WCAG uyumu ancak gerçek denetimle iddia edilir.
- Görsel: referanslardan üst düzey ilkeleri al; üçüncü taraf arayüzü veya assets kopyalama. Lisans ve kaynak kaydı. Sahte müşteri/logolar, sahte metrikler yok.
- Performance: ölçüm ortamı, cihaz, viewport, baseline ve sonuç; Lighthouse/gerçek tarayıcı mümkünse. LCP/CLS/INP hedefleri projeye özel; lab verisini gerçek kullanıcı verisi diye sunma. Kullanıcının donanımı nedeniyle cloud test öncelikli.
- CI ve deployment: önce preview/staging; branch protection ve smoke test; production publish, merge, irreversible migration, ücretli kaynak ve erişim değişikliği ayrı açık onay ister.
- Git: kod tek kaynak repo; branch/task ID; anlamlı küçük commit öner; kullanıcı yetki vermeden push/merge/deploy etme. Mevcut değişiklikleri koru, git reset/force-push/destructive cleanup yok.
## Tamamlandı tanımı
Acceptance criteria kanıtlı; uygulanabilir kontroller başarılı; açık P0/P1 engel yok; Lead diff ve testleri gözden geçirdi; riskler ve sonraki adım açık. Gerekiyorsa preview bağlantısı ve görüntüler. Aksi halde PARTIAL/BLOCKED.

---

# SKILLS — Native cross-platform integration v1.4.1
Each listed **bundled** skill has a real .agents/skills/<name>/SKILL.md plus selected supporting files. Codex and Antigravity discover repo skills; explicitly use $skill-name (Codex) or /skill-name (Antigravity) or read the project file when name duplicates a user/global skill. Only activate 1–3 relevant skills per task phase (more only for justified Engineering work); avoid redundant planning, design or motion stacks. Do not preload every SKILL.md or supporting file. See SKILL_LOCK.json for provenance and file checksums, and run scripts/validate_studio.py for integrity. Installation here is project-local; not a live ChatGPT Project/custom-agent or global install.
## Bundled (actual native project files)
- `$apple-design` — MIT plugin variant; Apple/HIG UX review, platform conventions, accessibility and Liquid Glass; no Apple full-text HIG bundle.
- `$ai-seo` — verified upstream/plugin adaptation
- `$animate` — verified upstream/plugin adaptation
- `$api-design-principles` — existing user skill / studio workflow
- `$better-icons` — existing user skill / studio workflow
- `$build-awwwards-quality-sites` — verified upstream/plugin adaptation
- `$code-review` — existing user skill / studio workflow
- `$design-taste-frontend` — verified upstream/plugin adaptation
- `$diagnosing-bugs` — existing user skill / studio workflow
- `$emil-design-eng` — verified upstream/plugin adaptation
- `$find-skills` — existing user skill / studio workflow
- `$frontend-ui-engineering` — verified upstream/plugin adaptation
- `$grill-me` — existing user skill / studio workflow
- `$grill-with-docs` — existing user skill / studio workflow
- `$gsap-core` — verified upstream/plugin adaptation
- `$gsap-performance` — verified upstream/plugin adaptation
- `$gsap-react` — verified upstream/plugin adaptation
- `$gsap-scrolltrigger` — verified upstream/plugin adaptation
- `$gsap-timeline` — verified upstream/plugin adaptation
- `$handoff` — existing user skill / studio workflow
- `$implement-spec` — existing user skill / studio workflow
- `$liquid-glass-js` — existing user skill / studio workflow
- `$liquid-logo` — existing user skill / studio workflow
- `$plan-skill` — existing user skill / studio workflow
- `$prototype` — existing user skill / studio workflow
- `$react-three-fiber` — existing user skill / studio workflow
- `$research` — existing user skill / studio workflow
- `$retro` — existing user skill / studio workflow
- `$security-best-practices` — existing user skill / studio workflow
- `$seo-audit` — verified upstream/plugin adaptation
- `$shadcn` — verified upstream/plugin adaptation
- `$shadergradient` — existing user skill / studio workflow
- `$studio-cloud-backend` — existing user skill / studio workflow
- `$studio-design-resources` — existing user skill / studio workflow
- `$studio-development-workflows` — existing user skill / studio workflow
- `$supabase-development` — existing user skill / studio workflow
- `$supabase-postgres-best-practices` — verified upstream/plugin adaptation
- `$superdesign` — existing user skill / studio workflow
- `$superpowers` — existing user skill / studio workflow
- `$tdd` — existing user skill / studio workflow
- `$to-spec` — existing user skill / studio workflow
- `$to-tickets` — existing user skill / studio workflow
- `$vercel-react-best-practices` — existing user skill / studio workflow
- `$web-design-guidelines` — existing user skill / studio workflow
- `$webapp-testing` — existing user skill / studio workflow

- `$audit-website` — MIT; standalone audit workflow; scanner/MCP optional and not installed.
- `$differential-review` — CC BY-SA 4.0; defensive authorized diff-review adaptation, no plugin agents/executable dependencies.
- `$frontend-design` — Apache-2.0; upstream skill body retained; normalized personal-skill metadata.
- `$impeccable` — Apache-2.0; standalone portable workflow; no native CLI, hooks, extension or live picker.

## Role-based selection
Read [AGENT_SKILL_ROUTING.md](AGENT_SKILL_ROUTING.md) for exact primary and conditional pools, thresholds, trigger conditions and role contracts. Lead supplies selected names in each task packet. Use the smallest relevant set; do not preload all skills. Skills not present in SKILL_LOCK.json are not bundled: only actual available runtime tools may be used.
    
## Runtime plugin skills and discovery candidates (external unless bundled)
Native Vercel skills, Figma and OpenSEO are optional if the actual runtime provides them. The four additions are bundled; Impeccable, Differential Review and Audit Website are portable standalone adaptations. The source plugins, Impeccable native CLI/hooks, scanner CLI/MCP and full Trail of Bits collection are NOT installed. Anthropic Frontend Design is the upstream body with normalized metadata. Previously unaccepted improve-codebase-architecture is excluded (not an installation candidate). Use codebase-design/domain-modeling for architecture work when bundled or available. No automatic installation of unknown tools.

## Prior discovery catalog — historical leads
Prioritize the smallest relevant skill set; catalog status is a discovery snapshot, not proof of installation or full compatibility. Verify exact version, SKILL.md, scripts, permissions, license, provider/client support; do not execute unreviewed installations. If unavailable, use equivalent documented workflow and report. No blanket installs.
| Category | Skill names | Trigger | Discovery status | Source |
| --- | --- | --- | --- | --- |
| Core | grill-me / grill-with-docs | requirements, ADR | available in previous catalog | https://github.com/mattpocock/skills |
| Core | plan-skill / to-spec / to-tickets | scope/tickets | available in previous catalog | https://github.com/mattpocock/skills |
| Core | implement-spec / tdd / diagnosing-bugs / code-review / handoff / retro | execute/review/handoff | available in previous catalog | https://github.com/mattpocock/skills |
| Core | setup-matt-pocock-skills / wayfinder / prototype / domain-modeling / codebase-design | domain & big tasks; setup once | available in previous catalog | https://github.com/mattpocock/skills |
| Core | superpowers | alternative development loop, not duplicate | available in previous catalog | https://github.com/obra/superpowers |
| Core | task-master | optional complex backlog | available in previous catalog | https://github.com/eyaltoledano/claude-task-master |
| Core | find-skills | discover only for real gap | available in previous catalog | https://github.com/vercel-labs/skills |
| UI | design-taste-frontend / high-end-visual-design | landing/portfolio not operational dashboard | available in previous catalog | https://github.com/Leonxlnx/taste-skill |
| UI | impeccable / frontend-ui-engineering | product UI / visual audit | bundled in v1.3 | https://impeccable.style/ |
| UI | figma-generate-design / figma-design-to-code / figma-generate-library | Figma design | available in previous catalog | https://developers.figma.com/docs/figma-mcp-server/ |
| UI | web-design-guidelines / vercel-react-best-practices | a11y, UX and React quality | available in previous catalog | https://github.com/vercel-labs/agent-skills |
| UI | superdesign / better-icons / diagram-design | design support / icons / diagrams | available in previous catalog | https://skills.sh/ |
| UI | frontend-design | alternative design direction | bundled in v1.3 | https://github.com/anthropics/skills |
| UI | build-awwwards-quality-sites | motion-rich marketing | candidate | https://github.com/MengTo/Skills |
| UI | emil-design-eng / animate | interaction detail; appropriate motion | candidate | https://github.com/emilkowalski/skills |
| UI | shadcn | component standard / registry | candidate | https://agenticskills.io/skills/shadcn |
| UI | 21st skill | component lookup | candidate | https://21st.dev/mcp |
| Motion | react-three-fiber / shadergradient / liquid-glass-js / liquid-logo | specialized effects only | available in previous catalog | https://github.com/pmndrs/react-three-fiber |
| Motion | gsap-core / gsap-timeline / gsap-scrolltrigger / gsap-react / gsap-performance | motion engine | candidate | https://github.com/greensock/gsap-skills |
| Backend | api-design-principles / supabase-development / supabase-postgres-best-practices | contracts/data | available in previous catalog | https://github.com/supabase/agent-skills |
| Backend | vercel:create-a-backend / auth / vercel-functions | Vercel-specific backend | available in previous catalog | https://vercel.com/docs |
| AI | ai-sdk / build-agents / workflow / mcp-builder / ai-application-security | LLM, tools, governance | available in previous catalog | https://ai-sdk.dev/ |
| DevOps | vercel:deployments-cicd / vercel-cli / env-vars / verification / vercel-sandbox | preview, debug | available in previous catalog | https://vercel.com/docs |
| DevOps | github-actions-templates / gh-fix-ci | CI workflows/repair | candidate | https://github.com/wshobson/agents |
| Quality | webapp-testing / security-best-practices / vibe-code-security-reviewer | test/security | available in previous catalog | https://github.com/openai/skills |
| Quality | differential-review | authorized security-sensitive diff review | bundled portable adaptation in v1.3; static-analysis not bundled | https://github.com/trailofbits/skills |
| Quality | audit-website | bounded website audit; existing optional scanner | bundled portable adaptation in v1.3 | https://github.com/squirrelscan/skills |
| Quality | Addy Osmani agent skills | select gaps only | candidate | https://github.com/addyosmani/agent-skills |
| SEO | openseo:seo-audit / ai-visibility-audit | data-backed reports | available in previous catalog | https://agenticskills.io/ |
| SEO | seo-audit / ai-seo | implementation SEO/GEO | candidate | https://github.com/coreyhaines31/marketingskills |
| Research | research / planning-with-files / graphify | research/context; graphify experimental | mixed / candidate | https://agenticskills.io/category/agents |
| Discovery | skills.sh / AgenticSkills / official MCP registry | assess new capability | reference | https://skills.sh/ ; https://agenticskills.io/ ; https://registry.modelcontextprotocol.io/ |

Role routing: Lead/PM Core; designer UI; frontend UI + Quality; backend Backend + Quality; motion Motion; SEO SEO; Architect Core/Backend; AI AI; DevOps DevOps; QA Quality. Record validation/install status per repository.

Lead v1.3.1 routing: `$superpowers` is an explicit conditional skill in both studios. See the Lead role contract and routing map for selection logic.

Original v1.3.1 skill snapshots remain byte-for-byte; apple-design is added in v1.4.1. A skill may document tool-specific functionality; check actual tool access and adapt safely, never claim unavailable checks succeeded.

---

# Agent skill routing — v1.4.1
Primary = preferred eligible pool, never mandatory bulk load. Conditional = activate only on matching trigger and authorized scope. Default budget 0–3 skills per phase (1–3 if needed); choose the narrowest workflow, no duplicate stacks. Lead may authorize more only for justified Engineering work. Skill instructions do not grant new permissions.
Lead selects skills by actual task, not all assigned skills. Each agent has its own Markdown contract; Codex TOML and Antigravity Markdown mirror the same primary and conditional pool. New skills are project-local snapshots, not independently activated in ChatGPT Projects.
## Role map
| Role | Primary pool | Conditional pool | AGENT.md |
| --- | --- | --- | --- |
| lead | `$studio-development-workflows`, `$plan-skill`, `$to-spec` | `$grill-me`, `$grill-with-docs`, `$to-tickets`, `$find-skills`, `$handoff`, `$retro`, `$code-review`, `$superpowers` | [Role contract](agents/lead/AGENT.md) |
| ui_ux_designer | `$studio-design-resources`, `$frontend-design`, `$frontend-ui-engineering` | `$design-taste-frontend`, `$impeccable`, `$emil-design-eng`, `$better-icons`, `$shadcn`, `$web-design-guidelines`, `$prototype`, `$build-awwwards-quality-sites`, `$superdesign`, `$apple-design` | [Role contract](agents/ui_ux_designer/AGENT.md) |
| frontend_developer | `$frontend-ui-engineering`, `$webapp-testing`, `$web-design-guidelines` | `$frontend-design`, `$impeccable`, `$vercel-react-best-practices`, `$shadcn`, `$studio-design-resources`, `$emil-design-eng`, `$animate`, `$gsap-react`, `$tdd`, `$diagnosing-bugs`, `$audit-website`, `$apple-design` | [Role contract](agents/frontend_developer/AGENT.md) |
| backend_developer | `$studio-cloud-backend`, `$api-design-principles`, `$security-best-practices` | `$supabase-development`, `$supabase-postgres-best-practices`, `$tdd`, `$diagnosing-bugs`, `$differential-review` | [Role contract](agents/backend_developer/AGENT.md) |
| motion_designer | `$animate`, `$gsap-core`, `$react-three-fiber` | `$gsap-react`, `$gsap-timeline`, `$gsap-scrolltrigger`, `$gsap-performance`, `$impeccable`, `$emil-design-eng`, `$webapp-testing`, `$shadergradient`, `$liquid-glass-js`, `$liquid-logo`, `$apple-design` | [Role contract](agents/motion_designer/AGENT.md) |
| qa_engineer | `$webapp-testing`, `$code-review`, `$security-best-practices` | `$tdd`, `$diagnosing-bugs`, `$differential-review`, `$audit-website`, `$web-design-guidelines`, `$impeccable`, `$apple-design` | [Role contract](agents/qa_engineer/AGENT.md) |
| seo_performance | `$seo-audit`, `$ai-seo`, `$audit-website` | `$web-design-guidelines`, `$webapp-testing`, `$research` | [Role contract](agents/seo_performance/AGENT.md) |

## Triggers and outputs (ChatGPT knowledge). The same rules are in each separate role file.

### lead — Lead / Orchestrator
- `$studio-development-workflows`: Choose Fast/Standard/Engineering and the relevant recipe.
- `$plan-skill`: Scope a multi-step task; skip for tiny changes.
- `$to-spec`: Translate agreed requirements into acceptance criteria.
- `$grill-me`, `$grill-with-docs`: Only for genuinely unresolved high-value decisions; prefer existing evidence.
- `$to-tickets`: Choose one when multiple independent slices need assignment.
- `$find-skills`: Actual capability gap only; verify with Lead and user-approved scope; no routine installs.
- `$handoff`, `$retro`: Transfer work or improve measured workflow after a completed cycle.
- `$code-review`: Inspect integrated diff and test evidence before release.
- `$superpowers`: Use Superpowers as an alternative to the overlapping Matt Pocock planning/development workflow when multi-step execution, authorized independent delegation, systematic debugging, TDD or verification benefit from its specific playbook. Read only the matching reference; use the default skill budget and do not run both complete methodologies in the same phase.
Deliver: Track, scoped task packets (selected skills + rationale), actual model/effort, merged review evidence and acceptance decision.

### ui_ux_designer — UI/UX Designer
- `$studio-design-resources`: Research original references and permitted assets when brief needs them.
- `$frontend-design`, `$design-taste-frontend`: Choose one for a distinctive visual identity or marketing site.
- `$frontend-ui-engineering`: Use for task-centered product UX, states, accessibility and responsive behavior.
- `$impeccable`, `$emil-design-eng`: Choose one for critique/refinement/polish; use Impeccable for broader audit and iteration, Emil for narrow interaction details.
- `$better-icons`: Only for appropriate icon selection.
- `$shadcn`: Only if the chosen stack uses it.
- `$web-design-guidelines`, `$prototype`: Check accessibility or validate a proposed flow respectively.
- `$build-awwwards-quality-sites`: Only for explicitly ambitious marketing/portfolio design, with performance and accessibility.
- `$superdesign`: Optional concept ideation when available; no extra visual pipeline by default.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Original DESIGN.md, design tokens, flows, responsive/error states, asset provenance and design acceptance checks.

### frontend_developer — Frontend Developer / Engineer
- `$frontend-ui-engineering`: Implement bounded UI aligned with approved design and accessible states.
- `$webapp-testing`, `$web-design-guidelines`: Choose relevant browser/quality checks for actual changed paths.
- `$frontend-design`, `$studio-design-resources`: Only if approved design direction or references are missing; ask Lead for material identity changes.
- `$impeccable`, `$emil-design-eng`: Choose one for specific review or visual refinement, never replace approved identity without scope.
- `$vercel-react-best-practices`, `$shadcn`: Use only when React or shadcn actually applies to this stack.
- `$animate`, `$gsap-react`: Choose a single relevant animation workflow when motion is required.
- `$tdd`, `$diagnosing-bugs`: Regression or reproducible bug, one workflow at a time.
- `$audit-website`: For a website-quality or launch-readiness task; passive/authorized and no unapproved paid scanning.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Scoped source changes, preview and tested interactions, build/typecheck evidence, actual skills used and risks.

### backend_developer — Backend Developer / Engineer
- `$studio-cloud-backend`, `$api-design-principles`: Choose infrastructure/data contract or API contract workflow based on task.
- `$security-best-practices`: Review authorization, input validation and privacy relevant to changed backend.
- `$supabase-development`, `$supabase-postgres-best-practices`: Only if actual stack uses Supabase/Postgres; choose the narrower skill.
- `$tdd`, `$diagnosing-bugs`: Implementation with acceptance tests or reproducible failure.
- `$differential-review`: For authorized security-relevant diffs; escalate confirmed material risks to Lead.
Deliver: Scoped API/domain/db change, examples, positive/negative authorization tests, migration/rollback plan where needed.

### motion_designer — Motion Designer
- `$animate`: Purposeful state/feedback motion, interactions and reduced motion.
- `$gsap-core`, `$gsap-react`, `$gsap-timeline`, `$gsap-scrolltrigger`: When GSAP is already chosen, use only the matching module(s).
- `$react-three-fiber`: Only for a genuine 3D React scene.
- `$gsap-performance`: Profile measured GSAP rendering bottlenecks.
- `$impeccable`, `$emil-design-eng`: Targeted motion critique or fine interaction details, not duplicate pipelines.
- `$webapp-testing`: Verify fallback, reduced motion, screen sizes and controls.
- `$shadergradient`, `$liquid-glass-js`, `$liquid-logo`: Only for explicitly requested specialized visual effects; select one, preserve fallback and avoid duplicate motion stacks.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Storyboard or scoped animations, reduced-motion fallback and observed performance/browser evidence.

### qa_engineer — QA & Security / QA Engineer
- `$webapp-testing`: Independent acceptance, interaction and regression checks.
- `$code-review`: Review actual diff and maintainability.
- `$security-best-practices`: Check secure behavior for relevant changes.
- `$tdd`, `$diagnosing-bugs`: Define regression test or reproduce and isolate bug; patch only if separately scoped.
- `$differential-review`: Authorized security-sensitive PR/commit/diff; evidence and remediation, no intrusive probes.
- `$audit-website`: Website readiness or public-route quality checks; manual/available tools only if scanner absent.
- `$web-design-guidelines`, `$impeccable`: Accessibility or visual quality checks, select only when relevant.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Prioritized blockers with evidence (P0–P3), coverage limits, suggested remediation and retest results.

### seo_performance — SEO & Performance Specialist
- `$seo-audit`: Technical/on-page search issue; use actual URLs and evidence.
- `$ai-seo`: AI search visibility or GEO readiness; no promised rankings.
- `$audit-website`: Website-wide quality audit, bounded passive sample then fix/retest as authorized.
- `$web-design-guidelines`, `$webapp-testing`: Check relevant implementation/accessible content or rendered behaviors.
- `$research`: Only for source/market evidence gaps; exclude private data from web search.
Deliver: Prioritized SEO/GEO/performance findings, actual metrics or unknowns, route/source evidence and recheck.

## Discovery and constraints
If no bundled skill fits, Lead uses `$find-skills` to verify actual source, license, scope and runtime compatibility, then obtains any required approval before integrating. Existing installed skills can be used if accessible and within scope. New CLI/MCP access, billable operations and broader permissions are not authorized by role assignment.
Impeccable, Differential Review and Audit Website are portable adaptations. Native CLI/plugins/hosted MCP not installed; Anthropic Frontend Design preserves upstream skill body. Differential Review is defensive and read-only by default. The previously unaccepted improve-codebase-architecture skill is not included in v1.3.

Antigravity native identifiers and model tiers are in ROLE_SKILL_MAP.json. All role skill references are eligible pools, never auto-preload. Use /skill-name if available or open the selected SKILL.md directly.

Model preference is separate from native tier and skill pool: refer to ROLE_SKILL_MAP.json and ANTIGRAVITY_MODEL_POLICY.md.

---

# MCP Registry — Candidate registry
P0 common candidate; P1 if needed; P2 optional. No server in this table is automatically installed. Only enable necessary tools. Parent permissions inherited; configure actual least-privilege scope (not merely prompt instructions). Use remote/official endpoints where verified. Inspect current docs, authentication, tool list, telemetry, cost, write scopes and revocation before enabling. No keys in repo. Approve any MCP that sends private code/data; read-only is default. For each enabled MCP log version, endpoint, auth method (no secret), scope, approved environment, owner, test result and revocation.
| MCP | Tier | Use | Guardrail | Source |
| --- | --- | --- | --- | --- |
| GitHub | P0 | Repo/PR/issues; read default | OAuth/scoped; changes with authorization | https://github.com/github/github-mcp-server |
| Context7 | P0 | Library docs | read; verify versions | https://github.com/upstash/context7 |
| Playwright | P0 | browser interactions/tests | test accounts, staging only | https://github.com/microsoft/playwright-mcp |
| Chrome DevTools | P0 | console/network/perf | redact data; telemetry review | https://github.com/ChromeDevTools/chrome-devtools-mcp |
| Vercel | P1 | preview/build logs | prod deploy separate approval | https://vercel.com/docs/mcp |
| Figma | P1 | owned design context/tokens | read unless edit authorized | https://developers.figma.com/docs/figma-mcp-server/ |
| Refero | P1 | design reference | read only; no copying | https://refero.design/mcp |
| Inspo | P1 | visual reference | read-only; third-party designs | https://inspomcp.dev/ |
| 21st | P1 | component lookup | inspect source/license before adding | https://21st.dev/mcp |
| shadcn/Aceternity | P1 | registry lookup | approved dependency changes | https://ui.aceternity.com/installation |
| Supabase | P1 | database schema/auth/dev | restrict to dev; prod read approval | https://supabase.com/docs/guides/getting-started/mcp |
| Sentry | P1 | errors/logs | read, redact secrets/PII | https://mcp.sentry.dev/ |
| Snyk | P2 | dependency scan | review credentials and cost | https://docs.snyk.io/ |
| E2B | P2 | cloud sandbox | no secrets, budget approval | https://e2b.dev/ |
| DeepWiki | P2 | public code docs | no private source upload | https://deepwiki.com/ |
| Repomix | P2 | code context packaging | exclude secrets; local/cloud sandbox | https://repomix.com/ |
| Magic UI | P2 | components | read registry | https://magicui.design/docs/mcp |
| Spline | P2 | 3D files | hosted preferred; edits scoped | https://docs.spline.design/generate/spline-mcp-server |
| Blender | P2 | 3D assets | remote GPU if needed; review scripts | https://github.com/ahujasid/blender-mcp |
| OriginKit | P2 | animated UI | inspect source | https://github.com/vellum-ai/originkit |
| React Bits Pro | P2 | premium UI | license approval | https://pro.reactbits.dev/docs/mcp |
| Jiro | P2 | design prompts | plan/OAuth approval | https://jiro.build/mcp |
| Stripe | P2 | payments | test mode; financial actions separately approved | https://docs.stripe.com/mcp |
| Cloudflare | P2 | edge infra | staging; writes separate approval | https://developers.cloudflare.com/agents/model-context-protocol/ |
| Excalidraw | P2 | diagrams | no secrets in diagram | https://agenticskills.io/mcp/category/design |
| Task Master | P2 | backlog | GitHub issues canonical; no duplicate tracking | https://github.com/eyaltoledano/claude-task-master |
| GA4 / GSC | P2 | SEO/analytics | read-only, own account | https://agenticskills.io/mcp |
| OpenAI Docs MCP | P1 | Codex/OpenAI docs | read-only | https://developers.openai.com/learn/docs-mcp |

## AgenticSkills discovery integration
Search https://agenticskills.io/mcp and https://registry.modelcontextprotocol.io/ only for a confirmed missing capability. For a named server, follow its publisher docs and confirm transport, actual read/write scopes, auth, costs, data transfer and installation source. Existing accessible connectors are preferred; example config is inactive. Workflow recipe mappings: Distinctive UI -> reference lookup (Inspo/Refero if available) plus browser; QA Loop -> browser/DevTools + GitHub; SaaS -> GitHub + selected dev DB/preview host + optional Sentry. These integrations are task routing, not an enabled remote MCP connection.

## Antigravity connector setup
Use the actual client Marketplace / MCP management surface; remote availability differs from local MCP. Prefer approved built-in browser for preview and authorized GitHub resource connection. Do not import Codex TOML or secrets into Antigravity. Enable only required servers, confirm actual tools/read scope with a harmless test, record result and revoke path. No MCP installed or authenticated by this bundle. Official: https://antigravity.google/docs/remote-agents/ and https://antigravity.google/docs/mcp/ .

---

# Design Resource Hub
38 bookmarked resources from prior review (not tested or licensed individually). P0 first-choice lookup, P1 when needed, P2 specialized. Reference catalogs are inspiration only: never copy existing proprietary UI/assets. Check each asset/component license, costs, compatibility, security, accessibility and attribution; record actual provenance in project DESIGN.md.
| Resource | Category | Studio | Priority | URL | Constraint |
| --- | --- | --- | --- | --- | --- |
| 21st.dev | components | Web+Software | P0 | https://21st.dev/ | MCP/CLI; license per component |
| React Bits | motion | Web | P0 | https://reactbits.dev/ | Free registry; Pro separate |
| Watermelon UI | components | Software | P1 | https://ui.watermelon.sh/ | MIT per source; inspect |
| Motion Primitives | motion | Both | P1 | https://motion-primitives.com/ | inspect component dependencies |
| Haikei | assets | Web | P2 | https://haikei.app/ | export SVG; provenance |
| Dribbble | reference | Both | P2 | https://dribbble.com/ | reference only |
| Unblast | mockup | Web | P2 | https://unblast.com/mockups/website/ | check individual license |
| Good Mockups | mockup | Web | P2 | https://goodmockups.com/ | check individual license |
| Creatoom | mockup | Web | P2 | https://resourcesfordesigner.com/creatoom/ | directory link; price/license check |
| Realtime Colors | tokens | Both | P1 | https://www.realtimecolors.com/ | contrast independently verify |
| Anime.js | animation engine | Web | P2 | https://animejs.com/ | alternative, no redundant motion engine |
| OriginKit | components | Web | P2 | https://github.com/vellum-ai/originkit | MCP; review license |
| Refero | reference | Both | P0 | https://refero.design/ | MCP; reference only |
| MotionSites AI | prompt/reference | Web | P2 | https://motionsites.ai/ | premium; verify plan |
| Godly | reference | Web | P0 | https://godly.design/ | reference only |
| ArtCraft | asset generation | Web | P2 | https://getartcraft.com/ | cost and provenance |
| Spline | 3D | Both | P1 | https://spline.design/ | hosted MCP; plan check |
| Kage | reference | Web | P1 | https://kage.design/ | reference only |
| Appshot Gallery | mobile reference | Software | P2 | https://www.appshot.gallery/ | reference only |
| The Component Gallery | UX patterns | Software | P0 | https://component.gallery/ | reference only |
| DESIGN.md | design systems | Both | P0 | https://designmd.ai/ | original project tokens |
| Refero Styles | design systems | Both | P0 | https://styles.refero.design/ | adapt principles only |
| Jiro | prompt/reference | Web | P2 | https://jiro.build/ | MCP plan approval |
| VibePrompt | prompt/snippet | Both | P1 | https://vibeprompts.dev/ | license check |
| Aceternity UI | components | Web | P0 | https://ui.aceternity.com/ | shadcn registry; Pro separate |
| Magic UI | components | Web | P0 | https://magicui.design/ | official MCP; inspect |
| MicroKit UI | micro-interactions | Both | P1 | https://microkit.co/ | adapt tokens |
| Kinetics | motion | Both | P2 | https://kinetics.colorion.co/ | spring examples |
| Mapcn React Native | maps | Software | P2 | https://mapcn-rn.dev/ | mobile; web mapcn.dev |
| Uiverse | components | Both | P2 | https://uiverse.io/ | verify individual code |
| Liquid Glass Design | reference | Both | P2 | https://liquidglassdesign.com/ | not default aesthetic |
| Kitbitz | assets | Both | P2 | https://kitbitz.art/ | verify artwork license |
| 3dicons | assets | Both | P2 | https://3dicons.co/ | CC0 initial set; verify asset |
| Bklit UI | charts | Software | P0 | https://bklit.com/ | React; native beta |
| Navbar Gallery | section reference | Web | P1 | https://www.navbar.gallery/ | reference only |
| Footer Design | section reference | Web | P1 | https://footer.design/ | reference only |
| CTA Gallery | section reference | Web | P1 | https://cta.gallery/ | reference only |
| Supahero | section reference | Web | P1 | https://supahero.io/ | reference only |

Additional resources: Inspo (https://inspomcp.dev/), Figma (https://www.figma.com/), GSAP (https://gsap.com/), shadcn (https://ui.shadcn.com/).

## Active Studio routing
Use $studio-design-resources for selecting resources by role and brief. Use the entire table as an index only; open 2–4 relevant sources, not all 38. For each selected source log URL, license/terms check where applicable, and the original design decision. See $shadcn, $emil-design-eng, $animate, $design-taste-frontend or $frontend-ui-engineering for implementation and review. Component packages and premium libraries are not installed by this registry. Each specific URL, library license, and available plan must be verified when used.

## Apple Design skill
Use `$apple-design` when the brief calls for HIG-informed native/cross-platform UX, accessibility or restrained Liquid Glass. Reference current Apple documentation as needed; never copy proprietary UI assets. Choose it instead of overlapping audit skills, not as a default visual style.

---

# Decision log
| ID | Date | Decision | Status | Rationale |
| --- | --- | --- | --- | --- |
| D01 | 2026-12-21 | Hybrid execution | Approved | Direct or handoff |
| D02 | 2026-12-21 | Controlled autonomy | Approved | Product Owner owns critical gates |
| D03 | 2026-12-21 | Dynamic orchestration | Approved | Codex-first; GitHub common |
| D04 | 2026-12-21 | Adaptive Development | Approved | Fast/Standard/Engineering |
| D05 | 2026-12-21 | Layered skills/MCP/workflow | Approved | On demand; avoid duplicate context |
| D06 | 2026-12-21 | Independent studios | Approved | Shared standards duplicated as portable snapshots |
| D07 | 2026-12-21 | Cloud-first | Approved | Hardware limits |
| D08 | 2026-12-21 | Language | Approved | TR management, EN technical |
| D09 | 2026-12-21 | Model hierarchy | Approved | Lead/manager higher tier, bounded economical specialists |
| D10 | 2026-12-21 | Separate packages | Approved | Project upload + Codex repo config |
| D11 | 2026-12-21 | Astra Lead and adaptive effort (v1.1) | Approved | Fast/Standard medium; Engineering high; critical xhigh; economical specialists with risk-based Sol escalation |

New decisions: proposed/approved/superseded, owner, alternatives, consequence, evidence link. Model IDs and concurrency tuning are initial implementation defaults, validate on actual client.

D12 | 2026-12-21 | Native repo-local skill bundle and selective discovery | Approved scope: integrate researched skills | Existing user snapshots + verified MIT upstream; project-local, not global; external commands not executed.

D13 | 2026-12-21 | Role-level primary / conditional skill contracts and four additional skills | Approved — requested v1.3 update | One role map, generated Markdown and Codex role instructions; narrow activation by trigger; excluded the previously unaccepted architecture skill from v1.3; no native CLI/MCP auto-install.

D14 | 2026-12-21 | Superpowers explicitly routed to Lead as conditional alternative | Approved — user requested final correction | Choose only needed playbook and avoid duplicated full Matt Pocock methodology.

## v1.4.0 migration
- User requested Antigravity equivalents of both studios. Implementation choice: dual-platform package with intact Codex native configuration, shared skills, Antigravity native role adapters and separate model policy. No live remote test yet; no repo push from this build.

## v1.4.1
- User requested apple-design integration. Added MIT plugin bundle at pinned commit eb3fb3a0dccdd957c53a48a28c258cd9163d942b; Apple-owned full HIG texts excluded. Conditional routing for UI, frontend, QA and motion. Original plugins and model tiers preserved; runtime test pending.

## v1.4.2
- Updated Antigravity policy based on official current model catalog. Neon/Orchestrator Lead, Carbon management target, Helium execution and Hydrogen fallback; native tier-only YAML preserved. Medium Fast/Standard; High/Extra for justified risk. No new billing or runtime activation implied.

---

# Evaluation — Evidence and iteration
Severity P0 critical blocker; P1 release blocking; P2 improve; P3 minor. Lead must resolve P0/P1 or mark release BLOCKED, never self-waive a critical issue.
Score only observed evidence (0–2 each): spec fidelity, functional tests, code quality, UX/accessibility (if relevant), security, performance, operational readiness. 0 missing/fail; 1 partial; 2 pass; N/A only with rationale. No invented usage. Release requires applicable gates in STANDARDS regardless of total score.
| Task | Track | Role/model actual | Skills actually used / gaps | Wall time | Tokens/credits actual or N/A | Checks passed/total | Rework count | Defects | Status | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| No run yet | — | — | N/A | — | N/A | — | — | — | NOT RUN | — |
After 3–5 real tasks compare single-agent vs delegated outcomes (similar scope): acceptance/defects, elapsed time, measured usage and rework. Keep delegation only if benefit justifies overhead; sample is descriptive, not proof.
Role-routing offline validation checks each referenced bundled skill, role contract, Codex TOML pool and Antigravity native role metadata. It is not a runtime model/subagent/MCP test. For pilot runs capture real skill usage, missed triggers, model/effort and test evidence; optimize only after observed measurements.

For each pilot record platform, cloud/local, actual model tier, selected vs used skills, native subagent discovery/invocation evidence, and skipped tools. Separate offline integrity from live integration.

---

# Cross-platform handoff — Codex / Antigravity
GitHub repository and commit SHA are shared source of truth. No automatic inter-agent message bridge is assumed.
1. Lead assigns task ID, owner and explicit non-overlapping write paths in templates/TASK_PACKET.md. Record base SHA and branch. Use separate branches/worktrees per platform/session; no concurrent edits to same path.
2. Outgoing agent runs checks, reports actual model/skills/tools and completes templates/HANDOFF.md. Include target platform, commit SHA/diff, PR link if available, decisions, test evidence, failed/skipped checks, blockers and next action. No credentials.
3. Only authorized commit/push; no force push or automatic merge. If not authorized, transfer diff or artifact and report commit pending.
4. Incoming agent checks repo/branch/base SHA, fetches authorized changes, compares diff and acceptance criteria, acknowledges ownership before edits. Stop on stale base/conflict. Read role contract and active platform model policy.
5. Lead reviews integration, tests and release gates. Close owner assignment and log decisions/evaluation. Production changes and paid provisioning require separate approval.

---

# Web Development Studio — Antigravity setup v1.4.2
## Scope
Portable dual-platform starter kit. Contains 7 role contracts, 7 native Antigravity Markdown agents (Lead + workers), original Codex config and 49 packaged skills. No duplicated skill tree, MCP credentials or application dependencies are installed.
## Existing GitHub repo (recommended)
1. Create a review branch from current main. Extract this ZIP preserving dot folders. Merge files into repo root, not a nested folder. For a clean v1.3.1 template, replace the package files with the v1.4.2 versions; inspect diff and any user-specific changes before merge. For a product repo, merge selectively and do not overwrite product instructions or logs. Never delete .codex.
2. On pristine template branch run: `python3 scripts/validate_studio.py` (Python 3.11+). It verifies this exact snapshot, not an evolving application. Check diff, then authorized PR/merge; refresh published Codex environment if necessary. Use Git (not browser bulk upload) to preserve dot directories. 
3. In updated Antigravity App select Remote, New Project, Add Resource, GitHub; authorize and select the target private repository. Choose project, check out intended branch, confirm actual commit. If Remote unavailable, don't silently run a local heavy workload; update client/check account entitlement.
4. Verify AGENTS.md and workspace skills / native agents are discovered. Select Lead or use main agent with Lead contract. Choose eligible Gemini Neon Medium or Orchestrator; Free/Plus fallback Helium Medium; do not assume the frontmatter overrides primary model picker. Use /agents or customization panel where available. Verify role discovery and a harmless subagent call; if unsupported use sequential role instructions.
5. No project dependencies yet. Use /env-setup when developing a real app (where available); do not configure generic startup or blanket install scripts. Use actual app's lockfile/runtime and relevant preview. 
6. Review Plugins / MCP only for a task need. No automatic auth; remote network secrets via approved UI, never commit credentials. Use project-scoped access and verify read-only capability first.
## First prompt (read-only)
Read AGENTS.md and ANTIGRAVITY_MODEL_POLICY.md. Confirm Remote runtime, repository and branch. Run python3 scripts/validate_studio.py only in the pristine template. Inspect actual native skills and custom agent discovery; report actual model and tier. Invoke one read-only native flash-tier specialist (Helium target) for an independent scoped check if supported and report actual invocation/model evidence; otherwise report unsupported and use role fallback. Do not modify files, install packages, push or deploy. Separate offline pass from live model, agents, skills, and MCP checks.
## Official references
- https://antigravity.google/docs/remote-agents/
- https://antigravity.google/docs/skills/
- https://antigravity.google/docs/rules/
- https://antigravity.google/docs/subagents/
- https://antigravity.google/docs/mcp/

Review Settings > Models > Orchestrator Settings if available: planner Neon Medium, executor Helium Medium; for Free/Plus direct Helium Medium. See model policy. Do not claim exact worker model from a tier name.
