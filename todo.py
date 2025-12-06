tasks = []

def main():
    while True:
        print("\n--- TODO LIST ---")
        print("1. Thêm công việc")
        print("2. Xem danh sách")
        print("3. Đánh dấu hoàn thành")
        print("4. Thoát")
        choice = input("Chọn chức năng: ")
        if choice == '4':
            print("Kết thúc chương trình.")
            break

if __name__ == "__main__":
    main()
def add_task():
    content = input("Nhập nội dung công việc: ")
    tasks.append({"content": content, "status": "Pending"})
    print("Đã thêm công việc.")
    if choice == '1':
    add_task()