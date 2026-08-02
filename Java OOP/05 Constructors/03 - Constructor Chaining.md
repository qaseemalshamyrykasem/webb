---
tags: [chapter-05, lesson, java, oop]
aliases: [تسلسل البنّاءات Chaining]
---

# تسلسل البنّاءات Chaining

> الفصل: [[05 Constructors/00 - فهرس الفصل|05 Constructors]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Constructor Chaining** (تسلسل البنّاءات Chaining). `this(...)` يستدعي constructor آخر.

---

## الفكرة

**Constructor Chaining** هو مفهوم محوري في البرمجة كائنية التوجه. - `this(...)` يستدعي constructor آخر.
- يجب أن يكون أول سطر.

---

## المشكلة التي يحلها

بدون فهم Constructor Chaining، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Constructor Chaining.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Constructor Chaining.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Constructor Chaining.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Employee {
    String name;
    int id;
    String dept;

    public Employee(String name) {
        this(name, 0, "General");
    }
    public Employee(String name, int id, String dept) {
        this.name = name;
        this.id = id;
        this.dept = dept;
    }
}
```

---

## رسومات ASCII

```
  [Constructor Chaining]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Constructor │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Constructor Chaining |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Constructor Chaining بلغتك الخاصة.
2. متى تستخدم Constructor Chaining في مشروع حقيقي؟
3. ما العلاقة بين Constructor Chaining و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Constructor Chaining في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Employee {
```


#java #oop #chapter-05
