"""Đánh giá điểm rủi ro có sẵn trên thang 0–100."""
from pathlib import Path
import pandas as pd

du_lieu = pd.read_csv(Path(__file__).with_name("du_bao.csv"))


def danh_gia(bang, nguong):
    bao = bang["diem"] >= nguong
    tre = bang["tre_that"] == 1
    dung = (bao & tre).sum()       # Báo trễ và thực tế trễ
    nham = (bao & ~tre).sum()     # Báo trễ nhưng giao đúng hẹn
    sot = (~bao & tre).sum()      # Không báo nhưng thực tế trễ

    # Nếu không có mẫu để chia thì tỷ lệ chưa xác định.
    precision = dung / bao.sum() if bao.sum() else None
    recall = dung / tre.sum() if tre.sum() else None
    return dung, nham, sot, precision, recall


for nguong in [50, 70]:
    dung, nham, sot, p, r = danh_gia(du_lieu, nguong)
    print("Ngưỡng:", nguong)
    print("Báo đúng:", dung, "| Báo nhầm:", nham, "| Bỏ sót:", sot)
    print("Precision:", f"{p:.1%}" if p is not None else "Chưa xác định")
    print("Recall:", f"{r:.1%}" if r is not None else "Chưa xác định")
