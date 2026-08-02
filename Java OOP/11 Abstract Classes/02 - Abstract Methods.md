---
tags: [chapter-11, lesson, java, oop]
aliases: [Abstract Methods]
---

# Abstract Methods

> الفصل: [[11 Abstract Classes/00 - فهرس الفصل|11 Abstract Classes]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Abstract Method** (Abstract Methods). بلا جسم؛ الابن يُنفّذ.

---

## الفكرة

**Abstract Method** هو مفهوم محوري في البرمجة كائنية التوجه. - بلا جسم؛ الابن يُنفّذ.
- يجب override في non-abstract child.

---

## المشكلة التي يحلها

بدون فهم Abstract Method، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Abstract Method.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Abstract Method.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Abstract Method.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public abstract class Animal {
    public abstract void makeSound();
    public void sleep() { System.out.println("zzz"); }
}
```

---

## رسومات ASCII

```
  [Abstract Method]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Abstract Met│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Abstract Method |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Abstract Method بلغتك الخاصة.
2. متى تستخدم Abstract Method في مشروع حقيقي؟
3. ما العلاقة بين Abstract Method و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Abstract Method في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public abstract class Animal {
```


#java #oop #chapter-11
