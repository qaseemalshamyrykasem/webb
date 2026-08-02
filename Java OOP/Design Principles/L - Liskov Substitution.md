# مبدأ ليسكوف LSP

## الشرح

الابن يجب أن يُستبدل بالأب دون كسر السلوك.

## في Java OOP

هذا المبدأ من [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]] الأساسية لبناء أنظمة قابلة للصيانة.

## مثال

```java
class Rectangle { protected int w, h;
    void setW(int w){this.w=w;} void setH(int h){this.h=h;}
    int area(){return w*h;}
}
// Square كـ Rectangle قد يكسر LSP إن غيّر السلوك
```

## أسئلة

1. كيف يُطبّق Liskov Substitution Principle في مشروعك الجامعي؟
2. ما علامة انتهاك هذا المبدأ في الكود؟

[[Design Principles/00 - فهرس المبادئ|← فهرس المبادئ]]
