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
