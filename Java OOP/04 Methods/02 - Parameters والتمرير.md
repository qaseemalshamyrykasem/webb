---
tags: [chapter-04, lesson, java, oop]
aliases: [المعاملات Parameters]
---

# المعاملات Parameters

> الفصل: [[04 Methods/00 - فهرس الفصل|04 Methods]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Parameters** (المعاملات Parameters). Java: pass-by-value دائمًا.

---

## الفكرة

**Parameters** هو مفهوم محوري في البرمجة كائنية التوجه. - Java: pass-by-value دائمًا.
- للـ objects: قيمة المرجع تُنسخ.

---

## المشكلة التي يحلها

بدون فهم Parameters، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Parameters.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Parameters.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Parameters.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class ParamDemo {
    static void increment(int x) { x++; }
    static void append(StringBuilder sb) { sb.append("!"); }

    public static void main(String[] args) {
        int n = 5; increment(n);           // n لا يتغير
        StringBuilder sb = new StringBuilder("Hi");
        append(sb); System.out.println(sb); // Hi!
    }
}
```

---

## رسومات ASCII

```
  [Parameters]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Parameters  │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Parameters |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Parameters بلغتك الخاصة.
2. متى تستخدم Parameters في مشروع حقيقي؟
3. ما العلاقة بين Parameters و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Parameters في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class ParamDemo {
```


#java #oop #chapter-04
