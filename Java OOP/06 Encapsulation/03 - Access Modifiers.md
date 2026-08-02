---
tags: [chapter-06, lesson, java, oop]
aliases: [معدّلات الوصول Access Modifiers]
---

# معدّلات الوصول Access Modifiers

> الفصل: [[06 Encapsulation/00 - فهرس الفصل|06 Encapsulation]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Access Modifier** (معدّلات الوصول Access Modifiers). public, private, protected, package-private.

---

## الفكرة

**Access Modifier** هو مفهوم محوري في البرمجة كائنية التوجه. - public, private, protected, package-private.
- private للحقول، public للـ API.

---

## المشكلة التي يحلها

بدون فهم Access Modifier، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Access Modifier.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Access Modifier.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Access Modifier.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public class BankAccount {
    private double balance;          // private
    public double getBalance() {     // public API
        return balance;
    }
}
```

---

## رسومات ASCII

```
  [Access Modifier]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Access Modif│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Access Modifier |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Access Modifier بلغتك الخاصة.
2. متى تستخدم Access Modifier في مشروع حقيقي؟
3. ما العلاقة بين Access Modifier و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Access Modifier في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public class BankAccount {
```


#java #oop #chapter-06
