"""Phản biện hàm chia nhóm học tập do AI viết cho Vinschool: đối chiếu theo hạt giống, thu nhỏ bộ lỗi, viết bản sửa và đo."""
import random
import timeit


def make_students():
    """Có sẵn. Danh sách lớp theo thứ tự sổ điểm."""
    return ["An", "Bình", "Chi", "Dũng", "Giang", "Hà", "Khoa", "Linh"]


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def ai_groups(students, size):
    """Có sẵn. Mã do trợ lý AI viết: chia students thành các nhóm size người theo thứ tự."""
    result = []
    if size <= 0:
        return result
    while len(students) >= size:
        group = []
        for _ in range(size):
            group.append(students.pop(0))
        result.append(group)
    return result


def groups_brute(students, size):
    """Có sẵn. Bản đối chứng (đúng) cho size từ 1: xếp từng học sinh vào nhóm đang mở, đủ size người thì mở nhóm mới."""
    result = []
    for position in range(len(students)):
        if position % size == 0:
            result.append([])
        result[-1].append(students[position])
    return result


def groups(students, size):
    """Bản của bạn: list các nhóm size người theo thứ tự danh sách, nhóm cuối giữ số học sinh còn dư; danh sách rỗng trả []; size <= 0 báo ValueError("Số người mỗi nhóm phải lớn hơn 0"); không sửa students; không dùng pop(0)."""
    raise NotImplementedError


def check_case(func, brute, students, size):
    """Chạy func trên một bản sao của students: trả (sai kết quả so với brute?, đã sửa bản sao?) là hai giá trị True/False."""
    raise NotImplementedError


def random_case(rng, max_size):
    """Sinh một bộ (students, size): gọi rng.randint(0, max_size) lấy số học sinh n, students là các số 1 đến n; rồi size = rng.randint(1, max_size)."""
    raise NotImplementedError


def compare(func, brute, seed, rounds, max_size=6):
    """Tạo random.Random(seed), sinh rounds bộ, xét từng bộ bằng check_case. Trả (số bộ sai kết quả, số bộ bị sửa dữ liệu, bộ lỗi đầu tiên (students, size) hoặc None); bộ lỗi là bộ sai kết quả hoặc bị sửa dữ liệu."""
    raise NotImplementedError


def shrink(students, size, fails):
    """Thu nhỏ bộ lỗi theo hai chiều. Lặp: (a) thử bỏ từng học sinh từ trái sang phải, bỏ được (fails vẫn True) thì quay lại vị trí đầu; (b) khi không bỏ được ai, nếu size > 1 thì thử giảm size đi 1, giảm được thì quay lại (a), không thì dừng. Trả (students nhỏ nhất, size nhỏ nhất, số lần gọi fails trên các bộ thử). Không sửa students; bộ không lỗi thì báo lỗi."""
    raise NotImplementedError


def benchmark(sizes=(10000, 20000, 40000)):
    """Có sẵn. Mỗi n một dòng (n, ms bản AI, ms bản của bạn): n học sinh, nhóm 4 người."""
    rows = []
    for count in sizes:
        students = list(range(count))
        rows.append((count, min(timeit.repeat(lambda: ai_groups(list(students), 4), number=1, repeat=2)) * 1000,
                     min(timeit.repeat(lambda: groups(list(students), 4), number=1, repeat=2)) * 1000))
    return rows
