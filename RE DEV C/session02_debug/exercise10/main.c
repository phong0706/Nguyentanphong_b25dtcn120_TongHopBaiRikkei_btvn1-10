int main() {

    double distance_km;
    int is_surge;


    double base_fare = 0.0;
    double total_fare = 0.0;


    printf("=== HE THONG TINH CUOC CHUYEN XE TRIPFAREENGINE ===\n");
    printf("Nhap quang duong di chuyen (km): ");
    if (scanf("%lf", &distance_km) != 1) {
        printf("\n[LOI] Du lieu nhap vao khong dung dinh dang so!\n");
        return 1;
    }

    printf("Nhap trang thai phu phi (0: Binh thuong, 1: Cao diem/Thoi tiet xau): ");
    if (scanf("%d", &is_surge) != 1) {
        printf("\n[LOI] Du lieu nhap vao khong dung dinh dang so nguyên!\n");
        return 1;
    }

    // 2. BƯỚC 1: Guard Clauses (Kiem tra va loai bo du lieu khong hop le ngay tu dau)
    if (distance_km <= 0.0) {
        printf("\n[LOI DU LIEU] Quang duong khong hop le (phai > 0.0 km).\n");
        printf("Huy tinh toan cuoc phi!\n");
        return 1;
    }

    if (is_surge != 0 && is_surge != 1) {
        printf("\n[LOI DU LIEU] Trang thai phu phi khong hop le (chi nhan 0 hoac 1).\n");
        printf("Huy tinh toan cuoc phi!\n");
        return 1;
    }

    // 3. BƯỚC 2: Tinh cuoc co ban theo quang duong (Base Fare Calculation)
    if (distance_km <= 2.0) {
        base_fare = 12000.0; // Cuoc co dinh cho <= 2km
    } else {
        base_fare = 12000.0 + (distance_km - 2.0) * 4500.0; // 12k cho 2km dau + 4.5k/km tiep theo
    }

    // 4. BƯỚC 3: Tinh phu phi va Tong tien (Step-by-Step Surge Adjustment)
    if (is_surge == 1) {
        total_fare = base_fare * 1.2; // Tang 20% khi co surge
    } else {
        total_fare = base_fare;
    }

    printf("\n-----------------------------------\n");
    printf("       HOA DON CHUYEN XE GRABRIDE   \n");
    printf("-----------------------------------\n");
    printf("Quang duong      : %.2f km\n", distance_km);
    printf("Phu phi cao diem : %s\n", (is_surge == 1) ? "Co (1.2x)" : "Khong");
    printf("-----------------------------------\n");
    printf("Cuoc phi co ban  : %.0f VND\n", base_fare);
    printf("TONG CHI PHI     : %.2f VND (Hoac %.0f VND)\n", total_fare, total_fare);
    printf("-----------------------------------\n");