---
tags: [chapter-11, lesson, java, oop]
aliases: [ما هي Abstract Class]
---

# ما هي Abstract Class

> الفصل: [[11 Abstract Classes/00 - فهرس الفصل|11 Abstract Classes]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Abstract Class** (ما هي Abstract Class). لا يُنشأ منها object.

---

## الفكرة

**Abstract Class** هو مفهوم محوري في البرمجة كائنية التوجه. - لا يُنشأ منها object.
- يمكن أن تحتوي abstract و concrete methods.

---

## المشكلة التي يحلها

بدون فهم Abstract Class، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Abstract Class.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Abstract Class.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Abstract Class.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public abstract class Shape {
    protected String color;
    public abstract double area();
    public String getColor() { return color; }
}
```

---

## رسومات ASCII

```
  [Abstract Class]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Abstract Cla│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Abstract Class |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Abstract Class بلغتك الخاصة.
2. متى تستخدم Abstract Class في مشروع حقيقي؟
3. ما العلاقة بين Abstract Class و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Abstract Class في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public abstract class Shape {
```


#java #oop #chapter-11
