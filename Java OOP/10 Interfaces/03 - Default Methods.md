---
tags: [chapter-10, lesson, java, oop]
aliases: [Default Methods]
---

# Default Methods

> الفصل: [[10 Interfaces/00 - فهرس الفصل|10 Interfaces]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Default Method** (Default Methods). method بجسم في interface.

---

## الفكرة

**Default Method** هو مفهوم محوري في البرمجة كائنية التوجه. - method بجسم في interface.
- لا يكسر الكود القديم.

---

## المشكلة التي يحلها

بدون فهم Default Method، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Default Method.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Default Method.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Default Method.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public interface Logger {
    default void logInfo(String msg) {
        System.out.println("[INFO] " + msg);
    }
    void logError(String msg);
}
```

---

## رسومات ASCII

```
  [Default Method]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Default Meth│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Default Method |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Default Method بلغتك الخاصة.
2. متى تستخدم Default Method في مشروع حقيقي؟
3. ما العلاقة بين Default Method و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Default Method في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public interface Logger {
```


#java #oop #chapter-10
