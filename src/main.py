import csv
import os


def tinh_diem_trung_binh(diem_python, diem_csdl):
    return round((diem_python + diem_csdl) / 2, 2)


def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


def doc_du_lieu(duong_dan):
    if not os.path.exists(duong_dan):
        raise FileNotFoundError(f"Khong tim thay tep du lieu: {duong_dan}")

    danh_sach = []
    with open(duong_dan, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for dong, row in enumerate(reader, start=2):
            try:
                diem_py = float(row["diem_python"])
                diem_csdl = float(row["diem_cSDL"])
            except ValueError:
                raise ValueError(f"Diem khong hop le o dong {dong}")

            if not (0 <= diem_py <= 10 and 0 <= diem_csdl <= 10):
                raise ValueError(
                    f"Diem phai nam trong khoang 0 - 10 (loi o dong {dong})"
                )

            dtb = tinh_diem_trung_binh(diem_py, diem_csdl)
            loai = xep_loai(dtb)

            danh_sach.append({
                "ma_sv": row["ma_sv"].strip(),
                "ho_ten": row["ho_ten"].strip(),
                "diem_python": diem_py,
                "diem_cSDL": diem_csdl,
                "diem_tb": dtb,
                "xep_loai": loai,
            })
    return danh_sach


def ghi_bao_cao(duong_dan_bao_cao, danh_sach, sv_cao_nhat):
    os.makedirs(os.path.dirname(duong_dan_bao_cao), exist_ok=True)
    with open(duong_dan_bao_cao, mode="w", encoding="utf-8") as f:
        f.write("=== BAO CAO THONG KE DIEM HOC TAP ===\n")
        f.write(f"Tong so sinh vien: {len(danh_sach)}\n")
        f.write(f"Diem trung binh cao nhat: {sv_cao_nhat['diem_tb']}\n")
        f.write(
            f"Sinh vien dat ket qua cao nhat: {sv_cao_nhat['ho_ten']} ({sv_cao_nhat['ma_sv']})\n"
        )


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_csv = os.path.join(base_dir, "data", "sinhvien.csv")
    file_baocao = os.path.join(base_dir, "result", "baocao.txt")

    try:
        danh_sach = doc_du_lieu(file_csv)
    except (FileNotFoundError, ValueError) as e:
        print(f"Loi: {e}")
        return

    if not danh_sach:
        print("Danh sach sinh vien trong.")
        return

    print(
        f"{'Ma SV':<8} {'Ho Ten':<16} {'Python':<8} {'CSDL':<8} {'Diem TB':<9} {'Xep Loai'}"
    )
    print("-" * 65)
    for sv in danh_sach:
        print(
            f"{sv['ma_sv']:<8} {sv['ho_ten']:<16} {sv['diem_python']:<8} "
            f"{sv['diem_cSDL']:<8} {sv['diem_tb']:<9} {sv['xep_loai']}"
        )

    sv_cao_nhat = max(danh_sach, key=lambda x: x["diem_tb"])
    print("-" * 65)
    print(
        f"Sinh vien co diem trung binh cao nhat: {sv_cao_nhat['ho_ten']} "
        f"({sv_cao_nhat['ma_sv']}) - Diem TB: {sv_cao_nhat['diem_tb']}"
    )

    ghi_bao_cao(file_baocao, danh_sach, sv_cao_nhat)
    print(f"Da luu bao cao tai: {file_baocao}")


if __name__ == "__main__":
    main()
