# RFC-0001: نظام إعدادات أنواع الطلبات المركزية وتطبيقها عبر كافة المنظومة

- **المقترح (Author)**: `@yahiaashsyad`
- **الحالة (Status)**: Approved / Under Implementation
- **التاريخ (Date)**: 2026-11-30
- **المستودعات المستهدفة (Target Repositories)**: `jaii-backend`, `jaii-frontend`, `jaii-customer-app`, `jaii-laundry-app`

---

## 1. الملخص التنفيذي
تمكين إدارة المنصة (SuperAdmin / Admin) من التحكم المركزي الكامل في إتاحة أنواع الطلبات الثلاثة:
1. **الطلب العادي (Standard Order)**: الغسيل القياسي مع التوصيل الاعتيادي.
2. **الطلب العاجل (Urgent Order)**: أولوية فائقة وغسيل سريع خلال ساعات.
3. **الطلب المجدول (Scheduled Order)**: اختيار الميعاد المناسب للاستلام والتسليم.

مع فرض هذه السياسة بشكل ديناميكي ولحظي على تطبيق العميل عند إنشاء الطلب، وتطبيق المغسلة في إعدادات الفروع.

---

## 2. مصفوفة التذاكر التنفيذية (Implementation Matrix)

- **Backend**: [#514: TASK-BE-CFG-01: Platform Global Order Types Settings APIs](https://github.com/jaii-plat/jaii-backend/issues/514) (Assigned: `@SaifGodah-Syad`)
- **Admin Frontend**: [#654: TASK-ADM-CFG-02: Global Order Types Settings Screen](https://github.com/jaii-plat/jaii-frontend/issues/654) (Assigned: `@YasmeenKhalid23`)
- **Customer App**: [#70: TASK-CUST-ORD-03: Reflect Dynamic Order Types in Checkout](https://github.com/jaii-plat/jaii-customer-app/issues/70) (Assigned: `@ahmed-syad`)
- **Laundry App**: [#122: TASK-LAUN-ORD-04: Enforce Platform Order Types Policy](https://github.com/jaii-plat/jaii-laundry-app/issues/122) (Assigned: `@ahmed-syad`)
