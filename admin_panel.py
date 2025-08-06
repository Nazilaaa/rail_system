# admin_panel.py
from login_karmandan import add_karmand, karmandan
class GoBack(Exception):
    pass

def get_input(text):
    while True:
        value= input(text).strip()
        if not value:
            print("meghdar nemitavanad khali bashad.")
            continue
        if value.lower()== "bazgasht":
            raise GoBack   
        return value
    
admin_username = "reza"
admin_password = "tagvaie"
def admin_panel():
    def get_admin_credentials():
        try:
            while True:
                print("\n(Ebarat 'bazgasht' ra vared kon ta barmigardi)")
                username = get_input("Username admin ra vared konid: ")
                password = get_input("Password admin ra vared konid: ")

                if username != admin_username or password != admin_password:
                    print("Username ya Password eshtebah ast! Lotfan dobare vared konid.")
                else:
                    print("Vurud ba movafaghiat anjam shod.")
                    break
        except GoBack:
            print("Bazgasht be menu asli...")
            return False
        return True

# Panel Admin
    print("=== Panel Modiriyat (Admin) ===")
    if not get_admin_credentials():
        return
    while True:
        print("\n== Menu Modiriyat ==")
        print("1. Ezafe kardan Karmand")
        print("2. Hazf Karmand")
        print("3. Namayesh List Karmandan")
        print("4. Khoruj az Panel")
        try:
            
            entekhab = get_input("Yeki az gozineha ra entekhab kon:")
        except GoBack:
            print("Bazgasht be menu asli...")
            break
        if entekhab == "1":
            add_karmand()

        elif entekhab == "2":
            try:
                print("\n(Ebarat 'bazgasht' ra vared kon ta barmigardi)")
                username = get_input("Username karmandi ke mikhay hazf koni: ")

                if username in karmandan:
                    del karmandan[username]
                    print("Karmand hazf shod.")
                else:
                    print("In username vojood nadarad.")
            except GoBack:
                print("Bazgasht be menu...")

        elif entekhab == "3":
            print("\n=== List Karmandan ===")
            if len(karmandan) == 0:
                print("Hich karmandi sabt nashode.")
            else:
                for uname, info in karmandan.items():
                    print(f"- Username: {uname} | Name: {info['name']} {info['family']} | Email: {info['email']}")

        elif entekhab == "4":
            print("Khorooj az panel modiriyat...")
            break
        

        else:
            print("Gozineh namotabar ast!")