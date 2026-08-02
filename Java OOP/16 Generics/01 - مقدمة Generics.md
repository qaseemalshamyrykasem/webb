---
tags: [chapter-16, lesson, java, oop]
aliases: [مقدمة Generics]
---

# مقدمة Generics

> الفصل: [[16 Generics/00 - فهرس الفصل|16 Generics]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Generics** (مقدمة Generics). Type safety وقت compile.

---

## الفكرة

**Generics** هو مفهوم محوري في البرمجة كائنية التوجه. - Type safety وقت compile.
- `<T>` placeholder للنوع.

---

## المشكلة التي يحلها

بدون فهم Generics، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Generics.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Generics.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Generics.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Box<T> {
    private T content;
    public void set(T content) { this.content = content; }
    public T get() { return content; }
}
Box<String> strBox = new Box<>();
strBox.set("Hello");
```

---

## رسومات ASCII

```
  [Generics]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Generics    │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Generics |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Generics بلغتك الخاصة.
2. متى تستخدم Generics في مشروع حقيقي؟
3. ما العلاقة بين Generics و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Generics في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Box<T> {
```


#java #oop #chapter-16
