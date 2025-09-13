print("welcome to online marketing")
import mysql.connector
conbj=mysql.connector.connect(host='localhost',user='root',password="jp@2007",database="project")
curobj=conbj.cursor()
print("select 1 for laptop")
print("select 2 for table")
print("select 3 for watch")
print("select 4 for washisng machine")
print("select 5 for mobile")
print("select 6 for microwave")
print("select 7 for speakers")
print("select 8 for fridge")
print("select 9 for hair dryer")
print("select 10 for T.V")
print("select 11 for exit")
def laptop():
    curobj.execute("select * from item where intem_name='laptop'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def table():
    curobj.execute("select * from item where intem_name='table'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def watch():
    curobj.execute("select * from item where intem_name='watch'")
    data=curob

    j.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def washing_machine():
    curobj.execute("select * from item where intem_name='washingmachine'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def mobile():
    curobj.execute("select * from item where intem_name='mobile'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def microwave():
    curobj.execute("select * from item where intem_name='microwave'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def speakers():
    curobj.execute("select * from item where intem_name='speakers'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def fridge():
    curobj.execute("select * from item where intem_name='fridge'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def h_d():
    curobj.execute("select * from item where intem_name='hairdryer'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
def t_v():
    curobj.execute("select * from item where intem_name='T.V'")
    data=curobj.fetchone()
    print("product=",data[0],"product id=",data[1] ,"price=",data[2],"warrenty=",data[3],"company=",data[4])
while True:
    try:
        choice=int(input("enter your choice"))
        if choice==1:
            laptop()
        elif choice==2:
            table()
        elif choice==3:
            watch()
        elif choice==4:
            washing_machine()
        elif choice==5:
            mobile()
        elif choice==6:
            microwave()
        elif choice==7:
            speakers()
        elif choice==8:
            fridge()
        elif choice==9:
            h_d()
        elif choice==10:
            t_v()
        elif choice==11:
            break
        else:
            print("incorrect selection")
    except ValueError:
        print("Please enter a number between 1 and 11.")
        continue
n=int(input("enter the no of products you are purchaising"))
for i in range(n):
    productname=input("enter the product name you have seleteced")
print("thank you for purchaising")
pro_del=[productname]
pno=int(input("enter your phone number"))
name=input("enter your name")
address=input("enter the address ")
print("thank you for ordering ",pro_del)
print("and is to be delevered at ",address)
print(name,"feel free to ask any querry about the product",pro_del)
curobj.execute("create table cust_info(name varchar(50), pno int primary key, address varchar(100))")
curobj.execute("insert into cust_info values('{}', {}, '{}')".format(name, pno, address))
conbj.close()

    





    
    
    
        

        
    
    
    
    
    
