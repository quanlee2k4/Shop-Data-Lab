GIA_VAO = 2
GIA_RA = 8


def chi_phi(so_luot, token_vao, token_ra):
    return so_luot * (token_vao * GIA_VAO + token_ra * GIA_RA) / 1_000_000


if __name__ == "__main__":
    so_luot = 10_000
    goc = chi_phi(so_luot, 1200, 300)
    print(f"Chi phí cho {so_luot:,} lượt: {goc:.2f} USD")
    print(f"Giảm 100 token đầu vào mỗi lượt: {chi_phi(so_luot, 1100, 300):.2f} USD")
    print(f"Giảm 100 token đầu ra mỗi lượt: {chi_phi(so_luot, 1200, 200):.2f} USD")
