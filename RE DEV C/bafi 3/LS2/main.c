#include <stdio.h>

int main() {

    int tuoi, ma_phim, ma_ghe, ma_doi_tuong;
    float gia_co_ban = 80000.0;
    float phu_thu_ghe = 0.0;
    float giam_gia = 0.0;
    int tong_tien = 0;

    // 1. Nhập dữ liệu đầu vào
    printf("--- HE THONG BAN VE PHIM CGV ---\n");
    printf("Nhap tuoi khang gia: ");
    scanf("%d", &tuoi);
    printf("Nhap ma loai phim (1-P, 2-T18): ");
    scanf("%d", &ma_phim);
    printf("Nhap ma loai ghe (1-Thuong, 2-VIP, 3-Couple): ");
    scanf("%d", &ma_ghe);
    printf("Nhap ma doi tuong (1-Thuong, 2-HS/SV): ");
    scanf("%d", &ma_doi_tuong);
    printf("\n");

    // Yêu cầu 1: Kiểm chuẩn dữ liệu đầu vào (Input Validation)
    if (tuoi <= 0 || (ma_phim != 1 && ma_phim != 2) || (ma_ghe != 1 && ma_ghe != 2 && ma_ghe != 3) || (ma_doi_tuong != 1 && ma_doi_tuong != 2)) {
        printf("LOI: Du lieu nhap vao khong hop le!\n");
        return 0; // Kết thúc chương trình
    }

    // Yêu cầu 2: Kiểm tra quy định giới hạn độ tuổi
    if (ma_phim == 2 && tuoi < 18) {
        printf("TU CHOI BAN VE: Khang gia chua du 18 tuoi de xem phim T18!\n");
        return 0; // Kết thúc chương trình
    }

    // Yêu cầu 3: Tính toán phụ thu và chiết khấu
    // Bắt buộc sử dụng switch-case cho loại ghế
    switch (ma_ghe) {
        case 1:
            phu_thu_ghe = 0.0;
            break;
        case 2:
            phu_thu_ghe = 15000.0;
            break;
        case 3:
            phu_thu_ghe = 30000.0;
            break;
    }

    // Bắt buộc sử dụng if-else cho đối tượng khán giả
    if (ma_doi_tuong == 2) {
        giam_gia = gia_co_ban * 0.20; // Học sinh / Sinh viên giảm 20%
    } else {
        giam_gia = 0.0; // Khán giả thường không giảm
    }

    // Tính toán tổng tiền
    float gia_sau_giam = gia_co_ban - giam_gia;
    tong_tien = (int)(gia_sau_giam + phu_thu_ghe); // Ép kiểu về số nguyên theo yêu cầu đầu ra

    // Yêu cầu 4: Hiển thị kết quả
    printf("--- HOA DON THANH TOAN ---\n");
    
    // In tên đối tượng
    if (ma_doi_tuong == 2) {
        printf("Doi tuong: Hoc sinh / Sinh vien\n");
    } else {
        printf("Doi tuong: Khach thong thuong\n");
    }

    // In tên loại ghế
    switch (ma_ghe) {
        case 1: printf("Loai ghe: Thuong\n"); break;
        case 2: printf("Loai ghe: VIP\n"); break;
        case 3: printf("Loai ghe: Couple\n"); break;
    }

    printf("Gia ve goc: %d VND\n", (int)gia_co_ban);
    printf("Giam gia uu dai: %d VND\n", (int)giam_gia);
    printf("Phu thu ghe: %d VND\n", (int)phu_thu_ghe);
    printf("Tong tien thanh toan: %d VND\n", tong_tien);

    return 0;
}