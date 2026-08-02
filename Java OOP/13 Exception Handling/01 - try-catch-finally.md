---
tags: [chapter-13, lesson, java, oop]
aliases: [try-catch-finally]
---

# try-catch-finally

> الفصل: [[13 Exception Handling/00 - فهرس الفصل|13 Exception Handling]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **try-catch-finally** (try-catch-finally). try: كود محفوف بالمخاطر.

---

## الفكرة

**try-catch-finally** هو مفهوم محوري في البرمجة كائنية التوجه. - try: كود محفوف بالمخاطر.
- catch: معالجة.
- finally: دائمًا يُنفّذ.

---

## المشكلة التي يحلها

بدون فهم try-catch-finally، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق try-catch-finally.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ try-catch-finally.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن try-catch-finally.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class ExceptionDemo {
    public static void main(String[] args) {
        try {
            int r = 10 / 0;
        } catch (ArithmeticException e) {
            System.out.println("قسمة على صفر!");
        } finally {
            System.out.println("انتهى");
        }
    }
}
```

---

## رسومات ASCII

```
  [try-catch-finally]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ try-catch-fi│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | try-catch-finally |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف try-catch-finally بلغتك الخاصة.
2. متى تستخدم try-catch-finally في مشروع حقيقي؟
3. ما العلاقة بين try-catch-finally و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق try-catch-finally في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class ExceptionDemo {
```


#java #oop #chapter-13
