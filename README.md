# Phân tích đơn hàng bằng Python và Pandas

Mình dùng Pandas để tính doanh thu theo từng kênh bán hàng và kiểm tra cảnh báo giao trễ trên hai bộ dữ liệu giả lập.

[Xem code và kết quả trong notebook](Shop_Data_Lab.ipynb) · [Mở trên Google Colab](https://colab.research.google.com/github/quanlee2k4/Shop-Data-Lab/blob/main/Shop_Data_Lab.ipynb)

## Doanh thu

Trong [danh sách đơn hàng](don_hang.csv), đơn DH02 bị nhập hai lần. Sau khi bỏ dòng trùng và hai đơn đã hủy, còn 11 đơn đã thu tiền. Mình tách riêng DH09 vì đơn này thiếu số tiền.

Tổng [doanh thu](doanh_thu.py) là **1.440.000 đồng** từ 10 đơn, trung bình **144.000 đồng/đơn**. Nếu điền 0 vào ô trống của DH09, tổng tiền vẫn vậy nhưng giá trị trung bình giảm xuống còn 130.909 đồng/đơn.

## Cảnh báo giao trễ

[Bảng thứ hai](du_bao.csv) có 12 đơn, trong đó 4 đơn giao trễ. Mình dùng điểm rủi ro có sẵn trong bảng để [so sánh hai ngưỡng cảnh báo](canh_bao.py).

| Ngưỡng | Báo đúng | Báo nhầm | Bỏ sót | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| 50 | 3 | 3 | 1 | 50% | 75% |
| 70 | 2 | 1 | 2 | 66,7% | 50% |

Khi hạ ngưỡng từ 70 xuống 50, có thêm ba đơn bị cảnh báo. Chỉ A04 giao trễ, còn A05 và A06 đều giao đúng hẹn.

## Chạy trên máy

```bash
python -m pip install -r requirements.txt
python doanh_thu.py
python canh_bao.py
```

Phần [ước tính chi phí chatbot](chi_phi.py) dùng đơn giá giả định. Có thể chạy riêng bằng `python chi_phi.py`.
