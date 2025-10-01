class Kangaroo:
    def __init__(self):
        self.pouch_content=[]
    def put_in_pouch(self,string):
        if string not in self.pouch_content:
            (self.pouch_content).append(string)
        else:
            print("object already in pouch")
    def __str__(self):
        if self.pouch_content==[]:
            return "The Kangaroo's pouch is empty"
        else:
            #names 可直接被str(list)取代其实
            num=len(self.pouch_content)
            names="{0}".format(self.pouch_content[num-1])
            num-=1
            while num:
                names=str(self.pouch_content[num-1])+","+names
                num-=1
            return "The Kangaroo's pouch contains:[{0}]".format(names)
        
#Test(driver)          
lesile=Kangaroo() 
lesile.put_in_pouch("orange")  
print(str(lesile)) 
lesile.put_in_pouch("orange")  
print(str(lesile)) 
    