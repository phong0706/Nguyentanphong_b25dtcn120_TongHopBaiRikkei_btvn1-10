print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

# Bệnh nhân có nhịp tim 135 nhịp/phút (thuộc mức Nguy kịch - Đỏ).
# Nhưng hệ thống lại phân loại là Vàng (YELLOW).

# Cách fix:
# chỉ cần đảo ngược thứ tự kiểm tra, 
# đưa điều kiện lớn nhất (khắt khe nhất) lên trên cùng