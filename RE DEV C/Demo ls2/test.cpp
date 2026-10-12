#include <stdio.h>

#define MAX_SIZE 50

void printArray(int arr[], int size) {
    printf("[");
    for (int i = 0; i < size; i++) {
        printf("%d", arr[i]);
        if (i < size - 1) {
            printf(", ");
        }
    }
    printf("]\n");
}

int getInt(void) {
    int val;
    while (scanf("%d", &val) != 1) {
        int c;
        while ((c = getchar()) != '\n' && c != EOF);
        if (feof(stdin)) {
            return 0;
        }
        printf("Du lieu khong hop le! Vui long nhap lai: ");
    }
    return val;
}

int main() {
    int stock[MAX_SIZE] = {10, 25, 30, 15, 40};
    int n = 5;
    int choice;
    int value, pos, newValue, target, count;

    do {
        printf("=====================================================\n");
        printf("        CHUONG TRINH QUAN LY TON KHO MINIMART        \n");
        printf("=====================================================\n");
        printf("1. Them so luong ton kho\n");
        printf("2. Sua so luong ton kho\n");
        printf("3. Xoa so luong ton kho\n");
        printf("4. Tim kiem so luong ton kho\n");
        printf("0. Thoat chuong trinh\n");
        printf("=====================================================\n");
        printf("Vui long nhap lua chon cua ban (0 - 4): ");

        if (scanf("%d", &choice) != 1) {
            int c;
            while ((c = getchar()) != '\n' && c != EOF);
            if (feof(stdin)) {
                break;
            }
            printf("Lua chon khong hop le!\n");
            continue;
        }

        switch (choice) {
            case 1:
                if (n >= MAX_SIZE) {
                    printf("Mang da day, khong the them!\n");
                    break;
                }
                printf("Nhap gia tri can them: ");
                value = getInt();
                printf("Nhap vi tri can chen: ");
                pos = getInt();
                if (pos < 1 || pos > n + 1) {
                    printf("Vi tri chen khong hop le!\n");
                } else {
                    for (int i = n; i >= pos; i--) {
                        stock[i] = stock[i - 1];
                    }
                    stock[pos - 1] = value;
                    n++;
                    printArray(stock, n);
                }
                break;

            case 2:
                printf("Nhap vi tri can sua: ");
                pos = getInt();
                if (pos < 1 || pos > n) {
                    printf("Vi tri sua khong hop le!\n");
                    break;
                }
                printf("Nhap gia tri moi: ");
                newValue = getInt();
                if (newValue < 0) {
                    printf("So luong ton kho khong hop le!\n");
                    break;
                }
                stock[pos - 1] = newValue;
                printArray(stock, n);
                break;

            case 3:
                if (n == 0) {
                    printf("Mang rong, khong the xoa!\n");
                    break;
                }
                printf("Nhap vi tri can xoa: ");
                pos = getInt();
                if (pos < 1 || pos > n) {
                    printf("Vi tri xoa khong hop le!\n");
                } else {
                    for (int i = pos - 1; i < n - 1; i++) {
                        stock[i] = stock[i + 1];
                    }
                    n--;
                    printArray(stock, n);
                }
                break;

            case 4:
                printf("Nhap gia tri can tim: ");
                target = getInt();
                count = 0;
                for (int i = 0; i < n; i++) {
                    if (stock[i] == target) {
                        count++;
                    }
                }
                if (count == 0) {
                    printf("Khong tim thay gia tri trong mang!\n");
                } else {
                    printf("Tim thay tai vi tri:");
                    for (int i = 0; i < n; i++) {
                        if (stock[i] == target) {
                            printf(" %d", i + 1);
                        }
                    }
                    printf("\n");
                    printf("Tong so lan xuat hien: %d\n", count);
                }
                break;

            case 0:
                break;

            default:
                printf("Lua chon khong hop le!\n");
                break;
        }
    } while (choice != 0);

    return 0;
}
