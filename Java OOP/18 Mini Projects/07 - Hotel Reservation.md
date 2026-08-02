---
tags: [project, java]
---

# حجز فندق Hotel Reservation

## الوصف

غرف، حجوزات، ضيوف مع Composition و ArrayList.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;

public class HotelReservation {
    public static void main(String[] args) {
        Hotel hotel = new Hotel("فندق النخيل");
        hotel.addRoom(new Room(101, "Single", 300));
        hotel.addRoom(new Room(102, "Double", 500));
        Guest g = new Guest("عبدالله", "0501234567");
        hotel.bookRoom(g, 102, "2026-08-10", "2026-08-12");
        hotel.listReservations();
    }
}

class Hotel {
    private String name;
    private List<Room> rooms = new ArrayList<>();
    private List<Reservation> reservations = new ArrayList<>();
    public Hotel(String name) { this.name = name; }
    public void addRoom(Room r) { rooms.add(r); }

    public void bookRoom(Guest g, int roomNum, String checkIn, String checkOut) {
        Room room = rooms.stream().filter(r -> r.getNumber() == roomNum).findFirst().orElse(null);
        if (room != null && room.isAvailable()) {
            Reservation res = new Reservation(g, room, checkIn, checkOut);
            reservations.add(res);
            room.setAvailable(false);
            System.out.println("تم الحجز: غرفة " + roomNum);
        }
    }

    public void listReservations() {
        reservations.forEach(r -> System.out.println(r));
    }
}

class Room {
    private int number; private String type; private double price; private boolean available = true;
    public Room(int n, String t, double p) { number=n; type=t; price=p; }
    public int getNumber() { return number; }
    public boolean isAvailable() { return available; }
    public void setAvailable(boolean a) { available = a; }
}

class Guest {
    private String name, phone;
    public Guest(String name, String phone) { this.name=name; this.phone=phone; }
    public String getName() { return name; }
}

class Reservation {
    private Guest guest; private Room room; private String checkIn, checkOut;
    public Reservation(Guest g, Room r, String in, String out) {
        guest=g; room=r; checkIn=in; checkOut=out;
    }
    @Override public String toString() {
        return guest.getName() + " — غرفة " + room.getNumber() + " (" + checkIn + " إلى " + checkOut + ")";
    }
}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
