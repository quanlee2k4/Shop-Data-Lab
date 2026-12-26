# Shop Data Lab

Ba bài Python nhỏ dùng dữ liệu giả lập của một cửa hàng online. Có thể xem cả mã và kết quả trong [notebook](Shop_Data_Lab.ipynb).

![Doanh thu đã ghi nhận, số đơn giao trễ và chi phí chatbot](ket-qua.png)

## 1. Vì sao tổng tiền đúng mà giá trị trung bình lại sai?

Trong [bảng đơn hàng](don_hang.csv), DH02 bị ghi hai lần và DH09 bị thiếu số tiền. Sau khi bỏ dòng trùng và hai đơn hủy, còn 11 đơn đã thu. Chỉ 10 đơn có đủ dữ liệu.

| Cách xử lý DH09 | Tổng ghi nhận | Trung bình mỗi đơn |
|---|---:|---:|
| Tách riêng để đối soát | 1.440.000 đ | 144.000 đ |
| Thay ô thiếu bằng 0 | 1.440.000 đ | 130.909 đ |

[Mã tính doanh thu](doanh_thu.py) dùng cách đầu tiên. Một ô trống chưa đủ để kết luận đơn hàng được miễn phí.

## 2. Chỉ kịp gọi ba khách trước giờ giao hàng

[Bảng dự báo](du_bao.csv) có 12 đơn, trong đó 4 đơn giao trễ. Mỗi đơn có sẵn một điểm rủi ro giả lập từ 0 đến 100. [Chương trình](canh_bao.py) đánh giá hai ngưỡng cảnh báo trên cùng bảng, không huấn luyện mô hình.

| Ngưỡng | Số cuộc gọi | Báo đúng | Báo nhầm | Bỏ sót | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| 50 | 6 | 3 | 3 | 1 | 50,0% | 75,0% |
| 70 | 3 | 2 | 1 | 2 | 66,7% | 50,0% |

Nếu chỉ gọi được ba khách, ngưỡng 70 vừa đủ. Hạ xuống 50 cần thêm ba cuộc gọi và phát hiện thêm một đơn trễ. Mười hai đơn chỉ đủ để minh họa cách tính.

## 3. Rút ngắn câu hỏi hay câu trả lời?

[Chương trình tính chi phí](chi_phi.py) giả định mỗi tháng có 10.000 lượt hỏi, mỗi lượt gọi một lần với 1.200 token vào và 300 token ra. Giá minh họa lần lượt là 2 và 8 USD trên một triệu token.

Với cùng mức cắt 100 token mỗi lượt, rút đầu vào giảm chi phí từ 48 xuống 46 USD. Rút đầu ra còn 40 USD. Trước khi giới hạn độ dài câu trả lời, cần kiểm tra xem chatbot có bỏ sót phí hoặc điều kiện đổi hàng không.

## Chạy thử

Mở [Google Colab](https://colab.research.google.com/) và tải lên [Shop_Data_Lab.ipynb](Shop_Data_Lab.ipynb). Mỗi ô có sẵn dữ liệu và chạy độc lập. Để xem tác động của một đơn hàng, đổi ngưỡng 50 thành 45 và theo dõi đơn A07.

Nếu dùng Python trên máy, chạy các lệnh sau trong thư mục này.

```sh
python -m pip install -r requirements.txt
python doanh_thu.py
python canh_bao.py
python chi_phi.py
```

Các tệp Python đọc CSV trong cùng thư mục. Notebook dùng bản dữ liệu riêng để có thể chạy trên Colab. Ảnh tóm tắt thể hiện kết quả với dữ liệu gốc.

*ChatGPT hỗ trợ tạo dữ liệu mẫu, viết mã và biên tập tài liệu.*
