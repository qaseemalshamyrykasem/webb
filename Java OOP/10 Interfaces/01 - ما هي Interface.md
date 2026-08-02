---
tags: [chapter-10, lesson, java, oop]
aliases: [ما هي Interface]
---

# ما هي Interface

> الفصل: [[10 Interfaces/00 - فهرس الفصل|10 Interfaces]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Interface** (ما هي Interface). عقد: methods abstract (قديمًا) + default.

---

## الفكرة

**Interface** هو مفهوم محوري في البرمجة كائنية التوجه. - عقد: methods abstract (قديمًا) + default.
- `implements` للتطبيق.

---

## المشكلة التي يحلها

بدون فهم Interface، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Interface.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Interface.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Interface.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public interface Drawable {
    void draw();
    default void highlight() {
        System.out.println("تمييز");
    }
}
public class Circle implements Drawable {
    public void draw() { System.out.println("رسم دائرة"); }
}
```

---

## رسومات ASCII

```
  [Interface]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Interface   │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Interface |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Interface بلغتك الخاصة.
2. متى تستخدم Interface في مشروع حقيقي؟
3. ما العلاقة بين Interface و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Interface في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public interface Drawable {
```


#java #oop #chapter-10
