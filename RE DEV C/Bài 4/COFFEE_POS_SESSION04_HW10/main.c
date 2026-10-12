#include <stdio.h>

int main() {
    int N;
    long long tong_doanh_thu = 0;

    printf("=== HIGHLANDS POS SYSTEM ===\n");
    printf("Nhap tong so giao dich trong ca (N): ");
    scanf("%d", &N);

    // Lỗi thường gặp 1: Số lượng ca không hợp lệ
    if (N <= 0) {
        printf("[Loi] So luong giao dich khong hop le. Dong he thong!\n");
        return 0;
    }

    // Duyệt qua từng giao dịch
    for (int i = 1; i <= N; i++) {
        int ma_mon, size, topping, the_gold;
        long long gia_co_ban = 0, phu_thu_size = 0, phu_thu_topping = 0, tong_tien_mon = 0;

        printf("\n--- Giao dich %d ---\n", i);
        printf("Nhap ma mon (-1: Ngat POS, 0: Huy don, 1: Phin, 2: Tra, 3: Freeze): ");
        scanf("%d", &ma_mon);

        // --- Bắt đầu Guard Clauses (Lọc dữ liệu sớm) ---

        // Tín hiệu ngắt khẩn cấp
        if (ma_mon == -1) {
            printf("[Canh bao] Tin hieu ngat khan cap POS! Chot ca ngay lap tuc.\n");
            break; 
        }

        // Tín hiệu hủy đơn
        if (ma_mon == 0) {
            printf("[Thong bao] Khach huy don tai quay. Chuyen giao dich tiep theo.\n");
            continue;
        }

        // Lỗi thường gặp 2: Mã đồ uống rác
        if (ma_mon < 1 || ma_mon > 3) {
            printf("[Loi] Ma mon khong hop le. Bo qua giao dich nay.\n");
            continue;
        }

        printf("Nhap Size (1-S, 2-M, 3-L): ");
        scanf("%d", &size);
        
        // Lỗi thường gặp 3: Size sai lệch
        if (size < 1 || size > 3) {
            printf("[Loi] Kich thuoc khong hop le. Bo qua giao dich nay.\n");
            continue;
        }

        printf("Nhap so luong Topping (0 - 5): ");
        scanf("%d", &topping);

        // Lỗi thường gặp 3: Topping sai lệch
        if (topping < 0 || topping > 5) {
            printf("[Loi] So luong topping khong hop le. Bo qua giao dich nay.\n");
            continue;
        }

        printf("The thanh vien Gold (1: Co, 0: Khong): ");
        scanf("%d", &the_gold);

        // --- Xử lý tính toán (Đã an toàn) ---

        // Bảng giá cơ bản
        switch (ma_mon) {
            case 1: gia_co_ban = 29000; break;
            case 2: gia_co_ban = 39000; break;
            case 3: gia_co_ban = 49000; break;
        }

        // Phụ thu Size
        switch (size) {
            case 1: phu_thu_size = 0; break;
            case 2: phu_thu_size = 6000; break;
            case 3: phu_thu_size = 10000; break;
        }

        // Phụ thu Topping
        phu_thu_topping = topping * 8000;

        // Tổng tiền trước giảm giá
        tong_tien_mon = gia_co_ban + phu_thu_size + phu_thu_topping;

        // Giảm giá Thẻ Gold (Lỗi thường gặp 5: Làm tròn tiền số nguyên)
        if (the_gold == 1) {
            tong_tien_mon = (tong_tien_mon * 90) / 100; 
        }

        printf("=> Thanh tien: %lld VND\n", tong_tien_mon);
        tong_doanh_thu += tong_tien_mon;
    }

    printf("\n===================================\n");
    printf("CHOT CA HOAN TAT.\n");
    printf("Tong doanh thu ca lam viec: %lld VND\n", tong_doanh_thu);
    printf("===================================\n");

    return 0;
}