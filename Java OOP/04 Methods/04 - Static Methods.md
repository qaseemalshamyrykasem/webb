---
tags: [chapter-04, lesson, java, oop]
aliases: [الدوال static]
---

# الدوال static

> الفصل: [[04 Methods/00 - فهرس الفصل|04 Methods]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Static Method** (الدوال static). تُستدعى بدون object.

---

## الفكرة

**Static Method** هو مفهوم محوري في البرمجة كائنية التوجه. - تُستدعى بدون object.
- لا تصل لـ instance members مباشرة.

---

## المشكلة التي يحلها

بدون فهم Static Method، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Static Method.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Static Method.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Static Method.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class MathHelper {
    public static double average(double a, double b) {
        return (a + b) / 2.0;
    }
    public static void main(String[] args) {
        System.out.println(MathHelper.average(10, 20));
    }
}
```

---

## رسومات ASCII

```
  [Static Method]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Static Metho│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Static Method |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Static Method بلغتك الخاصة.
2. متى تستخدم Static Method في مشروع حقيقي؟
3. ما العلاقة بين Static Method و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Static Method في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class MathHelper {
```


#java #oop #chapter-04
