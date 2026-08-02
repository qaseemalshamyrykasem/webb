---
tags: [chapter-04, lesson, java, oop]
aliases: [Method Overloading]
---

# Method Overloading

> الفصل: [[04 Methods/00 - فهرس الفصل|04 Methods]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Overloading** (Method Overloading). نفس الاسم، معاملات مختلفة.

---

## الفكرة

**Overloading** هو مفهوم محوري في البرمجة كائنية التوجه. - نفس الاسم، معاملات مختلفة.
- يُحل عند compile-time.

---

## المشكلة التي يحلها

بدون فهم Overloading، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Overloading.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Overloading.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Overloading.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Printer {
    void print(String s) { System.out.println(s); }
    void print(int n) { System.out.println(n); }
    void print(String s, int times) {
        for (int i = 0; i < times; i++) print(s);
    }
}
```

---

## رسومات ASCII

```
  [Overloading]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Overloading │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Overloading |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Overloading بلغتك الخاصة.
2. متى تستخدم Overloading في مشروع حقيقي؟
3. ما العلاقة بين Overloading و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Overloading في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Printer {
```


#java #oop #chapter-04
