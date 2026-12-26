from pathlib import Path

import pandas as pd


def danh_gia(don, nguong):
    bao = don["diem"] >= nguong
    tre = don["tre_that"] == 1

    dung = (bao & tre).sum()
    nham = don.loc[bao & ~tre, "ma_don"].tolist()
    sot = don.loc[~bao & tre, "ma_don"].tolist()

    return {
        "Ngưỡng": nguong,
        "Báo đúng": int(dung),
        "Báo nhầm": ", ".join(nham) or "—",
        "Bỏ sót": ", ".join(sot) or "—",
        "Precision": f"{dung / bao.sum():.1%}" if bao.any() else "—",
        "Recall": f"{dung / tre.sum():.1%}" if tre.any() else "—",
    }


if __name__ == "__main__":
    don = pd.read_csv(Path(__file__).with_name("du_bao.csv"))
    ket_qua = [danh_gia(don, n) for n in (50, 60, 70)]
    print(pd.DataFrame(ket_qua).to_string(index=False))
