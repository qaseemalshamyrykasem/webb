---
tags: [chapter-11, lesson, java, oop]
aliases: [Abstract Class vs Interface]
---

# Abstract Class vs Interface

> الفصل: [[11 Abstract Classes/00 - فهرس الفصل|11 Abstract Classes]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Abstract vs Interface** (Abstract Class vs Interface). abstract: وراثة واحدة + حالة.

---

## الفكرة

**Abstract vs Interface** هو مفهوم محوري في البرمجة كائنية التوجه. - abstract: وراثة واحدة + حالة.
- interface: تعدد + عقد.

---

## المشكلة التي يحلها

بدون فهم Abstract vs Interface، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Abstract vs Interface.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Abstract vs Interface.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Abstract vs Interface.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
// راجع [[Comparisons/Interface vs Abstract Class|المقارنة الكاملة]]
public abstract class Vehicle {
    protected int wheels;
    public abstract void start();
}
```

---

## رسومات ASCII

```
  [Abstract vs Interface]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Abstract vs │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Abstract vs Interface |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Abstract vs Interface بلغتك الخاصة.
2. متى تستخدم Abstract vs Interface في مشروع حقيقي؟
3. ما العلاقة بين Abstract vs Interface و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Abstract vs Interface في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
// راجع [[Comparisons/Interface vs Abstract Class|المقارنة الكاملة]]
```


#java #oop #chapter-11
