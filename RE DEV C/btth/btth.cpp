#include <stdio.h>

int main() {

    int order_id;
    int food_total;
    float distance;
    int is_vip;
    int is_peak_hour;
    char voucher_tier;

    printf("Nhap ma don hang: ");
    scanf("%d", &order_id);

    printf("Nhap tong tien mon an (VND): ");
    scanf("%d", &food_total);

    printf("Nhap khoang cach giao hang (km): ");
    scanf("%f", &distance);

    printf("Nhap trang thai VIP (1: Co, 0: Khong): ");
    scanf("%d", &is_vip);

    printf("Nhap trang thai gio cao diem (1: Co, 0: Khong): ");
    scanf("%d", &is_peak_hour);

    // Them khoang trang truoc %c de xoa ky tu \n du trong bo dem stdin
    printf("Nhap hang Voucher ('S', 'A', 'N'): ");
    scanf(" %c", &voucher_tier);

    //  Tinh toan phi van chuyen
    float base_shipping_fee = distance * 5000.0f;
    float peak_surcharge = is_peak_hour * 10000.0f;
    float total_shipping_fee = base_shipping_fee + peak_surcharge;

    //  Bieu thuc logic kiem tra Freeship:
    // ((food_total >= 120000) VA (distance <= 5.0)) HOAC (is_vip == 1)
    int is_freeship_eligible = ((food_total >= 120000 && distance <= 5.0f) || (is_vip == 1));

    // Bieu thuc logic kiem tra Don hang hop le:
    // food_total > 0 VA distance > 0.0 VA is_vip thuoc {0, 1} VA is_peak_hour thuoc {0, 1}
    int is_order_valid = (food_total > 0) && 
                         (distance > 0.0f) && 
                         (is_vip == 0 || is_vip == 1) && 
                         (is_peak_hour == 0 || is_peak_hour == 1);

    printf("\n==================================================\n");
    printf("            BAO CAO DON HANG SHOPEEFOOD           \n");
    printf("==================================================\n");
    printf("Ma don hang                 : %d\n", order_id);
    printf("Phi van chuyen co ban       : %.2f VND\n", base_shipping_fee);
    printf("Phu phi gio cao diem        : %.2f VND\n", peak_surcharge);
    printf("Tong phi van chuyen         : %.2f VND\n", total_shipping_fee);
    printf("Kiem tra Freeship (1: Co / 0: Khong): %d\n", is_freeship_eligible);
    printf("Don hang hop le   (1: Co / 0: Khong): %d\n", is_order_valid);
    printf("Hang Voucher                : %c\n", voucher_tier);
    printf("==================================================\n");

    return 0;
}