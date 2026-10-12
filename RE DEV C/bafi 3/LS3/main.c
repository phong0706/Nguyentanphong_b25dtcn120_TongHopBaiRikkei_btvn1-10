#include <stdio.h>

int main() {
    int tuoi, mac_phim, suat_chieu, loai_ghe, la_ngay_thuong, doi_tuong;
    long gia_ve_goc = 0, phu_thu_ghe = 0, tien_giam = 0, tong_tien = 0;
    int phan_tram_giam = 0;

    printf("=== HỆ THỐNG QUẢN LÝ BÁN VÉ CGV CINEMA ===\n");
    
    printf("Nhập tuổi của khách hàng: ");
    scanf("%d", &tuoi);
    if (tuoi < 0 || tuoi > 120) {
        printf("Lỗi: Số tuổi nhập vào không hợp lệ!\n");
        return 0;
    }

    printf("Nhập mác phim (1: P, 2: T16, 3: T18): ");
    scanf("%d", &mac_phim);
    if (mac_phim == 2 && tuoi < 16) {
        printf("Từ chối bán vé: Phim T16 yêu cầu khán giả từ 16 tuổi trở lên!\n");
        return 0;
    } else if (mac_phim == 3 && tuoi < 18) {
        printf("Từ chối bán vé: Phim T18 cấm khán giả dưới 18 tuổi!\n");
        return 0;
    } else if (mac_phim < 1 || mac_phim > 3) {
        printf("Lỗi: Mã phân loại phim không hợp lệ!\n");
        return 0;
    }

    printf("Nhập suất chiếu (1: Sáng, 2: Chiều, 3: Tối): ");
    scanf("%d", &suat_chieu);
    switch (suat_chieu) {
        case 1:
            gia_ve_goc = 70000;
            break;
        case 2:
            gia_ve_goc = 90000;
            break;
        case 3:
            gia_ve_goc = 120000;
            break;
        default:
            printf("Lỗi: Lựa chọn suất chiếu không nằm trong menu!\n");
            return 0;
    }

    printf("Nhập loại ghế (1: Thường, 2: VIP, 3: Couple): ");
    scanf("%d", &loai_ghe);
    if (loai_ghe == 1) {
        phu_thu_ghe = 0;
    } else if (loai_ghe == 2) {
        phu_thu_ghe = 15000;
    } else if (loai_ghe == 3) {
        phu_thu_ghe = 30000;
    } else {
        printf("Lỗi: Loại ghế không hợp lệ!\n");
        return 0;
    }

    printf("Có phải ngày thường không? (1: Có, 0: Không): ");
    scanf("%d", &la_ngay_thuong);

    printf("Nhập đối tượng (1: HSSV, 2: Người cao tuổi, 3: Thường): ");
    scanf("%d", &doi_tuong);

    if (la_ngay_thuong == 1) {
        if (doi_tuong == 1) {
            phan_tram_giam = 20;
            tien_giam = gia_ve_goc * 0.20;
        } else if (doi_tuong == 2 || tuoi >= 60) {
            phan_tram_giam = 30;
            tien_giam = gia_ve_goc * 0.30;
        } else {
            tien_giam = 0;
        }
    } else {
        tien_giam = 0;
    }

    tong_tien = (gia_ve_goc - tien_giam) + phu_thu_ghe;

    printf("\n--------------------------------------------------\n");
    printf("              HÓA ĐƠN THANH TOÁN VÉ PHIM              \n");
    printf("--------------------------------------------------\n");
    
    printf("Khán giả      : %d tuổi ", tuoi);
    if (mac_phim == 1) printf("(Đủ điều kiện xem phim P)\n");
    else if (mac_phim == 2) printf("(Đủ điều kiện xem phim T16)\n");
    else if (mac_phim == 3) printf("(Đủ điều kiện xem phim T18)\n");

    printf("Suất chiếu    : ");
    if (suat_chieu == 1) printf("Suất Sáng\n");
    else if (suat_chieu == 2) printf("Suất Chiều\n");
    else if (suat_chieu == 3) printf("Suất Tối / Blockbuster\n");

    printf("Loại ghế      : ");
    if (loai_ghe == 1) printf("Ghế Thường\n");
    else if (loai_ghe == 2) printf("Ghế VIP\n");
    else if (loai_ghe == 3) printf("Ghế Couple\n");

    printf("--------------------------------------------------\n");
    
    printf("Giá vé gốc    : %ld,000 VNĐ\n", gia_ve_goc / 1000);
    
    if (tien_giam > 0) {
        printf("Giảm giá (%d%%) : -%ld,000 VNĐ\n", phan_tram_giam, tien_giam / 1000);
    }
    
    if (phu_thu_ghe > 0) {
        if (loai_ghe == 2) {
            printf("Phụ thu ghế VIP : +%ld,000 VNĐ\n", phu_thu_ghe / 1000);
        } else if (loai_ghe == 3) {
            printf("Phụ thu ghế Couple : +%ld,000 VNĐ\n", phu_thu_ghe / 1000);
        }
    }

    printf("--------------------------------------------------\n");
    printf("TỔNG TIỀN THANH TOÁN: %ld,000 VNĐ\n", tong_tien / 1000);
    printf("--------------------------------------------------\n");

    return 0;
}