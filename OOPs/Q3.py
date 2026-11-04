# Operator Overloding

class Time:
    def __init__(self,hr,min,sec):
        self.hr = hr
        self.min = min
        self.sec = sec

    def __add__(self,other):
        tsec = 0
        tmin = 0
        thr = 0
        tsec = (self.sec + other.sec)%60
        remaning = (self.sec + other.sec)//60
        tmin = ((self.min + other.min)%60)+remaning
        remaning = (self.min + other.min)//60
        thr = self.hr + other.hr + remaning
        return Time(thr,tmin,tsec)

        #hr = self.hr + other.hr
        #min = self.min + other.min
        #sec = self.sec + other.sec
        #return Time(hr,min,sec)

    def __str__(self):
        return f"{self.hr}:{self.min}:{self.sec}"

    
t1 =Time(1,2,33)
#print(t1)
t2 = Time(2,3,34)
#print(t2)       
print(t1 + t2)