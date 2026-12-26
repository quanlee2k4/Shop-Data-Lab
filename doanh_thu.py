from pathlib import Path

import pandas as pd


def tinh_doanh_thu(don):
    sach = don.drop_duplicates()
    if sach["ma_don"].duplicated().any():
        raise ValueError("Có đơn trùng mã nhưng khác thông tin.")

    da_thu = sach.loc[sach["trang_thai"] == "da_thu"]
    thieu_tien = da_thu.loc[da_thu["so_tien"].isna(), "ma_don"]
    hop_le = da_thu.dropna(subset=["so_tien"])
    theo_kenh = hop_le.groupby("kenh")["so_tien"].agg(so_don="size", doanh_thu="sum")
    return theo_kenh.sort_values("doanh_thu", ascending=False), thieu_tien.tolist()


if __name__ == "__main__":
    don = pd.read_csv(Path(__file__).with_name("don_hang.csv"))
    bang, thieu = tinh_doanh_thu(don)
    print("Đơn thiếu số tiền:", ", ".join(thieu) or "Không có")
    print(bang.to_string(float_format="{:,.0f}".format))

    so_don = bang["so_don"].sum()
    tong = bang["doanh_thu"].sum()
    print(f"Tổng cộng: {so_don} đơn, {tong:,.0f} đồng")
    if so_don:
        print(f"Trung bình: {tong / so_don:,.0f} đồng/đơn")
