# JAII Platform — Central Planning, Roadmap & Tracker Epics Hub

> **المستودع المركزي الموحد لإدارة خطط العمل، مقترحات التطوير القادمة (RFCs & Future Work)، وتتبع الملاحم العابرة للأنظمة (Cross-Cutting Tracker Epics) لكافة منصة جاي.**

---

> [!IMPORTANT]
> ### إضافة مقترح خطة جديدة (Submit a New Plan / Proposal)
> **هل لديك فكرة أو مقترح لتطوير المنصة أو بناء ميزة قادمة؟**  
> اضغط هنا لفتح تذكرة مقترح جديدة مربوطة بالمهام التنفيذية وموعد التسليم المستهدف:  
> 🔗 **[اضغط هنا لطرح مقترح خطة عمل جديدة (Submit Proposal / Next Work)](https://github.com/jaii-plat/jaii-planning/issues/new?template=02_rfc_proposal.yml)**  
> *كل مقترح يتضمن: المشكلة، الحل، الأنظمة المتأثرة، المهام التنفيذية المرتبطة (Linked Tasks)، وموعد التسليم المستهدف (Target ETA).*

---

## سجل الخطط المعتمدة والمهام المرتبطة والـ ETA (Active Plans Matrix)

| اسم الخطة / الملحمة (Plan / Epic) | وثيقة الخطة (Document) | التذكرة المركزية (Tracker) | المهام البرمجية المرتبطة (Linked Tasks) | المسؤول (Owner) | موعد التسليم المستهدف (Target ETA) | الحالة (Status) |
| :--- | :--- | :---: | :--- | :--- | :---: | :---: |
| **نظام التوزيع والتوصيل ذي المرحلتين والتتبع المباشر** | [DISPATCH_AND_LOGISTICS_PLAN.md](plans/DISPATCH_AND_LOGISTICS_PLAN.md) | [#1](https://github.com/jaii-plat/jaii-planning/issues/1) | Backend: `TASK-BE-DISP-01..04`<br>Frontend: `TASK-ADM-DISP-01..02`<br>Customer: `TASK-CUST-TRK-01..02`<br>Laundry: `TASK-LAUN-ORD-01..02`<br>Driver: `TASK-DRIV-FUL-01..03` | Cross-Platform Team | **15 ديسمبر 2026** | In Progress |
| **إعدادات أنواع الطلبات المركزية (عادي / عاجل / مجدول)** | [RFC-0001](rfcs/RFC-0001-global-order-types-enforcement.md) | [#1](https://github.com/jaii-plat/jaii-planning/issues/1) | Backend: [#514](https://github.com/jaii-plat/jaii-backend/issues/514)<br>Frontend: [#654](https://github.com/jaii-plat/jaii-frontend/issues/654)<br>Customer: [#70](https://github.com/jaii-plat/jaii-customer-app/issues/70)<br>Laundry: [#122](https://github.com/jaii-plat/jaii-laundry-app/issues/122) | `@SaifGodah-Syad`<br>`@YasmeenKhalid23`<br>`@ahmed-syad` | **5 ديسمبر 2026** | In Progress |
| **نظام خدمة العملاء وتذاكر الدعم والشكاوى** | [RFC-0002](rfcs/RFC-0002-support-tickets-and-dispute-resolution.md) | [#494](https://github.com/jaii-plat/jaii-backend/issues/494) | Backend: [#495](https://github.com/jaii-plat/jaii-backend/issues/495), [#496](https://github.com/jaii-plat/jaii-backend/issues/496), [#497](https://github.com/jaii-plat/jaii-backend/issues/497), [#498](https://github.com/jaii-plat/jaii-backend/issues/498), [#499](https://github.com/jaii-plat/jaii-backend/issues/499), [#500](https://github.com/jaii-plat/jaii-backend/issues/500) | `@syadmostafa-essam` | **8 ديسمبر 2026** | In Progress |
| **مركز إشعارات لوحة الإدارة المعتمد (N01–N23)** | [Matrix Doc](https://github.com/jaii-plat/jaii-backend/issues/488) | [#488](https://github.com/jaii-plat/jaii-backend/issues/488) | Backend: [#407](https://github.com/jaii-plat/jaii-backend/issues/407), [#490](https://github.com/jaii-plat/jaii-backend/issues/490), [#491](https://github.com/jaii-plat/jaii-backend/issues/491), [#492](https://github.com/jaii-plat/jaii-backend/issues/492), [#493](https://github.com/jaii-plat/jaii-backend/issues/493) | `@syadmostafa-essam` | **10 ديسمبر 2026** | In Progress |

---

## الهدف من المستودع (Repository Purpose)

مستودع `jaii-planning` هو **نقطة البداية والمرجع المركزي الموحد (Single Source of Truth)** لأي خطة عمل أو مقترح تطويري يخص منصة جاي:
1. **طرح الأفكار وخطط التطوير (Proposals & Next Work)**: أي عضو في الفريق (Product Managers, Tech Leads, Software Engineers, QA) لديه خطة لتطوير المنصة أو بناء ميزة جديدة يطرحها هنا عبر [قالب مقترحات العمل القادم (RFC/Proposal)](https://github.com/jaii-plat/jaii-planning/issues/new?template=02_rfc_proposal.yml).
2. **الملاحم المركزية الشاملة (Tracker Epics)**: تتبع المشاريع الكبرى التي تتطلب تنفيذاً متزامناً عبر أكثر من مستودع (مثل إضافة نوع طلب جديد، محرك تسوية النزاعات، أو نظام الإشعارات الفورية).
3. **سجل القرارات المعمارية (Architecture Decision Records - ADRs)**: توثيق القرارات التقنية الاستراتيجية المشتركة وتأثيرها على بقية الأنظمة.
4. **خارطة الطريق (Platform Product Roadmap)**: متابعة المعالم الرئيسية (Milestones) والمراحل التشغيلية لمنظومة جاي.

---

## منظومة مستودعات منصة جاي (JAII 5-Repository Ecosystem)

تتوزع أعمال التنفيذ البرمجية الفعلية على 5 مستودعات متخصصة، حيث يتم تفكيك كل ملحمة مركزية (Tracker Epic) إلى مهام برمجية تابعة:

| المستودع (Repository) | النطاق والتقنيات (Scope & Tech Stack) | المشروع في GitHub | المسؤول التقني (Lead) |
| :--- | :--- | :--- | :--- |
| **[`jaii-backend`](https://github.com/jaii-plat/jaii-backend)** | Platform Core, ASP.NET Core Web API, EF Core, MS SQL, Redis, Background SLA Workers, SignalR Hubs, FCM Engine | `JAII 01 — Platform` | `syadmostafa-essam` |
| **[`jaii-frontend`](https://github.com/jaii-plat/jaii-frontend)** | Admin & SuperAdmin Web Portal, Next.js / React, Support Center, Notification Center UI, Configuration Management | `JAII 05 — Admin` | `YasmeenKhalid23` |
| **[`jaii-customer-app`](https://github.com/jaii-plat/jaii-customer-app)** | Customer Mobile App (Flutter), Laundry Discovery, Basket, Checkout, Order Tracking (Leg 1 & Leg 2), Support Chat | `JAII 02 — Customer` | `ahmed-syad` |
| **[`jaii-laundry-app`](https://github.com/jaii-plat/jaii-laundry-app)** | Laundry Mobile App (Flutter), Order Stage Progression, Pricing Catalog, Laundry Drivers Dispatch | `JAII 03 — Laundry` | `ahmed-syad` |
| **[`jaii-driver-app`](https://github.com/jaii-plat/jaii-driver-app)** | Driver Mobile App (Flutter), Captain Onboarding/KYC, Dispatch Acceptance, Live GPS Streaming, Leg 1 & 2 Execution | `JAII 04 — Driver` | `ahmed-syad` |

---

## دورة حياة التخطيط والتنفيذ (The Planning & Delivery Lifecycle)

```mermaid
flowchart TD
    A["فكرة جديدة أو خطة تطويرية (Next Work)"] --> B["فتح مقترح RFC / Proposal عبر القالب المعتمد"]
    B --> C{"مراجعة المقترح وتحديد المهام المرتبطة والـ ETA"}
    C -- بحاجة لتعديل --> B
    C -- معتمد (Approved) --> D["إنشاء Tracker Epic في jaii-planning"]
    D --> E["تفكيك الملحمة إلى مهام تنفيذية في المستودعات المعنية"]
    E --> F1["Backend Tasks (jaii-backend)"]
    E --> F2["Admin Portal Tasks (jaii-frontend)"]
    E --> F3["Customer App Tasks (jaii-customer-app)"]
    E --> F4["Laundry App Tasks (jaii-laundry-app)"]
    E --> F5["Driver App Tasks (jaii-driver-app)"]
    F1 & F2 & F3 & F4 & F5 --> G["فحص وتكامل شامل (End-to-End QA)"]
    G --> H["إغلاق الـ Tracker Epic وإطلاق الميزة"]
```

---

## هيكلية المستودع (Repository Structure)

```text
jaii-planning/
├── plans/
│   └── DISPATCH_AND_LOGISTICS_PLAN.md   # خطة نظام التوصيل والتوزيع الشاملة
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── 01_tracker_epic.yml          # قالب إنشاء الملحمة المركزية المشتركة
│       ├── 02_rfc_proposal.yml          # قالب طرح فكرة تطويرية مربوطة بمهام و ETA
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
│   ├── RFC-0002-support-tickets.md     # وثيقة محرك الشكاوى والدعم الفني والنزاعات
│   └── RFC-0003-two-leg-dispatch.md    # وثيقة معمارية محرك التوصيل ذي المرحلتين
└── adrs/
    ├── ADR-0000-TEMPLATE.md            # النموذج المعتمد لقرارات المعمارية
    └── ADR-0001-centralized-roles.md   # قرار اعتماد دوري Admin و SuperAdmin فقط
```

---

## كيف تساهم بخطة عمل جديدة؟ (How to Propose Next Work)

1. إذا كان لديك مقترح أو تطوير جديد: توجه إلى الرابط المباشر:  
   👉 **[فتح مقترح خطة جديدة (New Feature Proposal / RFC)](https://github.com/jaii-plat/jaii-planning/issues/new?template=02_rfc_proposal.yml)**.
2. املأ البيانات المطلوبة:
   * **المشكلة الحالية ودافع التطوير**.
   * **الحل المقترح وخطة التنفيذ**.
   * **الأنظمة المتأثرة بالمقترح**.
   * **المهام البرمجية والتذاكر المرتبطة بالمقترح (Linked Tasks)** في الباكيند وتطبيقات الموبايل والآدمن.
   * **موعد التسليم والانتهاء المتوقع (Target ETA)**.
3. يقوم الفريق التقني والقيادي بمراجعة المقترح، اعتماده، وتحويله إلى **Tracker Epic** وجدولة تنفيذه فوراً.

---

## قيادة ومسؤوليات المنصة (Platform Ownership)

* **Product & Agile Architecture**: الفريق القيادي لمنصة جاي (`jaii-plat`).
* **QA Lead**: `@mohamedredafawzy` (فحص ومطابقة التكامل عبر كافة المستودعات).
* **Backend Core**: `@syadmostafa-essam`.
* **Admin Frontend**: `@YasmeenKhalid23`.
* **Mobile Ecosystem (Customer, Laundry, Driver)**: `@ahmed-syad`.
