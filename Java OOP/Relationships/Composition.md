# التركيب Composition

## الشرح

علاقة «جزء من» قوية؛ دورة حياة الجزء مرتبطة بالكل.

## UML

```
┌──────┐     ◆┌──────┐
│ Car  │────────│Engine│
└──────┘        └──────┘
```

## مثال Java

```java
class Car {
    private final Engine engine = new Engine(); // يُنشأ مع السيارة
}
```

راجع [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]].

[[Relationships/00 - فهرس العلاقات|← فهرس العلاقات]]
