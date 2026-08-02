---
tags: [chapter-06, lesson, java, oop]
aliases: [Getters و Setters]
---

# Getters و Setters

> الفصل: [[06 Encapsulation/00 - فهرس الفصل|06 Encapsulation]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Getter/Setter** (Getters و Setters). getX يقرأ، setX يكتب مع validation.

---

## الفكرة

**Getter/Setter** هو مفهوم محوري في البرمجة كائنية التوجه. - getX يقرأ، setX يكتب مع validation.
- أساس JavaBeans pattern.

---

## المشكلة التي يحلها

بدون فهم Getter/Setter، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Getter/Setter.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Getter/Setter.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Getter/Setter.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Product {
    private double price;
    public double getPrice() { return price; }
    public void setPrice(double price) {
        if (price >= 0) this.price = price;
    }
}
```

---

## رسومات ASCII

```
  [Getter/Setter]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Getter/Sette│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Getter/Setter |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Getter/Setter بلغتك الخاصة.
2. متى تستخدم Getter/Setter في مشروع حقيقي؟
3. ما العلاقة بين Getter/Setter و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Getter/Setter في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Product {
```


#java #oop #chapter-06
