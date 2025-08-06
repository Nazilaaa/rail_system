from admin_panel import admin_panel
from login_karmandan import login_karmand
from rail_test import panel_ghatar
from start_panel import user_panel

# منوی اصلی (شروع برنامه)
def start_menu():
    while True:
        print("\n khosh amadid")
        print("1. admin")
        print("2. karmand")
        print("3. sabte nam ya vurude karbare addi")
        print("4. khuruj az barname")

        entekhab = input(" entekhab konid ")

        if entekhab == "1":
            admin_panel()
        elif entekhab == "2":
            user = login_karmand()
            if user:
                panel_ghatar(current_user=user)
        elif entekhab == "3":
            user_panel()
        elif entekhab == "4":
            print(" khodahafez")
            break
        else:
            print(" gozineye namotabar")
            
if __name__ == "__main__":
    start_menu()