#bai1

import os

def lay_ten_file_duong_dan(duong_dan):

    return os.path.basename(duong_dan)


def lay_ten_bai_hat(duong_dan):
    """Trả về tên bài hát không có phần mở rộng: ví dụ 'muabui' """
    ten_file = lay_ten_file_duong_dan(duong_dan)
    ten_bai, _ = os.path.splitext(ten_file)
    return ten_bai


# Test
duong_dan1 = r"d:\music\muabui.mp3"
duong_dan2 = "/home/user/songs/Trốn tìm - Đen Vâu.wav"
duong_dan3 = r"C:\Users\Linh\Music\Tình yêu màu nắng.mp3"

print(lay_ten_file_duong_dan(duong_dan1))
print(lay_ten_bai_hat(duong_dan1))
print(lay_ten_bai_hat(duong_dan2))
print(lay_ten_bai_hat(duong_dan3))

#bai2

chuoi = input("Nhập chuỗi: ")
ky_tu = input("Nhập ký tự cần đếm: ")

if len(ky_tu) != 1:
    print("Vui lòng nhập đúng 1 ký tự!")
else:
    so_lan = chuoi.count(ky_tu)
    print(f"Ký tự '{ky_tu}' xuất hiện {so_lan} lần trong chuỗi.")

#bai3

def giai_thua(n):
    if n < 0:
        raise ValueError("Không tính giai thừa số âm!")
    if n == 0 or n == 1:
        return 1
    return n * giai_thua(n - 1)


try:
    so = int(input("Nhập số nguyên để tính giai thừa: "))
    print(f"{so}! = {giai_thua(so)}")
except ValueError as e:
    print("Lỗi:", e)

#bai 4

chuoi = input("Nhập một chuỗi: ")

if not chuoi.strip():
    print("Lỗi: Bạn đã nhập chuỗi rỗng!")
else:
    print(f"Độ dài chuỗi: {len(chuoi)} ký tự")
    print(f"Độ dài không tính khoảng trắng đầu cuối: {len(chuoi.strip())}")

#bai 5

import matplotlib.pyplot as plt
import numpy as np

x1 = np.linspace(-5, 5, 400)
y1 = x1**2

x2 = np.linspace(0, 5, 400)
y2 = np.sqrt(x2)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Subplot 1
ax1.plot(x1, y1, 'b-', label='y = x²')
ax1.set_title('Hàm bậc hai')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.grid(True)
ax1.legend()

# Subplot 2
ax2.plot(x2, y2, 'r-', label='y = √x')
ax2.set_title('Hàm căn bậc hai')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()


#bai 6


chuoi = input("Nhập chuỗi cần đảo ngược: ")

chuoi_dao = ""
for ky_tu in chuoi:
    chuoi_dao = ky_tu + chuoi_dao

print("Chuỗi đảo ngược:", chuoi_dao)


#bai 7

mat_khau_dung = "thai123"

while True:
    nhap = input("Nhập mật khẩu: ")
    if nhap == mat_khau_dung:
        print("Đúng mật khẩu! Chào mừng bạn.")
        break
    else:
        print("Sai mật khẩu. Thử lại...")

#bai 9


class Animal:
    def __init__(self, ten, tuoi):
        self.ten = ten
        self._tuoi = tuoi

    @property
    def tuoi(self):
        return self._tuoi

    @tuoi.setter
    def tuoi(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Tuổi phải là số nguyên không âm!")
        self._tuoi = value

    def keu(self):
        return "Tiếng kêu chung chung"

    @classmethod
    def from_ten_tuoi(cls, chuoi):
        ten, tuoi_str = chuoi.split("-")
        return cls(ten.strip(), int(tuoi_str.strip()))

    @staticmethod
    def la_dong_vat(doi_tuong):
        return isinstance(doi_tuong, Animal)

    def __str__(self):
        return f"{self.ten} ({self.tuoi} tuổi)"


class Cho(Animal):
    def __init__(self, ten, tuoi, giong):
        super().__init__(ten, tuoi)
        self.giong = giong


        if not isinstance(giong, str) or not giong.strip():
            raise ValueError("Giống chó phải là chuỗi không rỗng!")

    def keu(self):
        return "Gâu gâu!"

    def __eq__(self, other):
        if not isinstance(other, Cho):
            return False
        return self.ten == other.ten and self.tuoi == other.tuoi and self.giong == other.giong

    def __str__(self):
        return f"Chó {self.ten} - {self.giong} ({self.tuoi} tuổi)"


try:
    con_vat1 = Animal("Mèo con", 2)
    con_vat2 = Cho("Buddy", 3, "Corgi")
    con_vat3 = Cho.from_ten_tuoi("Max - 5")

    print(con_vat1)
    print(con_vat2)
    print(con_vat3)
    print(con_vat2.keu())

    print("Buddy có phải chó không?", Animal.la_dong_vat(con_vat2))

    print("con_vat2 == con_vat3 ?", con_vat2 == con_vat3)


except ValueError as e:
    print("Lỗi:", e)

#bai 8-10

danh_sach = []
for i in range(5):
    s = input(f"Nhập chuỗi thứ {i+1}: ")
    danh_sach.append(s)

print("\nTrước khi sắp xếp:")
print(danh_sach)

n = len(danh_sach)

for i in range(n):
    print(f"\nLượt sắp xếp {i+1}:")
    for j in range(0, n - i - 1):
        if len(danh_sach[j]) < len(danh_sach[j + 1]):
            # Hoán đổi
            danh_sach[j], danh_sach[j + 1] = danh_sach[j + 1], danh_sach[j]
        print(danh_sach)

print("\nKết quả cuối cùng (theo độ dài giảm dần):")
print(danh_sach)

#bai 11

while True:
    print("\n" + "="*40)
    print("Chọn bài tập:")
    print("1. Trích xuất tên bài hát")
    print("2. Đếm ký tự")
    print("3. Giai thừa đệ quy")
    print("4. Độ dài chuỗi")
    print("5. Subplots matplotlib")
    print("6. Đảo ngược chuỗi")
    print("7. Nhập mật khẩu")
    print("8/10. Bubble sort độ dài chuỗi")
    print("9. Class Animal & Cho")
    print("0. Thoát")
    print("="*40)

    lua_chon = input("Nhập lựa chọn (0 để thoát): ").strip()

    if lua_chon == "0":
        print("Tạm biệt!")
        break
    elif lua_chon == "1":
        duong_dan = input("Nhập đường dẫn file nhạc: ")
        print("Tên file:", lay_ten_file_duong_dan(duong_dan))
        print("Tên bài hát:", lay_ten_bai_hat(duong_dan))
    elif lua_chon in ["8", "10"]:
        pass
    else:
        print("Chức năng đang phát triển hoặc không tồn tại!")


