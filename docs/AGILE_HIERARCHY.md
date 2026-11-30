# 📊 التسلسل الهرمي للأجايل وإدارة المهام (JAII Agile Hierarchy)

تلتزم منظومة جاي بنموذج أجايل رباعي المستويات لضمان دقة التتبع وسلاسة التنفيذ:

```text
Level 1: [TRACKER-EPIC]  (مركزياً في مستودع jaii-planning)
   │
   └── Level 2: [EPIC / FEATURE] (في المستودع التنفيذي المعني، مثل jaii-backend)
          │
          └── Level 3: [USER STORY] (قصة مستخدم تعبر عن قيمة وظيفية)
                 │
                 └── Level 4: [TASK] (مهمة برمجية محددة للمطور)
```

---

## 1. المستوى الأول: الملحمة المركزية (Tracker Epic)
- **المكان**: مستودع `jaii-plat/jaii-planning`.
- **الهدف**: تمثيل الميزة على مستوى المنصة ككل وتنسيق الجدول الزمني بين الفرق.
- **مثال**: `[TRACKER-EPIC]: Global Order Types Settings & Multi-App Enforcement`.

## 2. المستوى الثاني: الملحمة التنفيذية أو الميزة (Epic / Feature)
- **المكان**: المستودع التنفيذي (`jaii-backend`, `jaii-frontend`, `jaii-customer-app`, إلخ).
- **الهدف**: تمثيل العمل البرمجي المطلوب داخل نطاق هذا المستودع تحديداً.
- **مثال**: `[FEAT-BE-CFG-01]: Platform Order Types Settings & Storage Engine`.

## 3. المستوى الثالث: قصة المستخدم (User Story)
- **المكان**: المستودع التنفيذي.
- **الهدف**: صياغة متطلب المستخدم بشروط قبول محددة (Acceptance Criteria).
- **مثال**: `[US-BE-CFG-01]: Expose Admin Management & Public Availability APIs`.

## 4. المستوى الرابع: المهمة البرمجية (Task)
- **المكان**: المستودع التنفيذي.
- **الهدف**: مهمة تطويرية مباشرة تسند لمبرمج واحد محدد مع Definition of Done.
- **مثال**: `[TASK-BE-CFG-01]: Implement OrderTypeConfiguration Entity & Seed Data`.
