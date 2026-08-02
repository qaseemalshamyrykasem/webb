---
tags: [chapter-02, lesson, java, oop]
aliases: [الحقول Fields]
---

# الحقول Fields

> الفصل: [[02 Classes/00 - فهرس الفصل|02 Classes]]

---

## شرح مبسط

الـ **Fields** (أو instance variables) هي متغيرات تُعلن داخل class وتمثل حالة كل object.

---

## الفكرة

كل object له نسخته الخاصة من الـ fields. تُهيأ بقيم افتراضية (0, false, null) إن لم تُعيَّن.

---

## المشكلة التي يحلها

تخزين بيانات الكائن بشكل دائم طوال حياته.

---

## الأخطاء الشائعة

1. الوصول المباشر للـ fields من خارج class (يُكسر encapsulation).
2. استخدام أسماء fields مطابقة لأسماء parameters.
3. نسيان تهيئة reference fields.
4. static confusion مع instance fields.

---

## أفضل الممارسات

- اجعل fields `private` ووفر accessors.
- استخدم `this.field` عند التمييز عن parameter.
- جمّع fields مترابطة منطقيًا.
- وثّق الوحدات (وحدات المال، الوقت).

---

## أمثلة كثيرة

```java
public class BankAccount {
    private String accountNumber;  // رقم الحساب
    private double balance;        // الرصيد

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;     // تحديث الحقل
        }
    }

    public double getBalance() {
        return balance;
    }
}
```

---

## رسومات ASCII

```
Object 1          Object 2
┌──────────┐       ┌──────────┐
│ balance  │       │ balance  │
│   500    │       │  1200    │
└──────────┘       └──────────┘
  نفس Class — حقول مستقلة
```

---

## UML بسيط

```
BankAccount
- accountNumber: String
- balance: double
```

---

## مقارنات

| النوع | الوصف |
|-------|-------|
| Instance field | لكل object |
| Local variable | داخل method فقط |
| Parameter | مدخل method |

---

## أسئلة

1. ما القيم الافتراضية للـ fields؟
2. لماذا private fields أفضل؟
3. كيف يختلف field عن local variable؟

---

## تمارين

1. أضف field `createdAt` لـ class Product.
2. أنشئ method يُحدّث field مع validation.
3. اطبع hashCode لكائنين لإظهار استقلال الحقول.

---

## حلول

```java
public class Product {
    private String name;
    private double price;

    public void setPrice(double price) {
        if (price >= 0) this.price = price;
    }
}
```

---

← [[02 Classes/01 - تعريف Class|السابق]]    [[02 Classes/03 - static|التالي]] →

#java #oop #chapter-02
