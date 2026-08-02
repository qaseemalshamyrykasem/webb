#!/usr/bin/env python3
"""Enhance key vault files with university-level content."""
from pathlib import Path

V = Path("/workspace/Java OOP")

def w(rel, content):
    (V / rel).write_text(content, encoding="utf-8")

# ============ ENCAPSULATION ============
w("06 Encapsulation/01 - ما هو Encapsulation.md", """---
tags: [chapter-06, lesson, java, oop, encapsulation]
aliases: [ما هو Encapsulation, التغليف]
---

# ما هو Encapsulation؟

> الفصل: [[06 Encapsulation/00 - فهرس الفصل|06 Encapsulation]] | التالي: [[06 Encapsulation/02 - Getters و Setters|Getters و Setters]]

---

## شرح مبسط

**Encapsulation** (التغليف) هو أحد الركائز الأربع للـ OOP. يعني **إخفاء البيانات الداخلية** (Data Hiding) داخل الـ Class، والسماح بالوصول إليها فقط عبر **واجهة محكومة** (Controlled Interface) مثل الـ Getters والـ Setters.

تخيّل خزنة بنك: لا يمكنك الوصول للنقود مباشرة، بل تتعامل مع موظف عبر نافذة محددة (إيداع، سحب، استعلام).

---

## الفكرة

### ما هو؟
ربط البيانات (Fields) بالدوال (Methods) التي تعمل عليها داخل وحدة واحدة (Class)، مع **تقييد الوصول المباشر** للبيانات عبر معدّلات الوصول (Access Modifiers).

### لماذا؟
1. **حماية البيانات** من التعديل العشوائي.
2. **التحكم في القيم** — يمكن رفض قيم غير منطقية (مثل GPA سالب).
3. **مرونة التغيير** — يمكن تغيير التنفيذ الداخلي دون التأثير على بقية البرنامج.
4. **تسهيل الصيانة** — كل Class مسؤول عن بياناته.

### كيف؟
1. اجعل الـ Fields `private`.
2. وفّر `public` Getters للقراءة.
3. وفّر `public` Setters للكتابة مع Validation.
4. لا تسمح بالوصول المباشر للـ Fields من خارج الـ Class.

---

## المشكلة التي يحلها

```java
// ❌ بدون Encapsulation — كارثة!
public class StudentBad {
    public String name;
    public double gpa;
}
// أي كود يمكنه: student.gpa = -999;
```

بدون Encapsulation، أي جزء من البرنامج يمكنه تعديل البيانات بشكل خاطئ، مما يؤدي إلى:
- بيانات فاسدة (Corrupted Data)
- صعوبة تتبع الأخطاء (Debugging Nightmare)
- كسر مبدأ **Information Hiding**

---

## مثال من الواقع

| الواقع | البرمجة |
|--------|---------|
| جهاز التحكم عن بُعد | Public Interface (أزرار محددة) |
| الدوائر الداخلية للتلفاز | Private Implementation |
| لا تفتح التلفاز لتغيير القناة | لا تعدّل Fields مباشرة |

---

## مثال Java كامل

```java
/**
 * مثال كامل يوضح Encapsulation في نظام طلاب
 */
public class Student {
    // ─── Fields خاصة — لا وصول مباشر ───
    private String name;       // اسم الطالب
    private String studentId;  // الرقم الجامعي
    private double gpa;        // المعدل التراكمي
    private int age;           // العمر

    // ─── Constructor ───
    public Student(String name, String studentId, double gpa, int age) {
        this.name = name;
        setStudentId(studentId);  // نستخدم Setter للتحقق
        setGpa(gpa);
        setAge(age);
    }

    // ─── Getters — للقراءة فقط ───
    public String getName() {
        return name;  // إرجاع نسخة — الاسم String immutable فلا مشكلة
    }

    public String getStudentId() {
        return studentId;
    }

    public double getGpa() {
        return gpa;
    }

    public int getAge() {
        return age;
    }

    // ─── Setters — مع Validation ───
    public void setGpa(double gpa) {
        if (gpa < 0.0 || gpa > 4.0) {
            throw new IllegalArgumentException(
                "المعدل يجب أن يكون بين 0.0 و 4.0، القيمة: " + gpa
            );
        }
        this.gpa = gpa;  // this يميز بين Parameter والـ Field
    }

    public void setAge(int age) {
        if (age < 16 || age > 100) {
            throw new IllegalArgumentException("عمر غير منطقي: " + age);
        }
        this.age = age;
    }

    public void setStudentId(String studentId) {
        if (studentId == null || !studentId.matches("\\\\d{8}")) {
            throw new IllegalArgumentException("الرقم الجامعي يجب أن يكون 8 أرقام");
        }
        this.studentId = studentId;
    }

    // ─── Business Logic داخل الـ Class ───
    public String getGradeLevel() {
        if (gpa >= 3.5) return "ممتاز";
        if (gpa >= 2.5) return "جيد";
        if (gpa >= 1.5) return "مقبول";
        return "ضعيف";
    }

    @Override
    public String toString() {
        return String.format("طالب[%s] %s — GPA: %.2f (%s)",
            studentId, name, gpa, getGradeLevel());
    }
}

// ─── الاستخدام ───
class EncapsulationDemo {
    public static void main(String[] args) {
        Student s = new Student("أحمد محمد", "20210001", 3.75, 20);
        System.out.println(s);
        // s.gpa = -5;     // ❌ خطأ compile-time — gpa is private
        s.setGpa(3.9);     // ✅ عبر واجهة محكومة
        System.out.println(s.getGradeLevel());
    }
}
```

---

## رسومات ASCII

```
  بدون Encapsulation                 مع Encapsulation
  ┌─────────────────┐               ┌─────────────────────────┐
  │   Student       │               │       Student           │
  │ ┌─────────────┐ │               │  ┌───────────────────┐  │
  │ │ name (public)│◄── أي كود     │  │ name (private)    │  │
  │ │ gpa (public) │◄── يعدّل       │  │ gpa (private)     │  │
  │ └─────────────┘ │    مباشرة!    │  └─────────┬─────────┘  │
  └─────────────────┘               │            │            │
                                    │   ┌────────▼────────┐  │
                                    │   │ getGpa()        │  │
                                    │   │ setGpa(val)     │◄─┼── واجهة
                                    │   │ getGradeLevel() │  │   محكومة
                                    │   └─────────────────┘  │
                                    └─────────────────────────┘
```

---

## UML بسيط

```
┌─────────────────────────────────────┐
│              Student                │
├─────────────────────────────────────┤
│ - name: String        «private»     │
│ - studentId: String   «private»     │
│ - gpa: double         «private»     │
│ - age: int            «private»     │
├─────────────────────────────────────┤
│ + Student(name, id, gpa, age)       │
│ + getName(): String                 │
│ + getGpa(): double                  │
│ + setGpa(gpa: double): void         │
│ + setAge(age: int): void            │
│ + getGradeLevel(): String           │
│ + toString(): String                │
└─────────────────────────────────────┘
         ▲
         │ يتعامل معها فقط عبر
         │ Methods العامة
    ┌────┴────┐
    │ main()  │
    └─────────┘
```

---

## مقارنات

| الجانب | بدون Encapsulation | مع Encapsulation |
|--------|-------------------|------------------|
| الوصول للبيانات | مباشر (`public`) | عبر Methods |
| التحقق من القيم | مستحيل | في Setters |
| تغيير التنفيذ | يكسر الكود الخارجي | آمن — الواجهة ثابتة |
| الأمان | ضعيف | قوي |
| الصيانة | صعبة | سهلة |

راجع أيضًا: [[Comparisons/Class vs Object|Class vs Object]] | [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]

---

## أشهر الأخطاء

1. **جعل كل شيء `public`** — يُلغي فائدة Encapsulation.
2. **Setters بدون Validation** — لا فرق عن `public` field.
3. **إرجاع مرجع mutable مباشرة** — يمكن تعديل البيانات عبر المرجع:
   ```java
   // ❌ خطر
   public List<String> getCourses() { return courses; }
   // ✅ آمن
   public List<String> getCourses() { return Collections.unmodifiableList(courses); }
   ```
4. **خلط منطق الأعمال (Business Logic) خارج الـ Class**.
5. **نسيان `this`** عند تشابه أسماء Parameters مع Fields.

---

## متى يُستخدم؟

- **دائمًا** في أي Class يحتوي على حالة (State).
- عند بناء Domain Models (Student, Account, Product).
- في أي API تريد التحكم بكيفية قراءة/كتابة البيانات.
- عند تطبيق مبادئ [[Design Principles/S - Single Responsibility|SRP]].

---

## أسئلة

1. لماذا نجعل Fields `private` وليس `protected` دائمًا؟
2. ما الفرق بين Data Hiding و Encapsulation؟
3. هل Getter بدون Setter يُعد Encapsulation كاملاً؟ متى؟
4. كيف يتعارض Encapsulation مع مبدأ «الشفافية»؟
5. ما علاقة Encapsulation بـ [[10 Interfaces/01 - ما هي Interface|Interface]]؟

---

## تمارين

1. أنشئ Class `BankAccount` مع `balance` خاص، وMethods: `deposit`, `withdraw`, `getBalance`.
2. أضف Validation: لا سحب بمبلغ أكبر من الرصيد.
3. أنشئ Class `Temperature` يقبل فقط قيم بين -273 و 1000 درجة.
4. لماذا `java.time.LocalDate` يُعد مثالاً ممتازاً على Encapsulation؟

---

## حلول

```java
// ─── تمرين 1 و 2: BankAccount ───
public class BankAccount {
    private final String accountNumber;
    private double balance;

    public BankAccount(String accountNumber, double initialBalance) {
        if (initialBalance < 0) throw new IllegalArgumentException("رصيد ابتدائي سالب");
        this.accountNumber = accountNumber;
        this.balance = initialBalance;
    }

    public void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("مبلغ الإيداع غير صالح");
        balance += amount;
    }

    public void withdraw(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("مبلغ السحب غير صالح");
        if (amount > balance) throw new IllegalArgumentException("رصيد غير كافٍ");
        balance -= amount;
    }

    public double getBalance() { return balance; }

    public String getAccountNumber() { return accountNumber; }
}

// ─── تمرين 3: Temperature ───
public class Temperature {
    private double celsius;

    public void setCelsius(double celsius) {
        if (celsius < -273.15) throw new IllegalArgumentException("أقل من الصفر المطلق");
        if (celsius > 1000) throw new IllegalArgumentException("حرارة مرتفعة جداً");
        this.celsius = celsius;
    }

    public double getCelsius() { return celsius; }
    public double getFahrenheit() { return celsius * 9.0 / 5.0 + 32; }
}
```

---

← [[05 Constructors/03 - Constructor Chaining|السابق]] | [[06 Encapsulation/02 - Getters و Setters|التالي: Getters و Setters]] →

#java #oop #encapsulation #chapter-06
""")

# ============ INHERITANCE ============
w("07 Inheritance/01 - ما هو Inheritance.md", """---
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
""")

# ============ POLYMORPHISM ============
w("08 Polymorphism/01 - ما هو Polymorphism.md", """---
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
""")

print("Enhanced core OOP lessons")

# ============ COMPARISONS ============
w("Comparisons/Class vs Object.md", """# Class مقابل Object

> [[Comparisons/00 - فهرس المقارنات|فهرس المقارنات]]

---

## الجدول الرئيسي

| الجانب | Class | Object |
|--------|-------|--------|
| **التعريف** | قالب (Blueprint) يصف الخصائص والسلوك | نسخة ملموسة (Instance) من الـ Class |
| **الوجود** | منطقي — يوجد في الكود | مادي — يُنشأ في الذاكرة (Heap) |
| **العدد** | واحد لكل نوع | متعدد — يمكن إنشاء آلاف Objects |
| **الكلمة المفتاحية** | `class` | `new` |
| **المثال** | `class Car { }` | `Car myCar = new Car();` |
| **الذاكرة** | Method Area (بيانات الـ Class) | Heap (بيانات كل Object) |
| **التغيير** | تعديل Class يؤثر على Objects المستقبلية | كل Object مستقل |

---

## تشبيه من الواقع

```
Class = مخطط البيت 🏗️
Object = بيت مبني فعلياً 🏠

مخطط واحد → يمكن بناء عشرات البيوت
كل بيت مستقل (لون مختلف، سكان مختلفون)
```

---

## مثال Java

```java
// ─── Class: القالب ───
public class Student {
    String name;   // Field — لكل Object نسخة خاصة
    int age;

    void study() {
        System.out.println(name + " يدرس");
    }
}

public class ClassVsObject {
    public static void main(String[] args) {
        // ─── Objects: نسخ ملموسة ───
        Student s1 = new Student();  // Object 1
        s1.name = "أحمد";
        s1.age = 20;

        Student s2 = new Student();  // Object 2 — مستقل تماماً
        s2.name = "فاطمة";
        s2.age = 22;

        s1.study();  // أحمد يدرس
        s2.study();  // فاطمة تدرس
        // s1 و s2 كائنان مختلفان في الذاكرة
    }
}
```

---

## رسم ASCII

```
     Class: Student                Objects في Heap
    ┌──────────────┐         ┌─────────┐  ┌─────────┐
    │ name: String │ ──new──►│ أحمد,20 │  │ فاطمة,22│
    │ age: int     │ ──new──►└─────────┘  └─────────┘
    │ study()      │              s1           s2
    └──────────────┘
      (قالب واحد)            (نسختان مستقلتان)
```

---

## أسئلة سريعة

1. هل يمكن وجود Object بدون Class؟ (لا في Java التقليدية)
2. هل تغيير Field في s1 يؤثر على s2؟ (لا)
3. ما الفرق بين `Student s;` و `Student s = new Student();`؟

---

راجع: [[02 Classes/01 - تعريف Class|تعريف Class]] | [[03 Objects/01 - إنشاء Objects|إنشاء Objects]] | [[Glossary/00 - المعجم|المعجم]]
""")

w("Comparisons/Interface vs Abstract Class.md", """# Interface مقابل Abstract Class

> [[Comparisons/00 - فهرس المقارنات|فهرس المقارنات]]

---

## الجدول الشامل

| الجانب | Interface | Abstract Class |
|--------|-----------|----------------|
| **الكلمة المفتاحية** | `interface` / `implements` | `abstract class` / `extends` |
| **الوراثة** | متعددة (implements A, B, C) | واحدة فقط (extends واحد) |
| **Constructors** | ❌ لا يوجد | ✅ يوجد |
| **Fields** | `public static final` فقط (افتراضياً) | أي نوع (instance fields) |
| **Methods** | abstract + default + static | abstract + concrete |
| **Access Modifiers للـ Methods** | public (افتراضياً) | أي modifier |
| **متى تُنشأ** | لا يُنشأ object مباشرة | لا يُنشأ object مباشرة |
| **الغرض** | عقد (Contract) — «ماذا» | قالب جزئي — «ماذا» + «كيف جزئياً» |
| **العلاقة** | can-do (قابل للمقارنة) | is-a (نوع من) |

---

## متى أستخدم أيهما؟

### استخدم Interface عندما:
- تريد **عقدًا** يطبقه أنواع مختلفة تمامًا (`Comparable`, `Runnable`).
- تحتاج **وراثة متعددة** للسلوك.
- لا يوجد كود مشترك لتشاركه.

### استخدم Abstract Class عندما:
- توجد **حقول مشتركة** و **كود مشترك** بين الأبناء.
- علاقة **is-a** واضحة.
- تريد توفير **تنفيذ افتراضي** لبعض Methods.

---

## مثال Java

```java
// ─── Interface: عقد ───
interface Flyable {
    void fly();  // abstract افتراضياً
    default void land() { System.out.println("هبوط"); }  // default method
}

// ─── Abstract Class: قالب جزئي ───
abstract class Bird {
    protected String species;  // حقل مشترك

    public Bird(String species) { this.species = species; }

    public void eat() { System.out.println(species + " يأكل"); }  // concrete

    public abstract void makeSound();  // abstract
}

// ─── تنفيذ ───
class Eagle extends Bird implements Flyable {
    public Eagle() { super("نسر"); }

    @Override public void makeSound() { System.out.println("صرخة"); }
    @Override public void fly() { System.out.println("يطير عالياً"); }
}
```

---

## UML

```
  ┌────────────────┐         ┌─────────────────┐
  │   «interface»  │         │  «abstract»     │
  │    Flyable     │         │      Bird       │
  ├────────────────┤         ├─────────────────┤
  │ + fly()        │         │ # species       │
  │ + land()       │         │ + eat()         │
  └───────┬────────┘         │ + makeSound()*  │
          │ implements       └────────┬────────┘
          │         extends           │
          └──────────┬────────────────┘
                     ▼
              ┌─────────────┐
              │    Eagle    │
              └─────────────┘
```

---

راجع: [[10 Interfaces/01 - ما هي Interface|Interface]] | [[11 Abstract Classes/01 - ما هي Abstract Class|Abstract Class]]
""")

print("Enhanced comparisons")

# ============ OBSIDIAN CONFIG ============
obsidian = V / ".obsidian"
obsidian.mkdir(exist_ok=True)

w(".obsidian/app.json", """{
  "alwaysUpdateLinks": true,
  "newFileLocation": "current",
  "attachmentFolderPath": "attachments",
  "showLineNumber": true,
  "strictLineBreaks": false,
  "readableLineLength": true
}""")

w(".obsidian/appearance.json", """{
  "theme": "moonstone",
  "baseFontSize": 16,
  "translucency": false
}""")

w(".obsidian/core-plugins.json", """[
  "file-explorer",
  "global-search",
  "switcher",
  "graph",
  "backlink",
  "outgoing-link",
  "tag-pane",
  "page-preview",
  "daily-notes",
  "templates",
  "note-composer",
  "command-palette",
  "editor-status",
  "bookmarks",
  "outline",
  "word-count",
  "file-recovery",
  "sync",
  "canvas",
  "properties",
  "bases"
]""")

w(".obsidian/graph.json", """{
  "collapse-filter": false,
  "search": "",
  "showTags": true,
  "showAttachments": false,
  "hideUnresolved": false,
  "showOrphans": true,
  "collapse-color-groups": false,
  "colorGroups": [],
  "collapse-display": false,
  "showArrow": true,
  "textFadeMultiplier": 0,
  "nodeSizeMultiplier": 1,
  "lineSizeMultiplier": 1,
  "collapse-forces": false,
  "centerStrength": 0.5,
  "repelStrength": 10,
  "linkStrength": 1,
  "linkDistance": 250,
  "scale": 1
}""")

# README for vault
w("README.md", """# Java OOP — حقيبة Obsidian الدراسية

## Object-Oriented Programming using Java

حقيبة دراسية شاملة باللغة العربية مع المصطلحات البرمجية بالإنجليزية.

### البدء السريع

1. افتح مجلد `Java OOP` كـ Vault في Obsidian
2. ابدأ من [[00 Dashboard/00 - الرئيسية|لوحة التحكم]]
3. اتبع الفصول بالترتيب من 01 إلى 18

### المحتويات

- **18 فصلًا** دراسيًا مع دروس تفصيلية
- **8 مشاريع** Java كاملة
- **Cheat Sheets** و **Flashcards** و **Quizzes**
- **مقارنات** و **علاقات UML** و **مبادئ SOLID**
- **معجم** 57+ مصطلح و **أسئلة مقابلات**

### المتطلبات

- [Obsidian](https://obsidian.md/) (مجاني)
- JDK 17+ لتشغيل أمثلة Java

---
صُنعت كمرجع جامعي كامل للفصل الدراسي.
""")

print("Done enhancing vault!")
