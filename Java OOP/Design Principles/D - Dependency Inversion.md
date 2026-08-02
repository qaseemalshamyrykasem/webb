# مبدأ انعكاس التبعية DIP

## الشرح

اعتمد على abstractions لا concrete classes.

## في Java OOP

هذا المبدأ من [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]] الأساسية لبناء أنظمة قابلة للصيانة.

## مثال

```java
interface MessageService { void send(String msg); }
class EmailService implements MessageService {
    public void send(String msg) { System.out.println("Email: " + msg); }
}
class Notification {
    private MessageService service;
    Notification(MessageService s) { service = s; }
    void notify(String m) { service.send(m); }
}
```

## أسئلة

1. كيف يُطبّق Dependency Inversion Principle في مشروعك الجامعي؟
2. ما علامة انتهاك هذا المبدأ في الكود؟

[[Design Principles/00 - فهرس المبادئ|← فهرس المبادئ]]
