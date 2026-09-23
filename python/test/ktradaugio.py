def show_inventory(inventory_list):
    print('=== DANH SÁCH HÀNG TỒN KHO ===')
    for i in inventory_list:
        if not inventory_list:
            print('Không có hàng hóa nào trong kho !')
            return
        print(f'ID: {i["id"]:>5} | Tên: {i["name"]:>15} | Số lượng: {i["count"]:>5}')

def add_item(inventory_list):
    print('=== NHẬP HÀNG HÓA MỚI ===')
    new_item = {}
    new_item['id'] = input('Nhập ID hàng hóa: ')
    new_item['name'] = input('Nhập tên hàng hóa: ')
    new_item['count'] = int(input('Nhập số lượng hàng hóa: '))
    inventory_list.append(new_item)
    print('Thêm hàng hóa thành công !')
    
def update_quantity(inventory_list):
    print('=== CẬP NHẬT SỐ LƯỢNG TỒN KHO ===')
    id = input('Nhập ID hàng hóa cần cập nhật: ')
    for i in inventory_list:
        if i['id'] == id:
            new_count = int(input('Nhập số lượng mới: '))
            i['count'] = new_count
            print('Cập nhật thành công !')
            return
    print('ID không tồn tại !')


def main():
    inventory_list = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'count': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'count':120}
    ]

    while True:
        print('==== QUẢN LÝ KHO HÀNG ====')
        print('1. Xem danh sách hàng tồn kho')
        print('2. Nhập thêm hàng hóa mới')
        print('3. Cập nhật số lượng hàng hóa theo ID')
        print('4. Thoát chương trình')
        print('============================')
        try:
           choice = int(input('Vui lòng chọn một tùy chọn (1-4): '))
        except ValueError:
            print('Lựa chọn không hợp lệ. Vui lòng nhập số !!')
            continue
        
        match choice:
            case 1:
                show_inventory(inventory_list)
            case 2:
                add_item(inventory_list)
            case 3:
                update_quantity(inventory_list)
            case 4:
                print('Thoát chương trình thành công !')
                break
            case _:
                print('Lựa chọn không hợp lệ !')
main()