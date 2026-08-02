---
tags: [chapter-03, lesson, java, oop]
aliases: [المراجع References]
---

# المراجع References

> الفصل: [[03 Objects/00 - فهرس الفصل|03 Objects]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Reference** (المراجع References). المتغير يحمل عنوانًا وليس الكائن نفسه.

---

## الفكرة

**Reference** هو مفهوم محوري في البرمجة كائنية التوجه. - المتغير يحمل عنوانًا وليس الكائن نفسه.
- تعديل عبر مرجع يؤثر على الكائن الأصلي.

---

## المشكلة التي يحلها

بدون فهم Reference، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Reference.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Reference.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Reference.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class RefDemo {
    public static void main(String[] args) {
        StringBuilder sb1 = new StringBuilder("Hello");
        StringBuilder sb2 = sb1;  // نفس المرجع
        sb2.append(" World");
        System.out.println(sb1);  // Hello World
    }
}
```

---

## رسومات ASCII

```
  [Reference]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Reference   │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Reference |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Reference بلغتك الخاصة.
2. متى تستخدم Reference في مشروع حقيقي؟
3. ما العلاقة بين Reference و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Reference في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class RefDemo {
```


#java #oop #chapter-03
