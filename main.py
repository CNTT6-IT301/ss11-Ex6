"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def view_board(board):
    """Chức năng 1: in từng đơn và số đơn đang hiện."""
    for code, name in board.orders:
        print(f"{code} | {name}")
    print(f"Đang hiện {len(board.orders)}/{board.orders.maxlen} đơn")


def add_new_order(board):
    """Chức năng 2: nhập món, thêm đơn; có đơn bị đẩy ra thì báo."""
    text = input("Món: ")
    try:
        new_order, pushed_out = add_order(board, text)
        print(f"Đã thêm {new_order[0]}: {new_order[1]}.")
        if pushed_out is not None:
            print(f"{pushed_out[0]} rời màn hình.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def finish_order(board):
    """Chức năng 3: nhập mã đơn bếp đã làm xong và bỏ đơn đó."""
    text = input("Mã đơn: ")
    try:
        order = finish(board, text)
        print(f"Đã xong {order[0]}: {order[1]}.")
    except ValueError as error:
        print("Lỗi: " + str(error))


def run_benchmark():
    """Chức năng 4: đo ba cách với từng N trong SIZES rồi in bảng."""
    rows = bench_window(SIZES)
    print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
    for n, ms_del, ms_slice, ms_deque in rows:
        print(f"{n} | {ms_del:.1f} | {ms_slice:.1f} | {ms_deque:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()
    running = True
    while running:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_board(board)
        elif choice == "2":
            add_new_order(board)
        elif choice == "3":
            finish_order(board)
        elif choice == "4":
            run_benchmark()
        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            running = False
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
