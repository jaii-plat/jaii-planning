# 🗺️ خريطة المستودعات والمسؤوليات التقنية (Repository Architecture Map)

| المستودع (Repository) | التوصيف التقني (Technical Description) | التقنيات الأساسية (Tech Stack) | المسؤول الأساسي (Lead) | فرع التطوير (Branch) |
| :--- | :--- | :--- | :--- | :--- |
| **`jaii-planning`** | المستودع المركزي للتخطيط والمقترحات والـ Tracker Epics | Markdown, Mermaid, GitHub Issues & Projects | Platform Leadership | `main` |
| **`jaii-backend`** | النواة المركزية وقواعد البيانات ومعالجة الأعمال والأحداث | ASP.NET Core 8, EF Core, SQL Server, Redis, SignalR | `@syadmostafa-essam` | `develop` / `main` |
| **`jaii-frontend`** | البوابة الإلكترونية لإدارة المنصة والمشرفين والدعم الفني | Next.js, React, TailwindCSS, TypeScript | `@YasmeenKhalid23` | `develop` / `main` |
| **`jaii-customer-app`** | تطبيق العميل لطلب خدمات الغسيل والمتابعة والشكاوى | Flutter, Dart, Riverpod / Bloc, Dio | `@ahmed-syad` | `develop` / `main` |
| **`jaii-laundry-app`** | تطبيق المغاسل لإدارة مراحل الطلبات والأسعار والكباتن | Flutter, Dart, State Management, Local Storage | `@ahmed-syad` | `develop` / `main` |
| **`jaii-driver-app`** | تطبيق الكباتن لقبول المهام وتتبع المسار المباشر والتسليم | Flutter, Dart, Background Location, Geolocation | `@ahmed-syad` | `develop` / `main` |
