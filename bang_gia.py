"""Bảng giá rau củ trong ngày của Bách Hóa Xanh."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Kiểm tra giá là số nguyên trong khoảng cho phép."""
    try:
        price = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Tìm mặt hàng không phân biệt hoa thường."""
    normalized_name = name.strip().casefold()
    for index, item in enumerate(items):
        if item[0].strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối danh sách."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError("Mặt hàng đã có: " + clean_name)
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá và trả về tên, giá cũ, giá mới."""
    clean_name = name.strip()
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có mặt hàng " + clean_name)
    price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = price
    return items[index][0], old_price, price


def sort_by_price(items):
    """Selection sort trên bản chép độc lập, giá tăng dần rồi tên."""
    copied_items = [[item[0], item[1]] for item in items]
    size = len(copied_items)

    for index in range(size - 1):
        min_index = index
        for current in range(index + 1, size):
            current_key = (copied_items[current][1], copied_items[current][0].casefold())
            min_key = (copied_items[min_index][1], copied_items[min_index][0].casefold())
            if current_key < min_key:
                min_index = current
        if min_index != index:
            copied_items[index], copied_items[min_index] = copied_items[min_index], copied_items[index]

    return copied_items


def cheapest(items, k_text):
    """Trả về k mặt hàng rẻ nhất theo thứ tự tăng dần."""
    try:
        count = int(k_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    if count < 1 or count > len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    return sort_by_price(items)[:count]
