# 1. Phân tích Input / Output:
# - Input: Người dùng nhập vào một chuỗi từ bàn phím (String). Hệ thống cần thực hiện ép kiểu chuỗi này sang dạng số nguyên (int) để xử lý logic toán học.
# - Output: 
#   + Nếu nhập số <= 0 (số âm hoặc số 0): In thông báo lỗi chi tiết và giữ người dùng lại trong vòng lặp để bắt nhập lại.
#   + Nếu nhập số > 0: Thoát khỏi vòng lặp, in thông báo "[THÀNH CÔNG] Đã ghi nhận yêu cầu..." và kết thúc chương trình.

# 2. Đề xuất và so sánh hai giải pháp tạo vòng lặp kiểm tra (Validation Loop):

# - Giải pháp 1: Sử dụng vòng lặp vô hạn kết hợp lệnh ngắt (While True với break)
#   + Cơ chế: Vòng lặp chạy liên tục không điều kiện trước. Bên trong thân vòng lặp, hệ thống nhận dữ liệu và kiểm tra bằng "if". Nếu dữ liệu đúng chuẩn (> 0), câu lệnh "break" sẽ được kích hoạt để bẻ gãy vòng lặp và đi tiếp.
#   + Độ ngắn gọn của code: Rất ngắn gọn, cấu trúc gom gọn toàn bộ logic nhập và kiểm tra vào chung một khối.
#   + Mức độ dễ hiểu đối với người đọc: Trung bình khá. Cần người đọc hiểu rõ cơ chế ngắt quãng của từ khóa "break" để nhận diện điểm dừng của chương trình.

# - Giải pháp 2: Khởi tạo biến điều kiện trước khi lặp (While với biến cờ / biến điều kiện)
#   + Cơ chế: Khởi tạo một biến số lượng nhân viên bằng một giá trị mặc định không hợp lệ (ví dụ: gán bằng 0) hoặc dùng một biến cờ boolean (ví dụ: isValid = False). Vòng lặp đặt điều kiện chạy "while num <= 0:". Khi người dùng nhập số đúng (> 0), điều kiện của while không còn thỏa mãn nữa, vòng lặp tự động kết thúc ở lần kiểm tra tiếp theo.
#   + Độ ngắn gọn của code: Dài hơn một chút vì phải viết dòng nhập liệu hoặc dòng gán biến trước khi vào vòng lặp, sau đó lặp lại dòng nhập liệu trong thân vòng lặp.
#   + Mức độ dễ hiểu đối với người đọc: Rất dễ hiểu. Đọc vào là thấy ngay điều kiện duy trì vòng lặp hiển thị tường minh ngay sau từ khóa "while", rất gần với tư duy ngôn ngữ tự nhiên ("Chừng nào số lượng còn <= 0 thì còn bắt nhập lại").

# * Chốt lựa chọn: Chọn Giải pháp 1 (While True kết hợp break).
# * Lý do: Trong Python, cấu trúc "while True" kết hợp "break" là giải pháp chuẩn mực (idiomatic) và tối ưu nhất cho bài toán Validation Loop. Nó tránh được việc phải viết lặp lại (duplicate) đoạn code input/ép kiểu hai lần (một lần trước vòng lặp và một lần trong vòng lặp) như Giải pháp 2, giúp mã nguồn sạch sẽ, phẳng và dễ bảo trì hơn.
 

# code

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
# Sử dụng vòng lặp vô hạn (Giải pháp 1) để ép người dùng nhập đúng dữ liệu
while True:
    raw_quantity = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    
    # Tiền kiểm tra để tránh lỗi crash hệ thống khi người dùng nhập chữ thay vì nhập số
    if not (raw_quantity.isdigit() or (raw_quantity.startswith('-') and raw_quantity[1:].isdigit())):
        print("[LỖI] Định dạng không hợp lệ! Vui lòng nhập một số nguyên.\n")
        continue

    # Ép kiểu chuỗi sang số nguyên sau khi đã đảm bảo định dạng an toàn
    employee_quantity = int(raw_quantity)
    
    # XỬ LÝ EDGE CASES: Kiểm tra bẫy dữ liệu số âm và số 0
    if employee_quantity <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
        # Không dùng lệnh break, vòng lặp tự động quay về đầu để bắt nhập lại
    else:
        # Dữ liệu hoàn toàn hợp lệ (> 0), in thông báo thành công
        print("[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {} nhân sự mới!".format(employee_quantity))
        break # Bẻ gãy vòng lặp và thoát chương trình

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")