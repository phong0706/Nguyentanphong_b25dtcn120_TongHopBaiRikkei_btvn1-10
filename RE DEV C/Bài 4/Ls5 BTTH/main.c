#include <stdio.h>

int main() {
    int so_luong_don;
    long long tong_doanh_thu_goc = 0;
    long long tong_tien_giam_gia = 0;
    long long tong_doanh_thu_thuc_thu = 0;
    int so_don_hop_le = 0;

    scanf("%d", &so_luong_don);

    for (int i = 1; i <= so_luong_don; i++) {
        long long gia_tri_don;
        scanf("%lld", &gia_tri_don);

        // Xử lý ngoại lệ: Giá trị âm -> Ngắt hệ thống
        if (gia_tri_don < 0) {
            printf("Don %d: Loi du lieu am! Dung he thong khan cap.\n", i);
            break; // Bắt buộc dùng break để thoát vòng lặp
        }

        // Xử lý đơn hủy: Giá trị bằng 0 -> Bỏ qua
        if (gia_tri_don == 0) {
            printf("Don %d: Don hang bi huy - Bo qua\n", i);
            continue;
        }

        // Xử lý đơn hợp lệ (> 0)
        long long tien_giam = 0;
        
        // Áp dụng chiết khấu 10% cho đơn từ 100.000 VNĐ trở lên
        if (gia_tri_don >= 100000) {
            tien_giam = (gia_tri_don * 10) / 100;
            long long thanh_tien = gia_tri_don - tien_giam;
            printf("Don %d: Ap dung giam gia 10%% (%lld VND) - Thanh tien: %lld VND\n", i, tien_giam, thanh_tien);
        } else {
            printf("Don %d: Hop le - Thanh tien: %lld VND\n", i, gia_tri_don);
        }

        // Cộng dồn các chỉ số cho bảng tổng kết (chỉ chạy đến đây nếu không bị continue/break)
        so_don_hop_le++;
        tong_doanh_thu_goc += gia_tri_don;
        tong_tien_giam_gia += tien_giam;
        tong_doanh_thu_thuc_thu += (gia_tri_don - tien_giam);
    }

    printf("--- TONG KET CA BAN HANG ---\n");
    printf("So don hop le: %d\n", so_don_hop_le);
    printf("Tong doanh thu goc: %lld VND\n", tong_doanh_thu_goc);
    printf("Tong tien giam gia: %lld VND\n", tong_tien_giam_gia);
    printf("Tong doanh thu thuc thu: %lld VND\n", tong_doanh_thu_thuc_thu);

    return 0;
}