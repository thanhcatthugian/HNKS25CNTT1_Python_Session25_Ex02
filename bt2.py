class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5
    def __init__(self,email,password,plan):
        self.email = email
        self.__password = password
        self.__plan = plan
        self.profiles = []
        pass
    @property
    def password(self):
        return self.__password
    @password.setter
    def password(self,value):
        if len(value)>=6:
            self.__password = value
        else:
            raise ValueError("Mật khẩu cần chứa ít nhất 6 ký tự")
    @property
    def plan(self):
        return self.__plan
    @staticmethod
    def validate_email(email):
        if "@" and "." in email:
            return True
        else:
            return False
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành [{new_limit}]")

    def add_profile(self,profile_name):
        if len(self.profiles) == self.max_profiles:
            print("Số lượng người xem đã đầy")
        else:
            if profile_name in self.profiles:
                print("Profile đã có trong danh sách")
            else:
                self.profiles.append(profile_name)
                print(f"Đã thêm profile {profile_name} vào danh sách")
    def upgrade_plan(self,new_plan):
        if new_plan == "Basic" or new_plan == "Standard" or new_plan == "Premium":
            self.__plan = new_plan
            print("Đã cập nhật gói cước")
        else:
            print("Gói cước không hợp lệ. Chỉ chấp nhận các giá trị: 'Basic', 'Standard', 'Premium'")
    def display_info(self):
        print(f"Email: {self.email}\n"
              f"Password: {"*" * len(self.password)}\n"
              f"Gói cước hiện tại: {self.plan}\n"
              f"Danh sách các profiles: {self.profiles}"
              )
def register_account(list):
    while True:
        found = False
        new_email = input("Nhập email: ").strip()
        if new_email =="":
            print("Không để trống email")
        elif not NetflixAccount.validate_email(new_email):
            print("Email cần phải chứa ký tự @ và '.'")
        else:
            for i in list:
                if i.email == new_email:
                    found = True
                    print("Email đã tồn tại")
            if not found:
                break
    while True:
        new_password = input("Nhập mật khẩu: ").strip()
        if new_password == "":
            print("Không để trống mật khẩu")
        else:
            new_account = NetflixAccount(new_email,new_password,"Basic")
            try:
                new_account.password = new_password
                list.append(new_account)
                print("Đăng ký thành công tài khoản")
                break
            except ValueError as vle:
                print(vle)


def display_list(list):
    if len(list)==0:
        print("Chưa có tài khoản nào trong list")
    else:
        for i in list:
           i.display_info()

def add_profile(list):
    if len(list)==0:
        print("Chưa có tài khoản nào trong list")
    else:
        while True:
            found = False
            new_email = input("Nhập email: ").strip()
            if new_email =="":
                print("Không để trống email")
            elif not NetflixAccount.validate_email(new_email):
                print("Email cần phải chứa ký tự @ và '.'")
            else:
                for i in list:
                    if i.email == new_email:
                        found = True
                if not found:
                    print("Email không tồn tại")
                else:
                    break
        new_profile = input("Nhập tên profile mới: ").strip().title()
        if new_profile == "":
            print("Không để trống tên profile")
        else:
            for i in list:
                if i.email == new_email:
                    i.add_profile(new_profile)
                break
        
def upgrade_plan(list):
    if len(list)==0:
        print("Chưa có tài khoản nào trong list")
    else:
        while True:
            found = False
            new_email = input("Nhập email: ").strip()
            if new_email =="":
                print("Không để trống email")
            elif not NetflixAccount.validate_email(new_email):
                print("Email cần phải chứa ký tự @ và '.'")
            else:
                for i in list:
                    if i.email == new_email:
                        found = True
                if not found:
                    print("Email không tồn tại")
                else:
                    break
        while True:
            new_plan = input("Nhập vào gói cước mới (Basic, Standard, Premium): ").strip().title()
            if new_plan == "":
                print("Không để trống gói cước")
            else:
                for i in list:
                    if i.email == new_email:
                        i.upgrade_plan(new_plan)
                break

def update_limit():
    while True:
        try:
            new_quantity = int(input("Nhập vào giới hạn profile mới cho hệ thống: "))
        except ValueError:
            print("Chỉ nhập số nguyên dương cho giới hạn profile")
        else:
            if new_quantity <=0:
                print("Chỉ nhập số nguyên dương cho giới hạn profile")
            else:
                NetflixAccount.update_max_profiles(new_quantity)
                break
current_account = []

while True:
    try:
        decision = int(input("""===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
Chọn chức năng (1-6): """))
    except ValueError:
        print("Lựa chọn không hợp lệ, chỉ chọn 1 - 6")
    else:
        match decision:
            case 1:
                register_account(current_account)
            case 2:
                display_list(current_account)
            case 3:
                add_profile(current_account)
            case 4:
                upgrade_plan(current_account)
            case 5:
                update_limit()
            case 6:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, chỉ chọn 1 - 6")


'''
Cách giải quyết các bẫy dữ liệu:
Bẫy 1 — Email sai định dạng Khi đăng ký, nếu validate_email trả về False, hệ thống phải từ chối và báo: "Email không hợp lệ, vui lòng chứa ký tự '@' và '.'".
    sử dụng in để kiểm tra dữ liệu được đưa vào biến nhập liệu có chứa ký tự @ và . hay không nếu không thì thông báo lỗi 
Bẫy 2 — Lỗi bảo mật mật khẩu Trong @password.setter, nếu người dùng nhập mật khẩu ngắn hơn 6 ký tự, phải raise ValueError("Password is too short"). Menu phải dùng except ValueError as e để bắt và in lỗi này ra màn hình mà không làm sập chương trình.
    sử dụng len cho biến lưu trữ giá trị của password, nêu độ dài trả về nhỏ hơn 6 thì báo lỗi 
Bẫy 3 — Vượt quá giới hạn Profile Tại hàm add_profile(), nếu len(self.profiles) >= NetflixAccount.max_profiles, in ra thông báo "Đã đạt giới hạn số lượng Profile trên tài khoản này".
    sử dụng len cho list profile để xem đang chứa báo nhiêu dữ liệu nếu đã đủ dữ liệu thông báo lỗi cho người dùng 
Bẫy 4 — Thao tác khi chưa đăng nhập Nếu người dùng chọn Chức năng 2, 3, 4 mà current_account is None, hiển thị cảnh báo: "Vui lòng đăng ký tài khoản trước (Chức năng 1)".
    sử dụng len để biết được độ dài của list hiện tại, nếu bằng 0 thì tức là đang rỗng
'''
