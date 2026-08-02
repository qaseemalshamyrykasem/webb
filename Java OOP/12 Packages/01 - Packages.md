---
tags: [chapter-12, lesson, java, oop]
aliases: [الحزم Packages]
---

# الحزم Packages

> الفصل: [[12 Packages/00 - فهرس الفصل|12 Packages]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Package** (الحزم Packages). تنظيم classes في namespaces.

---

## الفكرة

**Package** هو مفهوم محوري في البرمجة كائنية التوجه. - تنظيم classes في namespaces.
- `package com.example.app;` أول سطر.

---

## المشكلة التي يحلها

بدون فهم Package، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Package.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Package.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Package.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
package com.university.student;

public class Student {
    private String name;
}
```

---

## رسومات ASCII

```
  [Package]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Package     │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Package |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Package بلغتك الخاصة.
2. متى تستخدم Package في مشروع حقيقي؟
3. ما العلاقة بين Package و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Package في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
package com.university.student;
```


#java #oop #chapter-12
