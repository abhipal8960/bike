class Bikeshop:
    def __init__(self,stock):
        self.stock=stock
    def DisplayBike(self):
        print("total bike: ",self.stock)    
    def Rentforbike(self,qty):
        if qty <= 0:
            print("Enter the value greater then zero")    
        elif qty > self.stock:
            print("Enter the value less then zero")    
        else:
            self.stock=self.stock-qty    
            print("total stock: ",qty*100)
            print("total bike: ",self.stock)
while True:
    ob=Bikeshop(100)            
    uc=int(input('''
1 Display the bike stock
2 rent a bike
3 exit
    '''))
    if uc==1:
        ob.DisplayBike()
    elif uc==2:
        n=int(input("Enter the quantity: "))    
        ob.Rentforbike(n)
    else:
        break    