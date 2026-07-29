students = [
    {
        "id": "SV01",
        "name": " Nguyen Van An ",
        "email": " an.nguyen@rikkei.edu.vn ",
        "phone": " 0987654321 "
    },
    {
        "id": "SV02",
        "name": " Tran Thi Bich ",
        "email": " bich_gmail.com ",
        "phone": " 0912345678 "
    },
    {
        "id": "SV03",
        "name": " Le Hoang Cuong ",
        "email": " cuong@gmail.com ",
        "phone": " 09876abcde "
    },
    {
        "id": "SV04",
        "name": " Pham Minh Dung ",
        "email": " dung@gmail.com ",
        "phone": " 0355667788 "
    }
]

for student in students:
    student["name"] = student["name"].strip()
    student["email"] = student["email"].strip()
    student["phone"] = student["phone"].strip()

    email = student["email"]
    phone = student["phone"]

    if email.count("@") != 1:
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (Thieu @)"
        )
    elif not (email.endswith(".com") or email.endswith(".edu.vn")):
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (Sai duoi email)"
        )
    elif len(phone) != 10:
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT khong du 10 so)"
        )
    elif not phone.startswith("0"):
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT khong bat dau bang 0)"
        )
    elif not phone.isdigit():
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT chua chu)"
        )
    else:
        print(
            f"[{student['id']}] {student['name']} | Email: {email} | SDT: {phone} -> HO SO HOP LE"
        )