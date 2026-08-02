# التبعية Dependency

## الشرح

class يستخدم class آخر مؤقتًا (parameter, local).

## UML

```
┌─────────┐ - - - -> ┌──────────┐
│ Service │            │ Repository│
└─────────┘            └──────────┘
```

## مثال Java

```java
class OrderService {
    void process(Order o, PaymentGateway gw) {
        gw.charge(o.getTotal());
    }
}
```

راجع [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]].

[[Relationships/00 - فهرس العلاقات|← فهرس العلاقات]]
