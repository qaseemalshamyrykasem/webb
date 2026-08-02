---
tags: [chapter-07, lesson, java, oop]
aliases: [Method Overriding]
---

# Method Overriding

> الفصل: [[07 Inheritance/00 - فهرس الفصل|07 Inheritance]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Overriding** (Method Overriding). نفس التوقيع في الابن.

---

## الفكرة

**Overriding** هو مفهوم محوري في البرمجة كائنية التوجه. - نفس التوقيع في الابن.
- @Override annotation موصى بها.

---

## المشكلة التي يحلها

بدون فهم Overriding، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Overriding.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Overriding.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Overriding.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Shape {
    public double area() { return 0; }
}
public class Circle extends Shape {
    private double radius;
    public Circle(double r) { radius = r; }
    @Override
    public double area() { return Math.PI * radius * radius; }
}
```

---

## رسومات ASCII

```
  [Overriding]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Overriding  │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Overriding |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Overriding بلغتك الخاصة.
2. متى تستخدم Overriding في مشروع حقيقي؟
3. ما العلاقة بين Overriding و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Overriding في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Shape {
```


#java #oop #chapter-07
