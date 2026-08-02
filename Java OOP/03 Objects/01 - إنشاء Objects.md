---
tags: [chapter-03, lesson, java, oop]
aliases: [إنشاء الكائنات Object Creation]
---

# إنشاء الكائنات Object Creation

> الفصل: [[03 Objects/00 - فهرس الفصل|03 Objects]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Object Creation** (إنشاء الكائنات Object Creation). `new ClassName()` يحجز ذاكرة ويستدعي constructor.

---

## الفكرة

**Object Creation** هو مفهوم محوري في البرمجة كائنية التوجه. - `new ClassName()` يحجز ذاكرة ويستدعي constructor.
- كل object له identity, state, behavior.

---

## المشكلة التي يحلها

بدون فهم Object Creation، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Object Creation.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Object Creation.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Object Creation.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Car {
    String brand;
    int year;

    public static void main(String[] args) {
        Car c1 = new Car();  // إنشاء كائن جديد
        c1.brand = "Toyota";
        c1.year = 2024;
        System.out.println(c1.brand);
    }
}
```

---

## رسومات ASCII

```
  [Object Creation]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Object Creat│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Object Creation |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Object Creation بلغتك الخاصة.
2. متى تستخدم Object Creation في مشروع حقيقي؟
3. ما العلاقة بين Object Creation و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Object Creation في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Car {
```


#java #oop #chapter-03
