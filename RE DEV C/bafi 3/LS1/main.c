#include <stdio.h>

int main() {
    int maPhim, tuoi, loaiGhe, doiTuong;
    int gia_co_ban = 80000;
    int phu_thu = 0;
    int tong_truoc_giam = 0, tien_giam = 0, tong_tien_thanh_toan = 0;

    // 2. Nhập dữ liệu đầu vào
    printf("=== HE THONG BAN VE PHIM CGV / LOTTE ===\n");
    printf("Nhap ma loai phim (1: Phim P, 2: Phim C18): ");
    scanf("%d", &maPhim);

    printf("Nhap tuoi cua khan gia: ");
    scanf("%d", &tuoi);

    printf("Nhap loai ghe (1: Ghe Thuong, 2: Ghe VIP): ");
    scanf("%d", &loaiGhe);

    printf("Nhap doi tuong (1: Khach thong thuong, 2: HSSV): ");
    scanf("%d", &doiTuong);
    printf("\n"); // In thêm một dòng trống cho giống kịch bản mẫu

    // 3. Kiểm duyệt độ tuổi (Điều kiện tiên quyết)
    if (maPhim == 2 && tuoi < 18) {
        printf("[THONG BAO] Tu choi ban ve: Khan gia chua du 18 tuoi de xem phim mac C18!\n");
        return 0; // Dừng chương trình ngay lập tức
    }

    // 4. Xác định phụ thu bằng cấu trúc switch-case
    switch (loaiGhe) {
        case 1:
            phu_thu = 0;
            break;
        case 2:
            phu_thu = 15000;
            break;
        default:
            printf("[LOI] Ma loai ghe khong hop le! Vui long chon 1 (Thuong) hoac 2 (VIP).\n");
            return 0; // Dừng chương trình do lỗi dữ liệu
    }

    // 5. Tính toán chi phí cơ bản
    tong_truoc_giam = gia_co_ban + phu_thu;

    // 6. Tính toán chiết khấu (20% cho HSSV)
    if (doiTuong == 2) {
        tien_giam = tong_truoc_giam * 0.2; // 0.2 tương đương 20%
    }

    tong_tien_thanh_toan = tong_truoc_giam - tien_giam;

    // 7. Xuất hóa đơn
    printf("=== HOA DON THANH TOAN VE PHIM ===\n");
    printf("Gia ve chuan: %d VND\n", gia_co_ban);
    printf("Phu thu ghe VIP: %d VND\n", phu_thu);
    printf("Tong phi dich vu: %d VND\n", tong_truoc_giam);
    printf("Giam gia HSSV (20%%): %d VND\n", tien_giam);
    printf("-----------------------------------\n");
    printf("TONG TIEN PHAI THANH TOAN: %d VND\n", tong_tien_thanh_toan);

    return 0;
}