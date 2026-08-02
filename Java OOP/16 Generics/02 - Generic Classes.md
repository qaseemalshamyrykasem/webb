---
tags: [chapter-16, lesson, java, oop]
aliases: [Generic Classes]
---

# Generic Classes

> الفصل: [[16 Generics/00 - فهرس الفصل|16 Generics]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Generic Class** (Generic Classes). class أو interface مع type parameter.

---

## الفكرة

**Generic Class** هو مفهوم محوري في البرمجة كائنية التوجه. - class أو interface مع type parameter.
- يمكن تقييد بـ extends.

---

## المشكلة التي يحلها

بدون فهم Generic Class، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Generic Class.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Generic Class.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Generic Class.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Pair<K, V> {
    private K key;
    private V value;
    public Pair(K key, V value) {
        this.key = key; this.value = value;
    }
}
```

---

## رسومات ASCII

```
  [Generic Class]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Generic Clas│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Generic Class |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Generic Class بلغتك الخاصة.
2. متى تستخدم Generic Class في مشروع حقيقي؟
3. ما العلاقة بين Generic Class و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Generic Class في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Pair<K, V> {
```


#java #oop #chapter-16
