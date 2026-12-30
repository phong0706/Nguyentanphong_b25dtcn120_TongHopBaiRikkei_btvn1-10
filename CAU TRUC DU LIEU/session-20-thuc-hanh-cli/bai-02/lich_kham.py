"""Lịch khám trong ngày của Bệnh viện Tâm Anh: list xếp theo (mã bác sĩ, giờ); tra mọi lượt khám của một bác sĩ bằng tìm kiếm nhị phân."""


def make_visits():
    """Có sẵn. Dữ liệu mẫu: list (mã bác sĩ, giờ khám, mã bệnh nhân) đã xếp theo (mã bác sĩ, giờ)."""
    return [("BS101", "08:00", "BN2001"), ("BS101", "09:30", "BN2005"), ("BS104", "08:30", "BN2002"),
            ("BS104", "10:00", "BN2006"), ("BS104", "14:00", "BN2009"), ("BS108", "07:30", "BN2003"),
            ("BS112", "08:00", "BN2004"), ("BS112", "13:30", "BN2008")]


def check_time(text):
    """Có sẵn. Giờ khám dạng HH:MM từ 07:00 đến 17:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


def check_doctor(code):
    """Mã bác sĩ dạng BS và 3 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    raise NotImplementedError


def check_patient(code):
    """Mã bệnh nhân dạng BN và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    raise NotImplementedError


def first_position(visits, doctor):
    """Vị trí đầu tiên i có visits[i][0] >= doctor (len(visits) nếu không có). Tự viết, không dùng bisect."""
    raise NotImplementedError


def after_last(visits, doctor):
    """Vị trí đầu tiên i có visits[i][0] > doctor (ngay sau lượt cuối của bác sĩ). Tự viết, không dùng bisect."""
    raise NotImplementedError


def visits_of(visits, doctor):
    """Trả (vị trí đầu, list MỚI các lượt khám của bác sĩ theo giờ); không duyệt cả list."""
    raise NotImplementedError


def add_visit(visits, doctor, time_text, patient):
    """Chèn lượt khám vào đúng chỗ theo (mã bác sĩ, giờ); trả vị trí đã chèn. Bác sĩ đã có lịch cùng giờ thì báo lỗi."""
    raise NotImplementedError
