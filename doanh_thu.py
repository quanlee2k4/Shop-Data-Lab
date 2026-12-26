"""Tách đơn cần đối soát trước khi tính doanh thu theo kênh."""
from pathlib import Path

import pandas as pd

don = pd.read_csv(Path(__file__).with_name("don_hang.csv"))

# Hai bản ghi cùng mã nhưng khác nội dung cần được kiểm tra riêng.
sach = don.drop_duplicates()
if sach["ma_don"].duplicated().any():
    raise ValueError("Một mã đơn có nhiều bản ghi khác nhau. Hãy đối soát trước.")

da_thu = sach[sach["trang_thai"] == "da_thu"]
doi_soat = da_thu[da_thu["so_tien"].isna()]
hop_le = da_thu.dropna(subset=["so_tien"])
tien = hop_le["so_tien"]
theo_kenh = hop_le.groupby("kenh")["so_tien"].sum()

print("Số dòng trùng:", len(don) - len(sach))
print("Đơn hủy:", (sach["trang_thai"] == "huy").sum())
print("Cần đối soát:", doi_soat["ma_don"].tolist())
print("Số đơn đủ dữ liệu:", len(hop_le))
if not tien.empty:
    print("Tổng đã ghi nhận:", int(tien.sum()), "đồng")
    print("Trung bình mỗi đơn:", round(tien.mean()), "đồng")
    print("Nếu thay ô trống bằng 0:", round(da_thu["so_tien"].fillna(0).mean()), "đồng")
    print(theo_kenh.sort_values(ascending=False).astype(int).to_string())
else:
    print("Chưa có đơn đủ dữ liệu để tính doanh thu.")
