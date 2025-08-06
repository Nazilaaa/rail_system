#panel rail
import random
from khat_karmand import Line
from khat_karmand import LineManage
import datetime

class khat(Line):
    #bazgasht bezar
    star = 1
    khatghatar_dic = {}
    train_dict = {}
    global time_table
    time_table = {}
    star = 1
    capacity = 0
    counter = 1
    def __init__(self , name_train= "" , rail="" , start_time = None ,speed=int() , stop_duration=int() , type ="" , vagon = int(),salon = int() , numberOfkupei = None, owner= None):
        khat.name_train= name_train
        khat.rail = rail
        khat.start_time = start_time
        khat.speed = speed
        khat.stop_duration = stop_duration
        self.type = type
        self.vagon = vagon
        self.salon = salon
        khat.train_ID = random.randint(100, 1000)
        khat.counter +=1
        khat.capacity = 0
        khat.star = 1
        khat.time_table = {khat.rail : {}}
        self.owner = owner
        if type =="kupei":
            khat.capacity = int(salon) * int(vagon) * int(numberOfkupei)
        if type == "otubusi":
            khat.capacity = int(salon) * int(vagon) 
        if type =="kupei":
            if salon == "4":
                khat.star += 2
            elif salon == "6":
                khat.star += 1
            if int(numberOfkupei) <= 9 :
                khat.star +=1
            if int(vagon) <= 11 :
                khat.star +=1
        if type =="otubusi":
            if 60<=int(salon)<=73:
                khat.star += 2
            elif int(salon) > 73:
                khat.star += 1
            if int(vagon) <= 11 :
                khat.star +=1
        traiInfo = {f"{str(khat.counter)}" : {"name" : self.name_train , "id" : self.train_ID , "rail" : self.rail ,"speed" : self.speed,"stop_duration" : self.stop_duration,"quality" : khat.get_price() ,"ticket_price" : khat.get_price() , "capacity" : khat.capacity}}
        khat.train_dict.update(traiInfo)
        
    @staticmethod
    def get_capacity():
        return khat.capacity


    @staticmethod
    def get_price():
        return khat.star *100000

    @staticmethod
    def get_trainID():
        return khat.train_ID
    


    def remove_train(self , id):
        for k , i in enumerate(self.train_dict.values()):
            if id == i.get("id") :
                khat.counter-=1
                return khat.train_dict.pop(f"{k+2}")
        return False

    @classmethod
    def time_calculator(cls , stations , distance):
        time = int(stations) * int(cls.stop_duration)
        time += ((int(distance) / int(cls.speed ))* 60)
        return time
    @classmethod
    def destination_time(cls, startTime , waisted_time):
        Waisted_hour=0
        waisted_min = int(waisted_time)
        if waisted_time > 60 :
            Waisted_hour = (waisted_time//60)
            waisted_min = (waisted_time - (Waisted_hour * 60))
        total_minute = waisted_min + startTime.minute
        total_hour = startTime.hour + Waisted_hour
        if total_minute > 60 :
            total_hour +=1
            total_minute -= 60
        Waisted_day = 0

        if total_hour >24:
            Waisted_day += (total_hour // 24)
            total_hour -= (Waisted_day * 24)

        total_time = datetime.time(hour=(int(total_hour)) , minute=(int(total_minute)))
        khat.train_dict[f"{str(khat.counter)}"]["hour"] = int(total_hour)      
        khat.train_dict[f"{str(khat.counter)}"]["minute"] = int(total_minute)
        if khat.name_train not in khat.time_table[khat.rail]:
            khat.time_table[khat.rail][khat.name_train] = []
            khat.time_table[khat.rail][khat.name_train].append({"hour": int(total_hour), "minute": int(total_minute)})
        return total_time
    

    @staticmethod
    def train_time_manager(hour, minute , rail):
        counter = 0
        for i in range(khat.counter-1):
            if (khat.train_dict[f"{str(i +2)}"]["hour"] == int(hour)) and (khat.train_dict[f"{str(i +2)}"]["minute"]==minute) and khat.rail == rail:
                counter +=1
        """for train_times in khat.time_table[khat.rail].values():
            for t in train_times:
                if t["hour"] == hour and t["minute"] == minute:
                    counter+=1"""
        if counter == 1:
            return False
        if counter > 1 :
            return True
        return False