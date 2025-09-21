# dữ liệu JSON
data = {
  "s1": {"id": 1001, "name": "than thi det", "email": "det@gmail.com", "dept": "r&d", "salary": 5000},
  "s2": {"id": 1002, "name": "tran van coi", "email": "coi@hotmail.com", "dept": "acc", "salary": 4000},
  "s3": {"id": 1003, "name": "Hoang thi men", "email": "men@gmail.com", "dept": "r&d", "salary": 3000},
  "s4": {"id": 1004, "name": "Nguyen Van An", "email": "an@gmail.com", "dept": "acc", "salary": 3500},
  "s5": {"id": 1005, "name": "Nguyen Thi Hoa", "email": "hoa@yahoo.com", "dept": "hr", "salary": 4500},
  "s6": {"id": 1006, "name": "Pham Van Nam", "email": "nam@gmail.com", "dept": "r&d", "salary": 6000}
}

# 1. Tổng lương phòng ban
def tong_luong(dept):
    return sum(emp["salary"] for emp in data.values() if emp["dept"] == dept)

# 2. Đếm người họ Nguyễn
def dem_ho_nguyen():
    return sum(1 for emp in data.values() if emp["name"].lower().startswith("nguyen"))

# 3. Đếm người dùng Gmail
def dem_gmail():
    return sum(1 for emp in data.values() if "@gmail.com" in emp["email"])

# 4. Thống kê mở rộng
def thong_ke_khac():
    tong = sum(emp["salary"] for emp in data.values())
    tb = tong / len(data)
    max_emp = max(data.values(), key=lambda x: x["salary"])
    dept_count = {}
    for emp in data.values():
        dept_count[emp["dept"]] = dept_count.get(emp["dept"], 0) + 1
    return {
        "tong_luong_cong_ty": tong,
        "luong_trung_binh": tb,
        "nguoi_luong_cao_nhat": max_emp,
        "so_nv_theo_phong_ban": dept_count
    }

print("Tổng lương R&D:", tong_luong("r&d"))
print("Số người họ Nguyễn:", dem_ho_nguyen())
print("Số người dùng Gmail:", dem_gmail())
print("Thống kê khác:", thong_ke_khac())
