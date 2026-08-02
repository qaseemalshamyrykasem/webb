---
tags: [chapter-07, lesson, java, oop]
aliases: [كلمة super]
---

# كلمة super

> الفصل: [[07 Inheritance/00 - فهرس الفصل|07 Inheritance]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **super** (كلمة super). `super()` يستدعي constructor الأب.

---

## الفكرة

**super** هو مفهوم محوري في البرمجة كائنية التوجه. - `super()` يستدعي constructor الأب.
- `super.method()` للوصول لنسخة الأب.

---

## المشكلة التي يحلها

بدون فهم super، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق super.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ super.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن super.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Vehicle {
    protected int speed;
    public Vehicle(int speed) { this.speed = speed; }
}
public class Car extends Vehicle {
    private int doors;
    public Car(int speed, int doors) {
        super(speed);
        this.doors = doors;
    }
}
```

---

## رسومات ASCII

```
  [super]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ super       │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | super |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف super بلغتك الخاصة.
2. متى تستخدم super في مشروع حقيقي؟
3. ما العلاقة بين super و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق super في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Vehicle {
```


#java #oop #chapter-07
