# Doanh thu và đơn giao trễ

[Notebook](Shop_Data_Lab.ipynb) · [Google Colab](https://colab.research.google.com/github/quanlee2k4/Shop-Data-Lab/blob/main/Shop_Data_Lab.ipynb)

Phân tích hai bảng đơn hàng giả lập bằng Python và Pandas.

## Doanh thu theo kênh

[don_hang.csv](don_hang.csv) có một dòng trùng (DH02), hai đơn hủy và một đơn thiếu số tiền (DH09). Tổng hợp 10 đơn còn lại bằng [doanh_thu.py](doanh_thu.py).

| Kênh | Số đơn | Doanh thu |
|---|---:|---:|
| App | 4 | 600.000 đ |
| Web | 3 | 500.000 đ |
| Mạng xã hội | 3 | 340.000 đ |
| **Tổng** | **10** | **1.440.000 đ** |

Trung bình **144.000 đ/đơn**.

## Cảnh báo giao trễ

Kết quả từ [canh_bao.py](canh_bao.py) trên 12 đơn có sẵn điểm rủi ro trong [du_bao.csv](du_bao.csv).

| Ngưỡng | Báo đúng | Báo nhầm | Bỏ sót | Precision | Recall |
|---:|---:|---:|---:|---:|---:|
| 50 | 3 | 3 | 1 | 50% | 75% |
| 60 | 3 | 1 | 1 | 75% | 75% |
| 70 | 2 | 1 | 2 | 66,7% | 50% |

Ở ngưỡng 60, hệ thống báo nhầm A03 và bỏ sót A07.

## Chạy trên máy

```bash
python -m pip install -r requirements.txt
python doanh_thu.py
python canh_bao.py
```

[chi_phi.py](chi_phi.py) tính riêng chi phí chatbot theo đơn giá giả định.
