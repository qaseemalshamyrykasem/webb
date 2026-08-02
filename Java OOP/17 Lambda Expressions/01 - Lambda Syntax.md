---
tags: [chapter-17, lesson, java, oop]
aliases: [صياغة Lambda]
---

# صياغة Lambda

> الفصل: [[17 Lambda Expressions/00 - فهرس الفصل|17 Lambda Expressions]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Lambda** (صياغة Lambda). `(params) -> expression`.

---

## الفكرة

**Lambda** هو مفهوم محوري في البرمجة كائنية التوجه. - `(params) -> expression`.
- اختصار anonymous classes.

---

## المشكلة التي يحلها

بدون فهم Lambda، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Lambda.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Lambda.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Lambda.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
import java.util.*;
List<String> names = Arrays.asList("Ali", "Sara");
names.forEach(n -> System.out.println(n));
names.sort((a, b) -> a.compareTo(b));
```

---

## رسومات ASCII

```
  [Lambda]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Lambda      │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Lambda |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Lambda بلغتك الخاصة.
2. متى تستخدم Lambda في مشروع حقيقي؟
3. ما العلاقة بين Lambda و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Lambda في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
import java.util.*;
```


#java #oop #chapter-17
