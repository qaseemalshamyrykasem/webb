# الوراثة Inheritance

## الشرح

is-a relationship؛ extends.

## UML

```
┌─────────┐
│ Animal  │
└────┬────┘
     │ extends
┌────▼────┐
│   Dog   │
└─────────┘
```

## مثال Java

```java
class Dog extends Animal {
    @Override void speak() { System.out.println("نباح"); }
}
```

راجع [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]].

[[Relationships/00 - فهرس العلاقات|← فهرس العلاقات]]
