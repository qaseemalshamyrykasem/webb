---
tags: [chapter-09, lesson, java, oop]
aliases: [ما هو Abstraction]
---

# ما هو Abstraction

> الفصل: [[09 Abstraction/00 - فهرس الفصل|09 Abstraction]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **Abstraction** (ما هو Abstraction). إظهار الأساس وإخفاء التعقيد.

---

## الفكرة

**Abstraction** هو مفهوم محوري في البرمجة كائنية التوجه. - إظهار الأساس وإخفاء التعقيد.
- مثال: قيادة سيارة دون معرفة المحرك.

---

## المشكلة التي يحلها

بدون فهم Abstraction، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق Abstraction.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ Abstraction.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن Abstraction.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
public abstract class Database {
    public abstract void connect();
    public void log(String msg) { System.out.println(msg); }
}
```

---

## رسومات ASCII

```
  [Abstraction]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ Abstraction │
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | Abstraction |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف Abstraction بلغتك الخاصة.
2. متى تستخدم Abstraction في مشروع حقيقي؟
3. ما العلاقة بين Abstraction و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق Abstraction في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
public abstract class Database {
```


#java #oop #chapter-09
