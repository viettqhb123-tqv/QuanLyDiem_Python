
import csv

def doc_du_lieu():
    danh_sach = []

    with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            sinh_vien = {
                "ma_sv": row["ma_sv"],
                "ho_ten": row["ho_ten"],
                "diem_python": float(row["diem_python"]),
                "diem_CSDL": float(row["diem_CSDL"])
            }

            danh_sach.append(sinh_vien)

    return danh_sach
def tinh_diem_trung_binh(diem_python, diem_CSDL):
    return (diem_python + diem_CSDL) / 2
def xep_loai(diem):
    if diem >= 8.0:
        return "Gioi"
    elif diem >= 6.5:
        return "Kha"
    elif diem >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"
def hien_thi(danh_sach):
    print("DANH SACH SINH VIEN")
    print("-" * 70)

    for sv in danh_sach:
        dtb = tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_CSDL"]
        )

        loai = xep_loai(dtb)

        print("Ma SV:", sv["ma_sv"])
        print("Ho ten:", sv["ho_ten"])
        print("Diem Python:", sv["diem_python"])
        print("Diem CSDL:", sv["diem_CSDL"])
        print("Diem trung binh:", dtb)
        print("Xep loai:", loai)
        print("-" * 70)
def tim_sinh_vien_cao_nhat(danh_sach):
    cao_nhat = max(
        danh_sach,
        key=lambda sv: tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_CSDL"]
        )
    )

    dtb = tinh_diem_trung_binh(
        cao_nhat["diem_python"],
        cao_nhat["diem_CSDL"]
    )

    print("Sinh vien co diem cao nhat:")
    print(cao_nhat["ho_ten"])
    print("Diem trung binh:", dtb)
def main():
    danh_sach = doc_du_lieu()

    hien_thi(danh_sach)

    tim_sinh_vien_cao_nhat(danh_sach)


if __name__ == "__main__":
    main()
