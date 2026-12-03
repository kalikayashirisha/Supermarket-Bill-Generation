#for the  bill generation every time need date and time and name of user we collect from the user 
from datetime import datetime
from unicodedata import name
name =input("enter your name:")
#lists of iteams 
#for dispaly puspose use this multiline comment 
list= '''
Rice  Rs 20/kg
Sugar Rs 30/kg
salt  Rs 20/kg
Oil   Rs 80/liter
paneer Rs 110/kg
Maggi  Rs 50/kg
Boost   Rs 90/each
Colgate Rs85/each
'''
# print(list)

#first we predefine the lists#declaration
price=0
pricelist=[]
totalprice=0
finalprice=0
ilist=[]
qlist=[]
plist=[]
#rates of items
items={"Rice":20,"sugar":30,"salt":20,"oil":80,"paneer":110,"Maggi":50,"Boost":90,"colgate":85}
Option=int(input("for list of items press 1:"))
if Option==1:
    print(list)
for i in range (len(items)):
    inp1=int(input("ifyou want to buy press 1 or 2 for exist:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("enter your items:")
        quantity=int(input("enter quantity:"))
        if item in items.keys():
            price=quantity*items[item]
            pricelist.append((item,quantity,items,price))
            # print(price)
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("sorry you entered item is not available")
    else:
        print("you entered wrong number")
    
    inp=input("can I bill the items yes or no:")
    if inp=="yes":
        pass
        if finalamount!=0:
            # for i in range(len(pricelist)):
            #     print(i,ilist[i],qlist[i],plist[i])#  up to this code completed but for bill generation  next steps modify this 
            print(25*"=","Shirisha Supermarket",25*"=")
            print(28*" ","Hitech city")
            print("Name:",name,30*" ","Date:",datetime.now())
            print(95*"-")
            print("s.no",8*" ","item",8*" ","Quantity",8*" ","price")
            for i in range(len(pricelist)):
                print(i,6*" ",4*" ",ilist[i],8*" ",qlist[i],14*" ",plist[i])
            print(95*"-")
            print(50*" ","Totalamount:","Rs",totalprice)
            print("GStAmount",50*" ","RS",gst)
            print(95*"-")
            print(50*" ","finalamount:","RS",finalamount)
            print(95*"-")
            print(30*" ","Thanks for Visting")
            print(95*"-")
            
            