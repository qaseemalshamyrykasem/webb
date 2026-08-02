---
tags: [chapter-07, lesson, java, oop, inheritance]
aliases: [ما هو Inheritance, الوراثة]
---

# ما هو Inheritance؟

> الفصل: [[07 Inheritance/00 - فهرس الفصل|07 Inheritance]] | التالي: [[07 Inheritance/02 - super keyword|super]]

---

## شرح مبسط

**Inheritance** (الوراثة) تسمح لـ Class (الابن/Child) بوراثة **Fields** و **Methods** من Class آخر (الأب/Parent) باستخدام كلمة `extends`. الهدف: **إعادة استخدام الكود** وبناء تسلسل هرمي منطقي (Class Hierarchy).

---

## الفكرة

### ما هو؟
آلية في OOP يكتسب فيها Class فرعي (Subclass) خصائص وسلوكيات Class أعلى (Superclass).

### لماذا؟
- **إعادة الاستخدام** (Code Reuse) — لا تكرر الكود.
- **التوسع** — أضف ميزات جديدة دون تعديل الأب.
- **التنظيم** — علاقة «is-a» (القط طائر... لا، القط حيوان).

### كيف؟
```java
class Animal { ... }
class Dog extends Animal { ... }  // Dog is-a Animal
```

---

## المشكلة التي يحلها

بدون Inheritance، لكل نوع حيوان تكرر نفس الكود:

```java
// ❌ تكرار مُرهق
class Dog { String name; void eat() {...} void sleep() {...} }
class Cat { String name; void eat() {...} void sleep() {...} }
class Bird { String name; void eat() {...} void sleep() {...} }
```

مع Inheritance:

```java
// ✅ مرة واحدة في الأب
class Animal {
    protected String name;
    public void eat() { System.out.println(name + " يأكل"); }
    public void sleep() { System.out.println(name + " ينام"); }
}
class Dog extends Animal {
    public void bark() { System.out.println(name + " ي نبح"); }
}
```

---

## مثال من الواقع

الوراثة في الحياة: الطفل يرث صفات الوالدين (اللون، الطول) ويضيف صفاته الخاصة (الشخصية، المهارات).

في البرمجة: `SavingsAccount` **is-a** `BankAccount` — يشارك الإيداع والسحب ويضيف فائدة.

---

## مثال Java كامل

```java
// ─── Superclass (الأب) ───
public class Employee {
    protected String name;      // protected — متاح للأبناء
    protected String department;
    protected double baseSalary;

    public Employee(String name, String department, double baseSalary) {
        this.name = name;
        this.department = department;
        this.baseSalary = baseSalary;
    }

    public double calculateSalary() {
        return baseSalary;  // الراتب الأساسي
    }

    public void displayInfo() {
        System.out.printf("موظف: %s | القسم: %s | الراتب: %.2f%n",
            name, department, calculateSalary());
    }
}

// ─── Subclass 1: مدير ───
public class Manager extends Employee {
    private double bonus;  // حقل إضافي خاص بالمدير

    public Manager(String name, String department, double baseSalary, double bonus) {
        super(name, department, baseSalary);  // استدعاء Constructor الأب
        this.bonus = bonus;
    }

    @Override  // إعادة تعريف Method موروث
    public double calculateSalary() {
        return baseSalary + bonus;  // راتب + مكافأة
    }

    public void conductMeeting() {
        System.out.println(name + " يعقد اجتماعاً");
    }
}

// ─── Subclass 2: مطوّر ───
public class Developer extends Employee {
    private String programmingLanguage;

    public Developer(String name, double baseSalary, String lang) {
        super(name, "تقنية المعلومات", baseSalary);
        this.programmingLanguage = lang;
    }

    public void writeCode() {
        System.out.println(name + " يكتب كود " + programmingLanguage);
    }
}

// ─── Main ───
public class InheritanceDemo {
    public static void main(String[] args) {
        Employee emp = new Employee("خالد", "موارد بشرية", 8000);
        Manager mgr = new Manager("سارة", "مبيعات", 12000, 3000);
        Developer dev = new Developer("علي", 10000, "Java");

        emp.displayInfo();  // راتب 8000
        mgr.displayInfo();  // راتب 15000 (مع bonus)
        mgr.conductMeeting();
        dev.writeCode();
    }
}
```

---

## رسومات ASCII

```
        Class Hierarchy (تسلسل هرمي)

              ┌──────────────┐
              │   Employee   │  ← Superclass (أب)
              │──────────────│
              │ name         │
              │ department   │
              │ baseSalary   │
              │ calculateSalary()
              └──────┬───────┘
                     │ extends
          ┌──────────┴──────────┐
          ▼                     ▼
   ┌─────────────┐      ┌─────────────┐
   │   Manager   │      │  Developer  │  ← Subclasses (أبناء)
   │─────────────│      │─────────────│
   │ + bonus     │      │ + language  │
   │ + meeting() │      │ + writeCode()│
   └─────────────┘      └─────────────┘
```

---

## UML بسيط

```
                    ┌─────────────────────┐
                    │      Employee       │
                    ├─────────────────────┤
                    │ # name: String      │
                    │ # department: String│
                    │ # baseSalary: double│
                    ├─────────────────────┤
                    │ + calculateSalary() │
                    │ + displayInfo()     │
                    └──────────┬──────────┘
                               │
                    ┌──────────┴──────────┐
                    │     «extends»       │
          ┌─────────┴────────┐   ┌────────┴─────────┐
          │     Manager      │   │    Developer     │
          ├──────────────────┤   ├──────────────────┤
          │ - bonus: double  │   │ - language: Str  │
          ├──────────────────┤   ├──────────────────┤
          │ + conductMeeting │   │ + writeCode()    │
          └──────────────────┘   └──────────────────┘
```

---

## مقارنات

| المفهوم | Inheritance | [[Relationships/Composition|Composition]] |
|---------|-------------|---------------------------------------------|
| العلاقة | is-a (موظف مدير) | has-a (سيارة محرك) |
| الكلمة | `extends` | حقل من نوع Class آخر |
| إعادة الاستخدام | وراثة Methods | تضمين Object |
| المرونة | أقل | أعلى |

راجع: [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]]

---

## أشهر الأخطاء

1. **استخدام Inheritance لمجرد إعادة استخدام كود** — استخدم Composition إن لم تكن علاقة is-a.
2. **نسيان استدعاء `super()`** في Constructor الابن.
3. **جعل كل Fields `public`** في الأب — يكسر [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]].
4. **وراثة متعددة للـ Classes** — Java لا تدعمها (فقط Interface متعدد).
5. **تسلسل وراثة عميق جداً** — يصعب الفهم والصيانة.

---

## متى يُستخدم؟

- علاقة **is-a** واضحة: `Dog extends Animal`.
- تريد **توسيع** سلوك موجود دون تعديل الأصل.
- بناء **Frameworks** و Class Hierarchies.
- تطبيق [[08 Polymorphism/01 - ما هو Polymorphism|Polymorphism]].

---

## أسئلة

1. لماذا Java لا تدعم Multiple Inheritance للـ Classes؟
2. ما الفرق بين `protected` و `private` في سياق الوراثة؟
3. هل Constructor يُورَث؟
4. متى تفضّل Composition على Inheritance؟
5. ما هو Diamond Problem؟

---

## تمارين

1. أنشئ `Shape` كأب مع `area()` و `perimeter()`، وارث منه `Circle` و `Rectangle`.
2. أضف `Triangle` مع Validation للأضلاع.
3. أنشئ `Vehicle` ← `Car` ← `ElectricCar` (3 مستويات).

---

## حلول

```java
public abstract class Shape {
    protected String color;
    public Shape(String color) { this.color = color; }
    public abstract double area();
    public abstract double perimeter();
}

public class Circle extends Shape {
    private double radius;
    public Circle(String color, double radius) {
        super(color);
        this.radius = radius;
    }
    @Override public double area() { return Math.PI * radius * radius; }
    @Override public double perimeter() { return 2 * Math.PI * radius; }
}

public class Rectangle extends Shape {
    private double width, height;
    public Rectangle(String color, double w, double h) {
        super(color); this.width = w; this.height = h;
    }
    @Override public double area() { return width * height; }
    @Override public double perimeter() { return 2 * (width + height); }
}
```

---

← [[06 Encapsulation/03 - Access Modifiers|السابق]] | [[07 Inheritance/02 - super keyword|التالي]] →

#java #oop #inheritance #chapter-07
