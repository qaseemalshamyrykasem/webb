---
tags: [chapter-17, lesson, java, oop]
aliases: [Functional Interfaces]
---

# Functional Interfaces

> الفصل: [[17 Lambda Expressions/00 - فهرس الفصل|17 Lambda Expressions]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Functional Interface** (Functional Interfaces). واجهة بـ abstract method واحد.

---

## الفكرة

**Functional Interface** هو مفهوم محوري في البرمجة كائنية التوجه. - واجهة بـ abstract method واحد.
- @FunctionalInterface.

---

## المشكلة التي يحلها

بدون فهم Functional Interface، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Functional Interface.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Functional Interface.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Functional Interface.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
@FunctionalInterface
interface Operation {
    int apply(int a, int b);
}
Operation add = (a, b) -> a + b;
System.out.println(add.apply(3, 4));
```

---

## رسومات ASCII

```
  [Functional Interface]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Functional I│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Functional Interface |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Functional Interface بلغتك الخاصة.
2. متى تستخدم Functional Interface في مشروع حقيقي؟
3. ما العلاقة بين Functional Interface و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Functional Interface في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
@FunctionalInterface
```


#java #oop #chapter-17
