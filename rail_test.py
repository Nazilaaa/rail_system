#panel rail test
from rail import khat
import khat_karmand
from khat_karmand import Line
import datetime
from admin_panel import karmandan
from login_karmandan import currenr_user
from line_manage_m import line_manager

class GoBack(Exception):
    pass

def get_input(text):
    value=input(text).strip()
    if value.lower()== "bazgasht":
        raise GoBack
    return value
def panel_ghatar(current_user):
    

    #menu zir panel ro neshoon mide
    print("\nkodam gozineh ra entekhab mikonid?")
    print("1) khat ezafe kon\n" , "2) etelat khat ra update kon\n" ,
           "3) khat ra hazf kon\n" , "4) list khutut ra neshan bede\n" , "5) ghatar ezafeh kon\n" , 
           "6) ghatar hazf kon\n" , "7) list ghatar haro neshoon bede\n" , "8)khooruj\n")
    
    #modiriat gozine ha 
    while True:
        try :
            chosen_number = input("\nboro be(agar mikhay bargardi \"bazgasht\" benevis) : ")
            intchosen_number = int(chosen_number)
            if  0 < intchosen_number <9 :
                break
            elif  (intchosen_number in range(1,9) and isinstance(intchosen_number , int)) == False:
                raise ValueError("eshtebah meghdar vared kardid!")
        except (ValueError , NameError):
            print("eshtebah vared kardid! az gozine haye bala vared kon!")
        

    #ghatar ezafe kone
    if intchosen_number == 1:
        line_manager.add_line()
    elif intchosen_number == 2:
        line_manager.update_line()
    elif intchosen_number == 3:
        line_manager.remove_line()
    elif intchosen_number == 4:
        line_manager.show_lines()


    elif intchosen_number == 5:
        global intentekhab     
        intentekhab = 1
        while(intentekhab != 0):
            while intentekhab == 1 :
                try:
                    name_train = get_input("\nname ghatar ra vared kon : ")
                    rail = get_input("khat harekat : ")
                    speed = get_input("sorat ghatar km / h: ") 
                    stop_duration = get_input("modat zaman tavaghof dar har istgah bar hasb daghigheh : ")
                    type = get_input("ghatar \"kupei\" ya ghatar \"otubusi\": ")

                    while True:
                        danger = 1
                        try:
                            if (not name_train) or (not rail) or (not speed) or (not stop_duration) or (not type):
                                danger = 0
                                raise ValueError("\nmeghdar khali vared nakonid")
                            else:
                                break
                        except ValueError:
                            print("\nmeghdar khali vared nakonid")
                            break
                    if danger == 0:
                        break
                    while True :
                        danger = 1
                        try : 
                            start_time = datetime.time(hour=(int(get_input("saat harekat: "))) , minute=(int(get_input("daghigheh harekat: "))))
                            if (start_time.hour <=23 or start_time.hour>=0 or start_time.minute <=59 or start_time.minute>=0) :
                                break
                            else:
                                danger = 0
                                raise ValueError("\nzaman be dorosti vared nashode")
                        except ValueError:
                            print("\nzaman be dorosti vared nashode")
                            break
                    if danger == 0:
                        break
                    if (speed.isdigit() and stop_duration.isdigit()) :
                        if int(speed) >0 :
                            try:
                                if type == "kupei":
                                    vagon = get_input("tedad vagon haye ghatar (bein 9 ta 15): ")
                                    salon = get_input("har kupe 4 ya 6 takhte bashed? ")
                                    numberOfkupei = input("tedad kupei haye dakhel har vagon(bein 8 ta 11): ")
                                    while True:
                                        danger = 1
                                        try:
                                            if (not vagon) or (not salon) or (not numberOfkupei):
                                                danger = 0
                                                raise ValueError("\nmeghdar khali vared nakonid")
                                            else:
                                                break
                                        except ValueError:
                                            print("\nmeghdar khali vared nakonid")
                                            break
                                    if danger == 0:
                                        break
                                elif type == "otubusi":
                                    vagon = get_input("che tedad vagon mikhaid(bein 9 ta 15): ")
                                    salon = get_input("bein 60 ta 96 sandali dar har salon mitavanad dashte bashad! entekhab konid: ")
                                    while True:
                                        danger = 1
                                        try:
                                            if (not vagon) or (not salon):
                                                danger = 0
                                                raise ValueError("\nmeghdar khali vared nakonid")
                                            else:
                                                break
                                        except ValueError:
                                            print("\nmeghdar khali vared nakonid")
                                            break
                                    if danger == 0:
                                        break
                                if rail in line_manager.lines.keys() and salon.isdigit() and vagon.isdigit() :
                                    if ((type == "kupei" and (salon == "4" or salon == "6") and 9<=int(vagon)<=15) and (8<= int(numberOfkupei) <=11)):
                                        khat(name_train , rail , start_time ,speed , stop_duration , type ,vagon ,salon , numberOfkupei )
                                        print("\nid ghatari ke bala sabt kardi " , khat.get_trainID(), "ast")
                                        print(f"in ghatar ba zarfeiatash {khat.get_capacity()} va {khat.star} setare ast")
                                        sample_calculator = line_manager.lines[rail]
                                        print(f"har blit gheimatash {khat.get_price()} ast. be modat {khat.time_calculator(len(sample_calculator.stations) , sample_calculator.distance)} daghigheh dar rah hatid.\n zaman {khat.destination_time(start_time , khat.time_calculator(len(sample_calculator.stations) , sample_calculator.distance))} be maghsad miresid.")
                                        while True:
                                            try:
                                                sample = khat.destination_time(start_time , khat.time_calculator(len(sample_calculator.stations) , sample_calculator.distance))
                                                if (khat.train_time_manager(sample.hour, sample.minute , rail)):
                                                    print("in ghatar ba ghatari digar taghato zamani darad! dobare emtehan konid")
                                                    khat.remove_train(self=khat , id=khat.train_ID)
                                                    raise ValueError("taghato zaman")
                                                else:
                                                    break
                                            except ValueError:
                                                print("taghato zaman")
                                        break
                                    elif (type == "otubusi" and (60 <= int(salon) <97) and 8 < int(vagon)<16):
                                        khat(name_train , rail , start_time , speed , stop_duration , type ,vagon ,salon)
                                        print("\nid ghatari ke bala sabt kardi " , khat.get_trainID(), "ast")
                                        print(f"in ghatar ba zarfeiatash {khat.get_capacity()} va {khat.star} setare ast")
                                        sample_calculator = line_manager.lines[rail]
                                        print(f"har blit gheimatash {khat.get_price()} ast. be modat {khat.time_calculator(len(sample_calculator.stations) , sample_calculator.distance)} daghigheh dar rah hastid.\n zaman {khat.destination_time(start_time , khat.time_calculator(len(sample_calculator.stations) , sample_calculator.distance))} be maghsad miresid")
                                        while True:
                                            try:
                                                sample = khat.destination_time(start_time , khat.time_calculator(len(sample_calculator.stations) , sample_calculator.distance))
                                                if (khat.train_time_manager(sample.hour, sample.minute , rail)):
                                                    print("in ghatar ba ghatari digar taghato zamani darad! dobare emtehan konid")
                                                    khat.remove_train(self=khat , id=khat.train_ID)
                                                    raise ValueError("taghato zaman")
                                                else:
                                                    break
                                            except ValueError:
                                                print("taghato zaman")
                                        break
                                    else:
                                        raise TypeError("\ntype vuroody ha ghalat ast.") 
                                else:
                                    raise ValueError("\nkhat mojood nist!")
                            except ValueError:
                                print("\nkhat mojood nist!")
                            break
                    else:
                        raise TypeError("\ntype vuroody ha ghalat ast.") 
                except TypeError:
                    print("\ndobare emtehan kon!") 
                    while True:
                        try:
                            entekhab = input("baraye khoruj adad 0 va edame ezafe kardan adad 1 ra vared konid : ")
                            if entekhab == "0" or entekhab=="1":
                                intentekhab = int(entekhab)
                                break
                            else:
                                raise ValueError("1 ya 0 vared kon")
                        except ValueError:
                            print("1 ya 0 vared kon")
                
            while intentekhab == 1:
                try:
                    entekhab = input("baraye khoruj adad 0 va edame ezafe kardan adad 1 ra vared konid : ")
                    if entekhab == "0" or entekhab=="1":
                        intentekhab = int(entekhab)
                        break
                    else:
                        raise ValueError("1 ya 0 vared kon")
                except ValueError:
                    print("1 ya 0 vared kon")



    #ghatari ke gofte shode ro hazf kone va modiriat
    elif intchosen_number == 6:
        intentekhab = 1
        while(intentekhab != 0):
            while True:
                try:
                    id = input("id ghatari ke mikhay hazf koni : ")
                    evalauate = khat.remove_train(self=khat ,id = int(id))
                    train = khat.train_dict.get(str(id))
                    if not train:
                        raise ValueError("ghatari yaft nashod")
                    if train.get("owner") != currenr_user:
                        raise PermissionError("shoma mojaz be hazf in ghatar nistid")
                    if not id.isdigit():
                        raise ValueError("id mored ghabool nist")
                    elif evalauate == False :
                        raise ValueError("id yaft nashod")
                    else:
                        khat.remove_train(self=khat , id = int(id))
                        break
                except ValueError:
                    print("id yaft nashod! dobare talash kon")
                while True:
                    try:
                        entekhab = input("baraye khoruj adad 0 va baraye hazf kardan adad 1 ra vared konid : ")
                        if entekhab == "0" or entekhab=="1":
                            intentekhab = int(entekhab)
                            break
                        else:
                            raise ValueError("1 ya 0 vared kon")
                    except ValueError:
                        print("1 ya 0 vared kon")
            while True:
                    try:
                        entekhab = input("baraye khoruj adad 0 va baraye hazf kardan adad 1 ra vared konid : ")
                        if entekhab == "0" or entekhab=="1":
                            intentekhab = int(entekhab)
                            break
                        else:
                            raise ValueError("1 ya 0 vared kon")
                    except ValueError:
                        print("1 ya 0 vared kon")




    #neshoon bede list ghatar haro
    elif intchosen_number == 7 :
        if len(khat.train_dict.values()) == 0 :
            print("ghatari dar in khat vujood nadarad")
        for k , v in enumerate(khat.train_dict.values()):
            if v.get("rail") in line_manager.lines.keys():
                print (v)
    
    
    elif intchosen_number == 8:
        print("bazgasht be menu asli")
        return
    
    panel_ghatar(currenr_user)

def show_trains():
    list_trains=[]
    if len(khat.train_dict.values()) == 0 :
        print("ghatari dar in khat vujood nadarad")
    for k , v in enumerate(khat.train_dict.values()):
        if v.get("rail") in line_manager.lines.keys():
            list_trains.append(v)
    return list_trains
