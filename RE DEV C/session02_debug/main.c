#include <stdio.h>

int main() {
    // Khai bao cac bien dau vao
    int vehicle_type;
    double distance;
    int is_peak_or_rain;

    // Khai bao cac bien tinh toan
    double base_fare = 0.0;
    double surcharge = 0.0;
    double total_fare = 0.0;

    // 1. Nhap du lieu dau vao
    printf("=== HE THONG TINH CUOC CHUYEN XE GRABRIDE ===\n");
    printf("Nhap loai xe (1: GrabBike, 2: GrabCar): ");
    scanf("%d", &vehicle_type);

    printf("Nhap quang duong di chuyen (km): ");
    scanf("%lf", &distance);

    printf("Nhap trang thai phu phi (1: Co mua/Cao diem, 0: Binh thuong): ");
    scanf("%d", &is_peak_or_rain);

    // 2. Kiem tra va chan cac kscenario du lieu loi (Validation)
    // Loi 1: Quang duong bat thuong (<= 0 hoac > 300km)
    if (distance <= 0.0 || distance > 300.0) {
        printf("\n[LOI NGHIEMP VU] Quang duong khong hop le (Phai lon hon 0.0 km va nho hon hoac bang 300.0 km).\n");
        printf("Huy hoa don thanh toan!\n");
        return 1;
    }

    // Loi 2: Ma loai xe va Trang thai phu phi khong hop le
    if (vehicle_type != 1 && vehicle_type != 2) {
        printf("\n[LOI NGHIEMP VU] Ma loai xe khong hop le (Chi nhan gia tri 1 hoac 2).\n");
        printf("Huy hoa don thanh toan!\n");
        return 1;
    }

    if (is_peak_or_rain != 0 && is_peak_or_rain != 1) {
        printf("\n[LOI NGHIEMP VU] Trang thai phu phi khong hop le (Chi nhan gia tri 0 hoac 1).\n");
        printf("Huy hoa don thanh toan!\n");
        return 1;
    }

    // 3. Tinh cuoc phi co so (Base Fare)
    if (vehicle_type == 1) {
        // Dich vu GrabBike
        if (distance <= 2.0) {
            base_fare = 12000.0; // Cuoc toi thieu 2km dau
        } else {
            base_fare = 12000.0 + (distance - 2.0) * 4500.0;
        }
    } else if (vehicle_type == 2) {
        // Dich vu GrabCar
        if (distance <= 2.0) {
            base_fare = 25000.0; // Cuoc toi thieu 2km dau
        } else {
            base_fare = 25000.0 + (distance - 2.0) * 10000.0;
        }
    }

    // 4. Tinh phu phi bien doi (Dynamic Surcharge)
    if (is_peak_or_rain == 1) {
        surcharge = base_fare * 0.2; // Phụ phí 20% cước cơ sở
    } else {
        surcharge = 0.0;
    }

    // 5. Tinh tong cuoc phi thanh toan
    total_fare = base_fare + surcharge;

    // 6. Hien thi hoa don chi tiet
    printf("\n-----------------------------------\n");
    printf("       HOA DON CHUYEN XE GRABRIDE   \n");
    printf("-----------------------------------\n");
    printf("Loai dich vu    : %s\n", (vehicle_type == 1) ? "GrabBike" : "GrabCar");
    printf("Quang duong     : %.2f km\n", distance);
    printf("Phu phi cao diem: %s\n", (is_peak_or_rain == 1) ? "Co (1.2x)" : "Khong");
    printf("-----------------------------------\n");
    printf("Cuoc phi co so  : %.0f VND\n", base_fare);
    printf("Phu phi bien doi: %.0f VND\n", surcharge);
    printf("TONG THANH TOAN : %.0f VND\n", total_fare);
    printf("-----------------------------------\n");

    return 0;
}