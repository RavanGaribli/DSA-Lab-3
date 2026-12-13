class PassengerNode:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, name, age):
        new_node = PassengerNode(name, age)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front is None:
            return None
        removed = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return removed

    def display(self, title):
        print(title)
        if self.front is None:
            print("  Boşdur.")
            return
        current = self.front
        idx = 1
        while current is not None:
            print(f"  {idx}. {current.name} ({current.age} yaş)")
            current = current.next
            idx += 1


class BusStop:
    def __init__(self):
        self.priority_queue = Queue()
        self.normal_queue = Queue()

    def add_passenger(self, name, age):
        if age > 65:
            self.priority_queue.enqueue(name, age)
            print(f"Prioritet növbəyə əlavə olundu: {name}, {age} yaş")
        else:
            self.normal_queue.enqueue(name, age)
            print(f"Normal növbəyə əlavə olundu: {name}, {age} yaş")

    def board_passenger(self):
        if not self.priority_queue.is_empty():
            p = self.priority_queue.dequeue()
            print(f"Avtobusa mindi (prioritet): {p.name}, {p.age} yaş")
            return
        if not self.normal_queue.is_empty():
            p = self.normal_queue.dequeue()
            print(f"Avtobusa mindi (normal): {p.name}, {p.age} yaş")
            return
        print("Dayanacaqda sərnişin yoxdur.")

    def display_all(self):
        self.priority_queue.display("Prioritet növbə (65+ yaş):")
        self.normal_queue.display("Normal növbə:")


if __name__ == "__main__":
    bus = BusStop()
    while True:
        print("\n1 - Sərnişin əlavə et | 2 - Avtobusa mindir | 3 - Növbələri göstər | 0 - Çıxış")
        choice = input("Seçim: ").strip()
        if choice == "1":
            name = input("Sərnişinin adı: ").strip()
            try:
                age = int(input("Yaşı: ").strip())
                bus.add_passenger(name, age)
            except ValueError:
                print("Yaş tam ədəd olmalıdır.")
        elif choice == "2":
            bus.board_passenger()
        elif choice == "3":
            bus.display_all()
        elif choice == "0":
            break
        else:
            print("Yanlış seçim.")