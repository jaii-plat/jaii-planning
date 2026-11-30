# 🎯 JAII Platform — Central Planning, Roadmap & Tracker Epics Hub

> **المستودع المركزي الموحد لإدارة خطط العمل، مقترحات التطوير القادمة (RFCs & Future Work)، وتتبع الملاحم العابرة للأنظمة (Cross-Cutting Tracker Epics) لكافة منصة جاي.**

---

## 📌 الهدف من المستودع (Repository Purpose)

مستودع `jaii-planning` هو **نقطة البداية والمرجع المركزي الموحد (Single Source of Truth)** لأي خطة عمل أو مقترح تطويري يخص منصة جاي:
1. **طرح الأفكار وخطط التطوير (Proposals & Next Work)**: أي عضو في الفريق (Product Managers, Tech Leads, Software Engineers, QA) لديه خطة لتطوير المنصة أو بناء ميزة جديدة يطرحها هنا عبر [قالب مقترحات العمل القادم (RFC/Proposal)](../../issues/new?template=02_rfc_proposal.yml).
2. **الملاحم المركزية الشاملة (Tracker Epics)**: تتبع المشاريع الكبرى التي تتطلب تنفيذاً متزامناً عبر أكثر من مستودع (مثل إضافة نوع طلب جديد، محرك تسوية النزاعات، أو نظام الإشعارات الفورية).
3. **سجل القرارات المعمارية (Architecture Decision Records - ADRs)**: توثيق القرارات التقنية الاستراتيجية المشتركة وتأثيرها على بقية الأنظمة.
4. **خارطة الطريق (Platform Product Roadmap)**: متابعة المعالم الرئيسية (Milestones) والمراحل التشغيلية لمنظومة جاي.

---

## 🌐 منظومة مستودعات منصة جاي (JAII 5-Repository Ecosystem)

تتوزع أعمال التنفيذ البرمجية الفعلية على 5 مستودعات متخصصة، حيث يتم تفكيك كل ملحمة مركزية (Tracker Epic) إلى مهام تنفيذية في المستودعات التالية:

| المستودع (Repository) | النطاق والتقنيات (Scope & Tech Stack) | المشروع في GitHub | المسؤول التقني (Lead) |
| :--- | :--- | :--- | :--- |
| **[`jaii-backend`](https://github.com/jaii-plat/jaii-backend)** | Platform Core, ASP.NET Core Web API, EF Core, MS SQL, Redis, Background SLA Workers, SignalR Hubs, FCM Engine | `JAII 01 — Platform` | `syadmostafa-essam` |
| **[`jaii-frontend`](https://github.com/jaii-plat/jaii-frontend)** | Admin & SuperAdmin Web Portal, Next.js / React, Support Center, Notification Center UI, Configuration Management | `JAII 05 — Admin` | `YasmeenKhalid23` |
| **[`jaii-customer-app`](https://github.com/jaii-plat/jaii-customer-app)** | Customer Mobile App (Flutter), Laundry Discovery, Basket, Checkout, Order Tracking (Leg 1 & Leg 2), Support Chat | `JAII 02 — Customer` | `ahmed-syad` |
| **[`jaii-laundry-app`](https://github.com/jaii-plat/jaii-laundry-app)** | Laundry Mobile App (Flutter), Order Stage Progression, Pricing Catalog, Laundry Drivers Dispatch | `JAII 03 — Laundry` | `ahmed-syad` |
| **[`jaii-driver-app`](https://github.com/jaii-plat/jaii-driver-app)** | Driver Mobile App (Flutter), Captain Onboarding/KYC, Dispatch Acceptance, Live GPS Streaming, Leg 1 & 2 Execution | `JAII 04 — Driver` | `ahmed-syad` |

---

## 🔄 دورة حياة التخطيط (The Planning & Delivery Lifecycle)

```mermaid
flowchart TD
    A["💡 فكرة جديدة أو خطة تطويرية (Next Work)"] --> B["📝 فتح مقترح RFC / Proposal في jaii-planning"]
    B --> C{"🤝 مراجعة المقترح والنقاش الفني مع التيم"}
    C -- بحاجة لتعديل --> B
    C -- معتمد (Approved) --> D["🎯 إنشاء Tracker Epic في jaii-planning"]
    D --> E["تفكيك الملحمة إلى مهام تنفيذية في المستودعات الخمسة"]
    E --> F1["⚙️ Backend Tasks<br>jaii-backend"]
    E --> F2["🖥️ Admin Portal Tasks<br>jaii-frontend"]
    E --> F3["📱 Customer App Tasks<br>jaii-customer-app"]
    E --> F4["🧺 Laundry App Tasks<br>jaii-laundry-app"]
    E --> F5["🛵 Driver App Tasks<br>jaii-driver-app"]
    F1 & F2 & F3 & F4 & F5 --> G["🧪 فحص وتكامل شامل (End-to-End QA)"]
    G --> H["🚀 إغلاق الـ Tracker Epic وإطلاق الميزة"]
```

---

## 📁 هيكلية المستودع (Repository Structure)

```text
jaii-planning/
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── 01_tracker_epic.yml          # قالب إنشاء الملحمة المركزية المشتركة
│       ├── 02_rfc_proposal.yml          # قالب طرح فكرة تطويرية أو خطة عمل جديدة
│       ├── 03_adr.yml                   # قالب قرار معماري أو تقني
│       └── config.yml                   # إعدادات واجهة التذاكر والتوجيه
├── docs/
│   ├── CONTRIBUTING_A_PLAN.md          # دليل خطوة بخطوة لكيفية طرح خطة جديدة
│   ├── AGILE_HIERARCHY.md              # معايير التسلسل الهرمي (Epic -> Feature -> Story -> Task)
│   └── REPOSITORY_MAP.md               # الخريطة الهندسية للمستودعات الخمسة ومسؤولياتها
├── roadmap/
│   └── ROADMAP.md                      # خارطة طريق المنصة والمراحل التشغيلية القادمة
├── rfcs/
│   ├── RFC-0000-TEMPLATE.md            # النموذج المعتمد لكتابة وثائق الـ RFC
│   ├── RFC-0001-global-order-types.md  # وثيقة مواصفات إعدادات أنواع الطلبات
│   └── RFC-0002-support-tickets.md     # وثيقة محرك الشكاوى والدعم الفني والنزاعات
└── adrs/
    ├── ADR-0000-TEMPLATE.md            # النموذج المعتمد لقرارات المعمارية
    └── ADR-0001-centralized-roles.md   # قرار اعتماد دوري Admin و SuperAdmin فقط
```

---

## 🚀 كيف تساهم بخطة عمل جديدة؟ (How to Propose Next Work)

1. إذا كان لديك مقترح أو تطوير جديد: توجه إلى تبويب **[Issues](../../issues)** واضغط على **New Issue**.
2. اختر **[RFC / Feature Proposal](../../issues/new?template=02_rfc_proposal.yml)**.
3. املأ الأقسام: المشكلة، الحل المقترح، الأثر على كل تطبيق، والبدائل المدروسة.
4. سيتم مراجعة المقترح وتحديد أولويته (P0, P1, P2) وتحويله إلى **Tracker Epic** وجدولة تنفيذه.

---

## 👥 قيادة ومسؤوليات المنصة (Platform Ownership)

- **Product & Agile Architecture**: الفريق القيادي لمنصة جاي (`jaii-plat`).
- **QA Lead**: `@mohamedredafawzy` (فحص ومطابقة التكامل عبر كافة المستودعات).
- **Backend Core**: `@syadmostafa-essam`.
- **Admin Frontend**: `@YasmeenKhalid23`.
- **Mobile Ecosystem (Customer, Laundry, Driver)**: `@ahmed-syad`.
