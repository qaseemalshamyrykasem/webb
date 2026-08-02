---
tags: [chapter-08, lesson, java, oop, polymorphism]
aliases: [ما هو Polymorphism, تعدد الأشكال]
---

# ما هو Polymorphism؟

> الفصل: [[08 Polymorphism/00 - فهرس الفصل|08 Polymorphism]]

---

## شرح مبسط

**Polymorphism** (تعدد الأشكال) يعني أن **مرجعًا من نوع أب** يمكنه الإشارة إلى **كائنات من أنواع أبناء مختلفة**، واستدعاء نفس الـ Method يُنفّذ سلوكًا مختلفًا حسب النوع الفعلي للكائن. الشعار: **«واجهة واحدة، أشكال متعددة»**.

---

## الفكرة

### ما هو؟
قدرة الكائن على أخذ أشكال (أنواع) متعددة. في Java يتحقق عبر:
1. **Compile-time Polymorphism** — Method Overloading
2. **Runtime Polymorphism** — Method Overriding + Dynamic Dispatch

### لماذا؟
- كتابة كود **عام** يعمل مع أنواع متعددة.
- **توسيع** النظام بإضافة Classes جديدة دون تعديل الكود الموجود.
- تطبيق مبدأ [[Design Principles/O - Open Closed|Open/Closed Principle]].

### كيف؟
```java
Animal a = new Dog();  // Upcasting
a.speak();             // ينباح! — Runtime decision
```

---

## المشكلة التي يحلها

```java
// ❌ بدون Polymorphism — if/else لكل نوع
void process(Animal a) {
    if (a instanceof Dog) ((Dog)a).bark();
    else if (a instanceof Cat) ((Cat)a).meow();
    // ... لكل نوع جديد نضيف else!
}
```

```java
// ✅ مع Polymorphism — سطر واحد
void process(Animal a) {
    a.speak();  // يعمل مع أي ابن
}
```

---

## مثال Java كامل

```java
// ─── Hierarchy ───
abstract class Animal {
    protected String name;
    public Animal(String name) { this.name = name; }
    public abstract void speak();  // كل ابن يُنفّذ بطريقته
    public void sleep() { System.out.println(name + " ينام"); }
}

class Dog extends Animal {
    public Dog(String name) { super(name); }
    @Override
    public void speak() { System.out.println(name + ": هاو هاو!"); }
}

class Cat extends Animal {
    public Cat(String name) { super(name); }
    @Override
    public void speak() { System.out.println(name + ": مياو!"); }
}

class Cow extends Animal {
    public Cow(String name) { super(name); }
    @Override
    public void speak() { System.out.println(name + ": مووو!"); }
}

// ─── Polymorphism في العمل ───
public class PolymorphismDemo {
    public static void main(String[] args) {
        // ─── Upcasting ───
        Animal a1 = new Dog("ريكس");    // مرجع Animal → كائن Dog
        Animal a2 = new Cat("لولو");
        Animal a3 = new Cow("بقرة");

        // ─── Runtime Polymorphism ───
        a1.speak();  // هاو هاو!
        a2.speak();  // مياو!
        a3.speak();  // مووو!

        // ─── مصفوفة polymorphic ───
        Animal[] zoo = { new Dog("ماكس"), new Cat("سيمبا"), new Cow("حلوب") };
        for (Animal animal : zoo) {
            animal.speak();  // كل واحد يتصرف حسب نوعه
        }

        makeSpeak(new Dog("بول"));  // تمرير كـ Animal
    }

    // Method يقبل أي Animal — لا يحتاج معرفة النوع الدقيق
    static void makeSpeak(Animal animal) {
        animal.speak();
    }
}
```

---

## رسومات ASCII

```
  Compile-time (Overloading)          Runtime (Overriding)

  print(int x)  ──► int version       Animal ref ──► Dog object
  print(String s) ──► String version       │              │
       ▲                                   │    speak()   │
       │                                   ▼              ▼
  يُحدد عند الترجمة                    speak() ──► "هاو هاو!"
  (Compile-time)                        يُحدد عند التشغيل
                                        (Runtime / Dynamic Dispatch)
```

---

## UML بسيط

```
         ┌──────────────┐
         │    Animal    │«abstract»
         ├──────────────┤
         │ + speak()    │«abstract»
         └──────┬───────┘
                │
    ┌───────────┼───────────┐
    ▼           ▼           ▼
┌───────┐  ┌───────┐  ┌───────┐
│  Dog  │  │  Cat  │  │  Cow  │
├───────┤  ├───────┤  ├───────┤
│speak()│  │speak()│  │speak()│  ← كل واحد تنفيذ مختلف
└───────┘  └───────┘  └───────┘
```

---

## مقارنات

راجع [[Comparisons/Overloading vs Overriding|Overloading vs Overriding]]:

| | Overloading | Overriding |
|---|-------------|------------|
| النوع | Compile-time | Runtime |
| أين | نفس Class | Subclass |
| التوقيع | مختلف | متطابق |
| `@Override` | لا | نعم |

---

## أشهر الأخطاء

1. **خلط Overloading مع Overriding**.
2. **Downcasting بدون `instanceof`** → `ClassCastException`.
3. **إخفاء Method (Hiding)** بدل Override — استخدم `@Override`.
4. **توقيع مختلف بالخطأ** في Override — لن يُعد Override!
5. **استدعاء Method الأب** بنسيان `super.method()`.

---

## متى يُستخدم؟

- معالجة مجموعات متنوعة من الأنواع (زoo، موظفين، أشكال هندسية).
- تصميم APIs مرنة (مثل `List<String>` يقبل `ArrayList` أو `LinkedList`).
- Plugin Systems و Design Patterns (Strategy, Factory).

---

## أسئلة

1. ما الفرق بين Static و Dynamic Binding؟
2. هل يمكن تحقيق Polymorphism بدون Inheritance؟ (نعم — عبر Interface)
3. ما هو Dynamic Method Dispatch؟
4. لماذا `final` Methods لا تُعدَّل (Override)؟

---

## تمارين

1. أنشئ `Payment` مع `pay()` وارث: `CreditCard`, `Cash`, `PayPal`.
2. أنشئ `processPayments(Payment[])` تطبع نوع الدفع.
3. أضف `Refund` interface وطبّقه على `CreditCard` فقط.

---

## حلول

```java
interface Payment { void pay(double amount); }

class CreditCard implements Payment {
    public void pay(double amount) {
        System.out.println("دفع " + amount + " ببطاقة ائتمان");
    }
}

class Cash implements Payment {
    public void pay(double amount) {
        System.out.println("دفع " + amount + " نقداً");
    }
}

class PayPal implements Payment {
    public void pay(double amount) {
        System.out.println("دفع " + amount + " عبر PayPal");
    }
}

class PaymentProcessor {
    static void processPayments(Payment[] payments, double[] amounts) {
        for (int i = 0; i < payments.length; i++) {
            payments[i].pay(amounts[i]);
        }
    }
}
```

#java #oop #polymorphism #chapter-08
