#panel karmand - khat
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

class Line:
    def __init__(self,name,origin,destination,stations, distance, owner):
        self.name= name
        self.origin= origin
        self.destination= destination
        self.stations= stations
        self.distance = distance
        self.owner = owner

class LineManage:
    def __init__(self, current_user):
        self.lines={}
        self.current_user = current_user   

    def add_line(self):
        print("\nafzodan khate jadid. dar har marhale ba vard kardan 'bazgasht' mitavanid bargardid.")
        try:
            while True:
                name = get_input("name khat:")
                if name in self.lines:
                    print("in nam ghablan sabt shode.")
                    continue
                break

            
            origin = get_input("mabda:") 
            destination = get_input("maghsad:")
            if destination== origin:
                print("mabda va maghsad nabayad yeksan bashad.")
                return

            while True:
                stations_str= get_input("istgah ha (ba ',' joda kon):")
                stations= [s.strip() for s in stations_str.split(',') if s.strip()]
                if len(set(stations)) != len(stations):
                    print("nam istgah nabayad tekrari bashad.")
                    continue
                if origin in stations or destination in stations:
                    print("mabda va maghsad nabayad dar liste istgah ha bashad.")
                    continue
                break

            while True:
                distance_str = get_input("Fasele bein mabda va maghsad ra be kilometr vared konin")
                if not distance_str.isdigit():
                    print("lotfan faghat adad vared konin")
                    continue
                distance = int(distance_str)
                if distance <=0 :
                    print("fasele bayad bishtar az 0 bashad")
                    continue
                break

            self.lines[name] = Line(name, origin, destination, stations, distance, self.current_user)
            print(f"khate {name} ba movafaqiat sabt shod.")

        except GoBack:
            print("amaliate afzodan laghv shod.")

    def update_line(self):
        try:
            own_lines = {name: line for name, line in self.lines.items() if line.owner == self.current_user}
            if not own_lines:
                print("hich khati sabt nashode")
                return

            print("\nliste khotot shoma:")
            for name in own_lines:
                print(name)

            
            while True:
                name = get_input("name khati ke mikhahid viraiesh konid ra vared konin. ba vared kardan 'bazghat' be menu ghabl miravid.")
                if name not in own_lines:
                    print("in khat ya sabt nashode ya nemitavanid viraiesh konid.")
                    continue
                break

            line= self.lines[name]
                # namayesh etelaat ghable viraiesh
            while True:
                print("\netelaat khate entekhab shode:")
                print(f"name khat: {line.name}")
                print(f"mabda: {line.origin}")
                print(f"maghsad: {line.destination}")
                print(f"istgah haye tavaghof: {','.join(line.stations)}")
                print(f"fasele mabda ta maghsad {line.distance}")

                print("\nkodam bakhsh ra mikhahid viraiesh konid?")
                print("1) name khat")
                print("2) mabda")
                print("3) maghsad")
                print("4) istagahaye tavaghof")
                print("5) fasele mabda ta maghsad")
                print("0) bazgasht ba menu asli")

                choice = input("adade gozine ra vared konid.")
                if choice == "0":
                    print("bazgasht be menu asli.")
                    return
                if not choice.isdigit() or int(choice) not in [1, 2, 3, 4, 5]:
                    print("faghat adade 1,2,3,4,5,0 ra vared konin")
                    continue
                choice = int(choice)

                if choice== 1:
                    try:
                        while True:
                            new_name= get_input("name jadid: ").strip()
                            if not new_name:
                                print("name jadid nemitavanad khali bashad.")
                                continue
                            if new_name in self.lines:
                                print("name jadid tekrari ast")
                                continue
                            self.lines[new_name] = self.lines.pop(name)
                            self.lines[new_name].name = new_name
                            print("name jadid khat sabt shod.")
                            return
                    except GoBack:
                        continue

                elif choice == 2:
                    try:
                        while True:
                            origin = get_input("mabda jadid: ")
                            if origin == line.destination:
                                print("mabda jadid nabayad ba maghsad yeki bashad.")
                                continue
                            if origin in line.stations:
                                print("mabda jadid nabayad dar list istgah ha bashand.")
                                continue
                            line.origin = origin
                            print("mabda jadid sabt shod")
                            return
                    except GoBack:
                        continue

                elif choice ==3:
                    try:
                        while True:
                            destination = get_input("maghsade jadid:")
                            if destination == line.origin:
                                print("maghsad jadid nabayad ba mada yeki bashad.")
                                continue
                            if destination in line.stations:
                                print("maghsad jadid nabayad dar list istgah ha bashad.")
                                continue
                            line.destination = destination
                            print("maghsad jadid sabt shod.")
                            return
                    except GoBack:
                        continue

                elif choice == 4:
                    while True:
                        print("\nistgah haye feli:")
                        for idx, station in enumerate(line.stations):
                            print(f"{idx+1}. {station}")
                        print("\n1) viraiesh yek istgah khas")
                        print("2) viraiesh kol istgah")
                        print("0) bazgasht")

                        sub_choice = get_input("gozine mored nazar ra vared konin:").strip()

                        if not sub_choice.isdigit():
                            print("faghat adade gozine ro vared konin")
                            continue

                        sub_choice = int(sub_choice)
                        if sub_choice not in(0,1,2):
                            print("faghat adade 1,2,0 ra vared konin.")
                            continue
                        if sub_choice == 0:
                            print("bazgasht be menu viraiesh.")
                            break
                        elif sub_choice == 1:
                            try:
                                index_str = get_input("shomare istgahi ke mikhahid viraiesh konid ra vared konin.")
                                if not index_str.isdigit():
                                    print("faghat aded vared konin")
                                    continue

                                index = int(index_str) -1
                                if index < 0 or index >= len(line.stations):
                                    print("meghdar vared shode dorost nist")
                                    continue

                                new_name = get_input("name jadid istgah ra vared konin:")
                                if new_name in line.stations:
                                    print("in istgah ghablan sabt shode.")
                                    continue

                                if new_name == line.origin or new_name == line.destination:
                                    print("istgah nabyad mabda ya maghsad bashad.")
                                    continue

                                line.stations[index] = new_name
                                print("istgah ba movafaghiat viraiesh shod.")
                                break
                            except GoBack:
                                print("bazgasht be men istgah ha.")
                                continue

                        elif sub_choice == 2:
                            try:
                                stations_str = get_input("istgah haro ba ',' joda kon va vard kon")
                                stations = [s.strip() for s in stations_str.split(",") if s.strip()]
                                if not stations:
                                    print("hadaghal bayad yek istgah vared konin.")
                                    continue
                                if len(set(stations)) != len(stations):
                                    print("nam istgah nabayad tekrari bashad.")
                                    continue
                                if line.origin in stations or line.destination in stations:
                                    print("mabda va maghsad nabayad dar liste istgah ha bashad.")
                                    continue
                                line.stations = stations
                                print("istgah haye jadid sabt shodand.")
                                break
                            except GoBack:
                                print("bazgasht be men istgah ha.")
                                continue
        
                elif choice == 5:
                    try:
                        while True:
                            distance = get_input("fasele jadid ra be kilometr vared kon.")
                            if not distance.isdigit():
                                print("lotfan faghat adad vared konin")
                                continue
                            distance = int(distance)
                            if distance <=0 :
                                print("fasele bayad bishtar az 0 bashad")
                                continue
                            line.distance = distance
                            print("fasele ba movafaqiat viraiesh shod.")
                            return
                    except GoBack:
                        continue
        except GoBack:
            print("amaliate viraiesh laghv shod.")

    def remove_line(self):
        try:
            own_lines = {name: line for name, line in self.lines.items() if line.owner == self.current_user}
            if not own_lines:
                print("hich khati sabt nashode ast.")
                return

            print("\nliste khotot:")
            for name in own_lines:
                print(name)

            while True:
                name = get_input("name khati ke mikhahid hazf konid ra vared konid. ba vared kardan 'bazghat' be menu ghabl miravid ")
                if name not in own_lines:
                    print("khati ba in nam vojod nadarad. ya ejazeviraiesh nadrid")
                    continue
                break
            del self.lines[name]
            print("khat ba movafaghiat hazf shod.")
        except GoBack:
            print("amaliate hazf laghv shod.")

    def show_lines(self):
        if not self.lines:
            print("khati sabt nashode ast.")
            return
        print("\nliste khotot:")
        for line in self.lines.values():
            print(f"khate {line.name} | {line.origin} be {line.destination} | istgah ha: {len(line.stations)}")
            print(f"fasele mabda ta maghsad {line.distance} kilometr | tavaghof dar {','.join(line.stations)}")
            print(f"sabt shode tavasote {line.owner}")

