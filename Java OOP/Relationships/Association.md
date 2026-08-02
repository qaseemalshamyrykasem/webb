# الارتباط Association

## الشرح

علاقة «يعرف» بين classين؛ الأكثر عمومية.

## UML

```
┌─────────┐         ┌─────────┐
│ Student │────────>│ Course  │
└─────────┘  attends └─────────┘
```

## مثال Java

```java
class Student {
    private List<Course> courses; // يحضر مقررات
}
```

راجع [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]].

[[Relationships/00 - فهرس العلاقات|← فهرس العلاقات]]
