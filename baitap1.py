# Phân tích lỗi
# Giải thích "luồng thực thi từ trên xuống dưới" của if-elif-else
# - Kiểm tra điều kiện từ trên xuống dưới
# - Khi gặp điều kiện đúng đầu tiên:
# -- Thực hiện khối lệnh đó
# -- Bỏ qua toàn bộ elif và else phía dưới
# - Nếu không có điều kiện nào đúng thì chạy else

# Chỉ ra nguyên nhân tại sao khối lệnh RED bị bỏ qua.
# Lỗi logic ở thứ tự điều kiện
# Bệnh nhân có nhịp tim là 135 đều lớn hơn điều kiện 100 và 120
# Nhưng lại đặt điều kiện > 100 trước 120 nên khối lệnh RED bị bỏ qua không chạy nữa

# Sửa lỗi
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