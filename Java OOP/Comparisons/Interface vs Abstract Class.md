# Interface مقابل Abstract Class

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
