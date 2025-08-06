# کلاس Exception برای بازگشت
import rail_test
class GoBack(Exception):
    pass

# گرفتن ورودی ایمن
def safe_input(text):
    value = input(text).strip()
    if value.lower() == "bazgasht":
        raise GoBack
    while value == "":
        print("vurudie khali qabul nist")
        value = input(text).strip()
        if value.lower() == "bazgasht":
            raise GoBack
    return value

# کلاس moshtari برای کاربران عادی
class moshtari:
    def __init__(self, name_karbari, ramz, nam, email):
        self.name_karbari = name_karbari
        self.ramz = ramz
        self.nam = nam
        self.email = email
        self.wallet = 0
        self.tickets = []

    def check_credentials(self, name_karbari, ramz):
        return self.name_karbari == name_karbari and self.ramz == ramz

    def add_wallet(self, meghdar):
        self.wallet += meghdar
        print(f"kife pule shoma: {self.wallet} tuman")

    def buy_ticket(self, train):
        if train.get("capacity") <= 0:
            print("zarfiate qatar takmil ast")
            return
        if self.wallet < train.get("ticket_price"):
            print("mojudie kife pule shoma kafi nist")
            return
        self.wallet -= train.get("ticket_price")
        capacity = train.get("capacity")
        capacity -= 1
        train["capacity"] = capacity
        self.tickets.append(train)
        print(f"bilit ba movaffaqiat kharidari shod baqi mandeye kife pule shoma: {self.wallet} tuman")

# کلاس قطار
class Train:
    def __init__(self, id_qatar, name, price, capacity):
        self.id_qatar = id_qatar
        self.name = name
        self.price = price
        self.capacity = capacity

    def __str__(self):
        return f"{self.id_qatar} | {self.name} | qeymat: {self.price} | zarfiat: {self.capacity}"

# لیست قطارها
trains = [
    Train("T001", "tehran - mashad", 120000, 5),
    Train("T002", "tabriz - shiraz", 150000, 3),
    Train("T003", "esfahan - ahvaz", 90000, 10)
]

# دیکشنری کاربران عادی
moshtarian = {}

# منوی اصلی
def start_menu():
    while True:
        print("\nbe systeme hamlo naqle teyli khosh amadid")
        print("1. admin")
        print("2. karmand")
        print("3. sabte nam ya vurude karbar")
        print("4. khuruj")

        entekhab = input("entekhab konid ")

        if entekhab == "1":
            print("moshakhasate admin ra vared konid:")
        elif entekhab == "2":
            print("moshakhasate karmand ra vared konid:")
        elif entekhab == "3":
            user_panel()
        elif entekhab == "4":
            print("khodafez")
            break
        else:
            print("gozine namotabar")

# پنل کاربر
def user_panel():
    while True:
        print("\n panele karbar")
        print("1. sabte nam")
        print("2. vurud")
        print("3. bazgasht")

        choice = input("entekhab: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            break
        else:
            print("gozine namotabar")

# ثبت‌نام
def register_user():
    print("\nsabte name karbare jadid")
    print("baraye bazgasht 'bazgasht' ra vared konid")

    try:
        name_karbari = safe_input("name karbari: ")
        if name_karbari in moshtarian:
            print("name karbari qablan estefade shode")
            return

        email = safe_input("email: ")
        for karbar in moshtarian.values():
            if karbar.email == email:
                print("email qablan estefade shode")
                return

        nam = safe_input("name kamel: ")
        ramz = safe_input("ramz: ")

        karbar = moshtari(name_karbari, ramz, nam, email)
        moshtarian[name_karbari] = karbar
        print("sabte name movaffaq")

    except GoBack:
        print("bazgasht be menoye qabli")

# ورود
def login_user():
    print("\nvurude karbar: ")
    name_karbari = input("name karbari: ").strip()
    ramz = input("ramz: ").strip()

    karbar = moshtarian.get(name_karbari)
    if karbar and karbar.check_credentials(name_karbari, ramz):
        print(f"khosh amadid {karbar.nam}!")
        user_logged_in_panel(karbar)
    else:
        print("etelaat eshtebah ast")

# پنل پس از ورود
def user_logged_in_panel(karbar):
    while True:
        print(f"\npanel:{karbar.name_karbari}")
        print("1. sharzhe kife pul")
        print("2. mojudi")
        print("3. kharide bilit")
        print("4. khuruj az hesab")

        choice = input("entekhabe shoma: ")

        if choice == "1":
            try:
                amount = int(input("mablaqe sharzh: "))
                karbar.add_wallet(amount)
            except ValueError:
                print("adad:")
        elif choice == "2":
            print(f"mojudie feli {karbar.wallet} tuman")
        elif choice == "3":
            print("liste qatar haye mojud:")
            for train in rail_test.show_trains():
                print(train)

            id_qatar = input("shenaseye qatar: ")
            selected_train = next((t for t in rail_test.show_trains() if t.get("name") == id_qatar == id_qatar), None)

            if selected_train:
                karbar.buy_ticket(selected_train)
            else:
                print("qatar yaft nashod")
        elif choice == "4":
            print("khuruje movaffaq")
            break
        else:
            print("gozine namotabar")

# اجرای برنامه
if __name__ == "__main__":
    start_menu()
