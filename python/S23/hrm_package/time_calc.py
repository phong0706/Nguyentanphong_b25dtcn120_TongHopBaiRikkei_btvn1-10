from datetime import datetime

def evaluate_flex_time(attendance_book):
    limit_in = datetime.strptime("10:00", "%H:%M")
    for emp in attendance_book:
        time_in_str, time_out_str = emp["times"]
        if time_in_str is not None and time_out_str is not None:
            t_in = datetime.strptime(time_in_str, "%H:%M")
            t_out = datetime.strptime(time_out_str, "%H:%M")
            if t_in > limit_in:
                print(f"{emp['id']} - Vi phạm: Đến muộn quá 90 phút.")
            else:
                duration = t_out - t_in
                if duration.total_seconds() < 9 * 3600:
                    print(f"{emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f"{emp['id']} - Hợp lệ: Hoàn thành ca làm việc.")
