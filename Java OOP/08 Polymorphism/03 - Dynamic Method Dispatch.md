---
tags: [chapter-08, lesson, java, oop]
aliases: [الإرسال الديناميكي]
---

# الإرسال الديناميكي

> الفصل: [[08 Polymorphism/00 - فهرس الفصل|08 Polymorphism]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Dynamic Dispatch** (الإرسال الديناميكي). الـ JVM يختار النسخة وقت التشغيل.

---

## الفكرة

**Dynamic Dispatch** هو مفهوم محوري في البرمجة كائنية التوجه. - الـ JVM يختار النسخة وقت التشغيل.
- أساس Polymorphism.

---

## المشكلة التي يحلها

بدون فهم Dynamic Dispatch، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Dynamic Dispatch.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Dynamic Dispatch.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Dynamic Dispatch.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
Payment p = new CreditCardPayment();
p.process();  // CreditCard implementation
```

---

## رسومات ASCII

```
  [Dynamic Dispatch]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Dynamic Disp│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Dynamic Dispatch |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Dynamic Dispatch بلغتك الخاصة.
2. متى تستخدم Dynamic Dispatch في مشروع حقيقي؟
3. ما العلاقة بين Dynamic Dispatch و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Dynamic Dispatch في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
Payment p = new CreditCardPayment();
```


#java #oop #chapter-08
