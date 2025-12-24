import os 
import pickle
from datetime import datetime,date
def line():
    for i in range(80):
        print("=",end="")

def additem():
    item= input('Enter the new item:')
    price=int(input('Enter the price:'))
    shelf=input('Enter the shelf number for the product:')
    rec={'Item':item,'Price':price,'Shelf':shelf}            
    f=open('Stock_Project.dat','ab') 
    pickle.dump(rec,f) 
    f.close()   
    
def display():  
    f=open('Stock_Project.dat','rb')
    print()
    print()
    print()
    print()
    line()
    print("\t\t\t\t SCHOOL CANTEEN ")
    today = date.today()
    now = datetime.now()
    d1 = today.strftime("%d/%m/%Y")
    t1 = now.strftime("%H:%M:%S")
    print("\t\t\t\t\t\t\t",d1," ",t1)
    line()
    print()
    print ("\tItem name \t\t Price \t\t Shelf number")
    line()
    print()
    while True: 
        try:
             rec=pickle.load(f) 
             print ("\t",rec['Item'],"\t\t\t",rec['Price'],"\t\t\t",rec['Shelf'])
        except EOFError:
             break
    f.close()
def search(r):
    f=open('Stock_Project.dat','rb')
    print()
    print()
    print()
    print()
    line()
    print("\t\t\t\t SCHOOL CANTEEN ")
    today = date.today()
    now = datetime.now()
    d1 = today.strftime("%d/%m/%Y")
    t1 = now.strftime("%H:%M:%S")
    print("\t\t\t\t\t\t\t",d1," ",t1)
    line()
    print()
    print ("\tItem name \t\t Price \t\t Shelf number")
    line()
    print()
    f=open('Stock_Project.dat','rb')
    flag=False 
    while True:
     try: 
      rec=pickle.load(f)     
      if rec['Item']==r:
          print ("\t",rec['Item'],"\t\t\t",rec['Price'],"\t\t\t",rec['Shelf'])    
          flag=True
     except EOFError:
      break
    if flag==False:
         print('No record found!')
         line()
    f.close() 
def delete(i):
     f=open('Stock_Project.dat','rb') 
     reclst=[] 
     while True:
      try:
       rec=pickle.load(f) 
       reclst.append(rec)
      except EOFError:
       break
     f.close()    
     f=open('Stock_Project.dat','wb') 
     for x in reclst:
      if x['Item']==i:
       continue
      pickle.dump(x,f)
     f.close()     

def modify():
     f=open('Stock_Project.dat','rb')  
     reclst=[]  
     while True: 
         try:
              rec=pickle.load(f) 
              reclst.append(rec) 
         except EOFError:
              break
     f.close() 
     for x in range(len(reclst)):
          if reclst[x]['Item']==i:
              delete(i)
              additem()

while True:
    print()
    print()
    print()
    print()
    line()
    print()
    print("\t\t\t SCHOOL CANTEEN ")
    today = date.today()
    now = datetime.now()
    d1 = today.strftime("%d/%m/%Y")
    t1 = now.strftime("%H:%M:%S")
    print()
    print("\t\t\t\t\t\t\t",d1," ",t1)
    line()
    print()
    print("\t\t\t\t\tMENU")
    print("\t\t\t\t\t****")
    print('\t\t\t1. INSERT')
    print('\t\t\t2. DISPLAY')
    print('\t\t\t3. SEARCH')
    print('\t\t\t4. UPDATE')
    print('\t\t\t5. DELETE')
    print('\t\t\t0. EXIT')
    print()
    line()
    print()
    line()
    choice=int(input('\t\t\t\t\t\t  Enter your choice:'))
    if choice==0: 
          print('Thank you for using our program.') 
          break
    elif choice==1:
          additem()
          print()
    elif choice==2:
          display()
          print()
    elif choice==3:
          r=input('Enter item name to be searched:')
          search(r)
          print()
    elif choice==4:
          i=input('Enter item name:')
          modify()
          print()
    elif choice==5:
          i=input('Enter item to be deleted:')
          delete(i)
    print('Thank you')
    print('--------')
    print() 