#include <stdio.h>

int main() {
    int n;
    int valid_count = 0;
    int invalid_count = 0;
    long total_revenue = 0;
    long max_invoice = 0;

    printf("Nhap so luong hoa don trong ca: ");
    scanf("%d", &n);

    for (int i = 1; i <= n; i++) {
        long base_price;
        char size;
        int topping_count;
        int is_member;
        long current_total = 0;

        printf("\n--- Hoa don %d ---\n", i);
        printf("Nhap gia co so: ");
        scanf("%ld", &base_price);
        printf("Nhap size (S/M/L): ");
        scanf(" %c", &size);

        if (base_price <= 0 || (size != 'S' && size != 's' && size != 'M' && size != 'm' && size != 'L' && size != 'l')) {
            printf("Loi: Du lieu khong hop le. Bo qua don hang nay.\n");
            invalid_count++;
            continue;
        }

        printf("Nhap so luong topping: ");
        scanf("%d", &topping_count);

        if (topping_count < 0) {
            printf("Canh bao: Phat hien nghi van gian lan. Ngat he thong!\n");
            break;
        }

        printf("Hoi vien Vang (1-Co, 0-Khong): ");
        scanf("%d", &is_member);

        current_total = base_price + (topping_count * 8000);

        if (size == 'M' || size == 'm') {
            current_total += 6000;
        } else if (size == 'L' || size == 'l') {
            current_total += 10000;
        }

        if (is_member == 1) {
            current_total = current_total * 0.9;
        }

        total_revenue += current_total;
        valid_count++;

        if (current_total > max_invoice) {
            max_invoice = current_total;
        }
        
        printf("Thanh tien: %ld VND\n", current_total);
    }

    printf("\n=== TONG KET CA LAM VIEC ===\n");
    printf("Tong don hang hop le : %d\n", valid_count);
    printf("Tong don hang bi loi : %d\n", invalid_count);
    printf("Tong doanh thu thuc te: %ld VND\n", total_revenue);
    printf("Don hang lon nhat    : %ld VND\n", max_invoice);
    printf("============================\n");

    return 0;
}