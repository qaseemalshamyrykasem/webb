# مبدأ فصل الواجهات ISP

## الشرح

واجهات صغيرة متخصصة أفضل من واجهة ضخمة.

## في Java OOP

هذا المبدأ من [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]] الأساسية لبناء أنظمة قابلة للصيانة.

## مثال

```java
// سيء
interface Worker { void work(); void eat(); void sleep(); }
// جيد
interface Workable { void work(); }
interface Feedable { void eat(); }
```

## أسئلة

1. كيف يُطبّق Interface Segregation Principle في مشروعك الجامعي؟
2. ما علامة انتهاك هذا المبدأ في الكود؟

[[Design Principles/00 - فهرس المبادئ|← فهرس المبادئ]]
