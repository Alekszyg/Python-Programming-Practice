import time
class laptops():
    def __init__(self,brand,sns,color,OS,
                 ram,weight,CPU,thick,Sres):
        self.brand = brand
        self.sns = sns
        self.color = color
        self.OS = OS
        self.weight = weight
        self.CPU = CPU
        self.ram = ram
        self.thick = thick
 


laptop1 = laptops("Acer",14,"blue","Windows 7","2.1kg",
                  "core i3-2310M dual-core 2.2 ghz",
                  "4GB","2cm","1366x768")
