# jumlah = int(input("Masukkan jumlah Mahasiswa: "))
# arrNama=[]
# arrNilai =[]

# for index in range(jumlah):
#     print(f"Mahasiswa ke-{index+1}")
#     sNama=input("Masukkan nama: ")
#     fNilai=float(input("Masukkan nilai: "))

#     arrNama.append(sNama)
#     arrNilai.append(fNilai)

# Total = 0
# for fNilai in arrNilai:
#     Total+=fNilai

# ratarata= Total/jumlah

# print("HASIL NILAI MAHASISWA")
# for index in range(jumlah):
#     print(f"{arrNama[index]} = {arrNilai[index]}")

# print(f"Rata-rata nilai: {ratarata}")


class DynamicCircularQueue:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size
        self.front = 0
        self.rear = -1
        self.count = 0

    def resize(self):
        new_size = self.size * 2
        new_data = [None] * new_size

        i = self.front
        for j in range(self.count):
            new_data[j] = self.data[i]
            i = (i + 1) % self.size

        self.data = new_data
        self.size = new_size
        self.front = 0
        self.rear = self.count - 1

        print("Resize ke", new_size)

    def enqueue(self, value):
        if self.count == self.size:
            self.resize()

        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = value
        self.count += 1

        print("Enqueue:", value)

    def dequeue(self):
        if self.count == 0:
            print("Kosong")
            return

        val = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.size
        self.count -= 1

        print("Dequeue:", val)

    def display(self):
        print("Array:", self.data)
        print("Front:", self.front, "Rear:", self.rear, "Count:", self.count)
        print("-" * 30)

    
q = DynamicCircularQueue(3)

# isi banyak
for i in range(1, 10):
    q.enqueue(i)

q.display()

# keluarkan sebagian
for _ in range(5):
    q.dequeue()

q.display()

# tambah lagi
for i in range(10, 15):
    q.enqueue(i)

q.display()