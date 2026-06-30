# Phần 1: Báo cáo phân tích
# 1. Input của bài toán
# Bài toán nhận các dữ liệu đầu vào thông qua Query Parameters (Tham số truy vấn trên URL):

# keyword (Kiểu dữ liệu: str, Không bắt buộc): Từ khóa dùng để tìm kiếm sản phẩm theo tên.

# max_price (Kiểu dữ liệu: float, Không bắt buộc): Mức giá tối đa để lọc các sản phẩm có giá nhỏ hơn hoặc bằng.

# 2. Output mong muốn
# Một danh sách (List) chứa các đối tượng sản phẩm (Dictionary) thỏa mãn đồng thời các điều kiện lọc được truyền vào từ Input.

# Nếu xảy ra bẫy dữ liệu (max_price < 0), Output mong muốn là một thông báo lỗi rõ ràng dạng JSON: {"detail": "max_price không được âm"}.

# 3. Đề xuất giải pháp xử lý bài toán
# Sử dụng framework FastAPI để khởi tạo endpoint GET /products.

# Khai báo hai tham số keyword và max_price trong hàm xử lý của endpoint dưới dạng Optional (mặc định bằng None) để thể hiện chúng không bắt buộc.

# Áp dụng kỹ thuật lọc dữ liệu tuần tự (từng bước) trên mảng dữ liệu gốc ban đầu để dễ dàng kết hợp nhiều điều kiện (kèm theo hàm .lower() khi so sánh chuỗi để tìm kiếm không phân biệt chữ hoa, chữ thường).

# Sử dụng cấu trúc điều kiện if ngay từ đầu hàm để bắt chặt bẫy giá âm và trả về HTTP status phù hợp hoặc cấu trúc lỗi theo yêu cầu.

# 4. Thiết kế các bước xử lý (Algorithms)
# Bước 1: Tiếp nhận request từ client, trích xuất hai tham số keyword và max_price.

# Bước 2: Kiểm tra điều kiện hợp lệ của max_price. Nếu max_price được truyền vào và giá trị < 0, lập tức trả về chuỗi báo lỗi và dừng xử lý.

# Bước 3: Gán danh sách sản phẩm kết quả (filtered_products) bằng danh sách products gốc ban đầu.

# Bước 4: Kiểm tra biến keyword. Nếu keyword có giá trị, tiến hành lọc danh sách filtered_products, chỉ giữ lại các sản phẩm mà tên của chúng (name.lower()) chứa từ khóa (keyword.lower()).

# Bước 5: Kiểm tra biến max_price. Nếu max_price có giá trị, tiến hành lọc tiếp danh sách filtered_products, chỉ giữ lại các sản phẩm có thuộc tính price <= max_price.

# Bước 6: Trả về danh sách filtered_products sau khi đã đi qua toàn bộ các bộ lọc.

from fastapi import FastAPI, Response, status
from typing import Optional

app = FastAPI()

# Danh sách sản phẩm mẫu theo đề bài
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    response: Response,
    keyword: Optional[str] = None, 
    max_price: Optional[float] = None
):
    # 1. Xử lý bẫy dữ liệu: giá tối đa không được âm
    if max_price is not None and max_price < 0:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {
            "detail": "max_price không được âm"
        }
    
    # Bắt đầu với toàn bộ danh sách sản phẩm ban đầu
    filtered_products = products
    
    # 2. Lọc theo từ khóa (keyword) - Không phân biệt chữ hoa/thường
    if keyword is not None:
        filtered_products = [
            product for product in filtered_products 
            if keyword.lower() in product["name"].lower()
        ]
        
    # 3. Lọc theo mức giá tối đa (max_price)
    if max_price is not None:
        filtered_products = [
            product for product in filtered_products 
            if product["price"] <= max_price
        ]
        
    # 4. Trả về kết quả sau cùng
    return filtered_products