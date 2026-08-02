---
tags: [chapter-04, lesson, java, oop]
aliases: [تعريف الدوال Methods]
---

# تعريف الدوال Methods

> الفصل: [[04 Methods/00 - فهرس الفصل|04 Methods]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Method Definition** (تعريف الدوال Methods). التوقيع: modifiers + return type + name + parameters.

---

## الفكرة

**Method Definition** هو مفهوم محوري في البرمجة كائنية التوجه. - التوقيع: modifiers + return type + name + parameters.
- return ينهي التنفيذ ويعيد قيمة.

---

## المشكلة التي يحلها

بدون فهم Method Definition، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Method Definition.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Method Definition.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Method Definition.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class Calculator {
    public int add(int a, int b) {
        return a + b;  // إرجاع المجموع
    }
    public static void main(String[] args) {
        Calculator calc = new Calculator();
        System.out.println(calc.add(3, 5));
    }
}
```

---

## رسومات ASCII

```
  [Method Definition]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Method Defin│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Method Definition |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Method Definition بلغتك الخاصة.
2. متى تستخدم Method Definition في مشروع حقيقي؟
3. ما العلاقة بين Method Definition و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Method Definition في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class Calculator {
```


#java #oop #chapter-04
