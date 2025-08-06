class GoBack(Exception):
    pass

def get_input(text):
    while True:
        value=input(text).strip()
        if not value:
            print("meghdar nemitavanad khali bashad.")
            continue
        if value.lower()== "bazgasht":
            raise GoBack   
        return value

karmandan={}
currenr_user = None
def login_karmand():
    global currenr_user
    print("\nvorod be panel karmand")
    for _ in range(3):
        username = input("name karbari: ").strip()
        password = input("ramze oboor: ").strip()
        if username in karmandan and karmandan[username]["password"] == password:
            print(f"khosh amadid {karmandan[username]['name']}")
            currenr_user = username
            return username
        else:
            print("name karbari ya ramze oboor eshtebah ast.")
    print("bishtar az 3 bar eshtebah vared kardid. bazgasht be menu asli")
    return None

def add_karmand():
    try:
        print("\n(Ebarat 'bazgasht' ra vared kon ta barmigardi)")
        name = get_input("Name karmand: ")
        family = get_input("Famil karmand: ")
        email = get_input("Email karmand: ")
        username = get_input("Username karmand: ")
        password = get_input("Password karmand: ")

        if username in karmandan:
            print("In username ghablan sabt shode.")
        elif any(info["email"] == email for info in karmandan.values()):
            print("In email ghablan sabt shode.")
        else:
            karmandan[username] = {
                    "name": name,
                    "family": family,
                    "email": email,
                    "password": password
                }
            print("Karmand ba movafaghiat ezafe shod.")
    except GoBack:
        print("Bazgasht be menu...")