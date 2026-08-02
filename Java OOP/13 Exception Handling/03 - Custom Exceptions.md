---
tags: [chapter-13, lesson, java, oop]
aliases: [Custom Exceptions]
---

# Custom Exceptions

> الفصل: [[13 Exception Handling/00 - فهرس الفصل|13 Exception Handling]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Custom Exception** (Custom Exceptions). extends Exception أو RuntimeException.

---

## الفكرة

**Custom Exception** هو مفهوم محوري في البرمجة كائنية التوجه. - extends Exception أو RuntimeException.
- رسائل واضحة للمجال.

---

## المشكلة التي يحلها

بدون فهم Custom Exception، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Custom Exception.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Custom Exception.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Custom Exception.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String msg) {
        super(msg);
    }
}
public void withdraw(double amt) throws InsufficientFundsException {
    if (amt > balance) throw new InsufficientFundsException("رصيد غير كافٍ");
}
```

---

## رسومات ASCII

```
  [Custom Exception]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Custom Excep│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Custom Exception |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Custom Exception بلغتك الخاصة.
2. متى تستخدم Custom Exception في مشروع حقيقي؟
3. ما العلاقة بين Custom Exception و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Custom Exception في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class InsufficientFundsException extends Exception {
```


#java #oop #chapter-13
