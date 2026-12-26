"""Ước tính chi phí chatbot. Đơn giá giả định tính bằng USD/triệu token."""
gia_vao = 2
gia_ra = 8
so_luot = 10_000


def chi_phi(luot, token_vao, token_ra):
    tien_vao = luot * token_vao * gia_vao / 1_000_000
    tien_ra = luot * token_ra * gia_ra / 1_000_000
    return tien_vao + tien_ra


# Mỗi lượt hỏi tương ứng một lần gọi, chưa tính phí dịch vụ khác.
goc = chi_phi(so_luot, 1200, 300)
rut_vao = chi_phi(so_luot, 1100, 300)
rut_ra = chi_phi(so_luot, 1200, 200)
print(f"Chi phí gốc: {goc:.2f} USD")
print(f"Bớt 100 token vào mỗi lượt: {rut_vao:.2f} USD")
print(f"Bớt 100 token ra mỗi lượt: {rut_ra:.2f} USD")
print(f"Giảm được khi rút đầu ra: {goc - rut_ra:.2f} USD")
