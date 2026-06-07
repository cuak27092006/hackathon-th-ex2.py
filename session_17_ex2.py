import functools

# ================= GLOBAL =================
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000"  
]


# ================= FUNCTIONS =================

def menu():
    """Hiển thị menu"""
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")


def parse_product(product):
    """
    Tách chuỗi sản phẩm -> dict
    Có xử lý lỗi dữ liệu
    """
    try:
        parts = product.split('-')
        if len(parts) != 4:
            raise IndexError

        code, name, price, rating = parts

        # check kiểu dữ liệu
        if not price.isdigit():
            raise ValueError

        return {
            "code": code,
            "name": name,
            "price": int(price),
            "rating": float(rating)
        }

    except IndexError:
        print(f"⚠️ Bỏ qua sản phẩm {product.split('-')[0]} do sai cấu trúc dữ liệu")
    except ValueError:
        print(f"⚠️ Bỏ qua sản phẩm {product.split('-')[0]} do lỗi kiểu dữ liệu")

    return None


def display_labels():
    """
    Hiển thị tem nhãn
    dùng format_map + f-string
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {code:<10} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

    for p in product_list:
        data = parse_product(p)
        if data:
            # format giá bằng f-string trước
            data["price"] = f"{data['price']:,}"

            print(template.format_map(data))


def sort_products():
    """
    Sắp xếp:
    - rating giảm dần
    - giá tăng dần
    """
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    valid_products = []

    for p in product_list:
        data = parse_product(p)
        if data:
            valid_products.append(p)

    # sort với lambda
    valid_products.sort(
        key=lambda x: (
            -float(x.split('-')[3]),   # rating giảm
            int(x.split('-')[2])       # giá tăng
        )
    )

    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for i, p in enumerate(valid_products, 1):
        print(f"{i}. {p}")


def total_inventory():

    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for p in product_list:
        data = parse_product(p)
        if data:
            prices.append(data["price"])

    if not prices:
        print("Không có dữ liệu hợp lệ.")
        return

    total = functools.reduce(lambda acc, x: acc + x, prices)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")



while True:
    menu()
    choice = input("Chọn chức năng (1-4): ")

    match choice:
        case '1':
            display_labels()

        case '2':
            sort_products()

        case '3':
            total_inventory()

        case '4':
            print("Đóng hệ thống. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")