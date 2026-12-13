class CustomerNode:
    def __init__(self, name, medicine):
        self.name = name
        self.medicine = medicine
        self.next = None


class PharmacyQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def add_customer(self, name, medicine):
        new_node = CustomerNode(name, medicine)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        print(f"Əlavə olundu: {name} | Dərman: {medicine}")

    def serve_customer(self):
        if self.front is None:
            print("Növbə boşdur, müştəri yoxdur.")
            return
        customer = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        print(f"Dərman verildi və çıxarıldı: {customer.name} ({customer.medicine})")

    def display_customers(self):
        if self.front is None:
            print("Növbədə müştəri yoxdur.")
            return
        print("Aptek növbəsi:")
        current = self.front
        order = 1
        while current is not None:
            print(f"  {order}. {current.name} — {current.medicine}")
            current = current.next
            order += 1


if __name__ == "__main__":
    queue = PharmacyQueue()
    while True:
        print("\n1 - Müştəri əlavə et | 2 - İlk müştəriyə dərman ver | 3 - Növbəni göstər | 0 - Çıxış")
        choice = input("Seçim: ").strip()
        if choice == "1":
            name = input("Müştərinin adı: ").strip()
            medicine = input("Dərman adı: ").strip()
            queue.add_customer(name, medicine)
        elif choice == "2":
            queue.serve_customer()
        elif choice == "3":
            queue.display_customers()
        elif choice == "0":
            break
        else:
            print("Yanlış seçim.")