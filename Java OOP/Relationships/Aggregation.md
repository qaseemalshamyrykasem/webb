# التجميع Aggregation

## الشرح

علاقة «جزء من» ضعيفة؛ الأجزاء قد تعيش بمفردها.

## UML

```
┌──────────┐       ◇┌─────────┐
│Department│──────────│Professor│
└──────────┘          └─────────┘
```

## مثال Java

```java
class Department {
    private List<Professor> professors; // قد يعملون في أقسام أخرى
}
```

راجع [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]].

[[Relationships/00 - فهرس العلاقات|← فهرس العلاقات]]
