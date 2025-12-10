import random
class bank():
   Holder_details=[]
   def create_account(self):
        details={}
        details['holder_name']=input('enter holder name:')
        details['aadhar_no']=int(input('enter your aadhar num:'))
        details['mobile _no']=int(input('enter mobile number:'))
        details['IFSC']='IFSC6676'
        details['account_no']=random.randint(6000000000,9999999999)
        
        print('select option savings /zero')
        n1=input('enter the option:')
        if n1=='zero':
            while True:
                print('deposit 500 to open a zero account')
                n2=int(input('enter deposit amount'))
                if n2>=500:
                  details['balance']=n2
                  print('your account balance',details['balance'])
                  break
                else:
                    print('you need to deposit 500 to open a zero account')
        elif n1=='savings':
            while True:
             print('deposit 1000 to open a saving acnt')
             n3=int(input('enter the amount'))
             if n3>=1000:
                details['balance']=n3
                print('your account balance',details['balance'])
                break
            else:
                print('you need to deposit 500 to open a savings account')

        bank.Holder_details.append(details)
        print(bank.Holder_details)

   def deposit(self):
      while True:
         user_name=input('enter the holder name:')
         user_acc=int(input('enter the account number:'))
         d_amount=int(input('enter the deposit amount:'))
         found=False
         for i in bank.Holder_details:
            if i['account_no']==user_acc and i['holder_name']==user_name:
               i['balance']+=d_amount
               print('deposit successfully done')
               print('now your account balance',i['balance'])
               print(i)
               found=True
         if found:
           break
         else:
            print('deopist unsuccsessful ')
            print('enter valid details')
       
         
          
   def withdrwal(self):
      while True:
         user_name=input('enter holder name:')
         user_acc=int(input('enter account number:'))
         w_amount=int(input('enter the withdraw amount:'))
         found=False
         for j in bank.Holder_details:
            if j['holder_name']==user_name and j['account_no']==user_acc:
               if j['balance']>w_amount:
                j['balance']-=w_amount
                print('withdraw succsessfully done')
                print('your avaliable balance after withdraw',j['balance'])
                print(j)
                found=True
         if found:
            break
         else:
            print('withdraw unsuccessfull')
            print('enter valid details') 


   def user_details(self):
      f=int(input('enter the account num:'))
      for x in bank.Holder_details:
            if x['account_no']==f:
             for a,b in x.items():
               print(a,'======',b)
          

             


obj=bank()
while True:
   print('''select the option 
         1:account create
         2:deposit
         3:withdraw
         4:details
         5:exit''')
   k=input(' select the option:')
   if k=='1':
      obj.create_account()
   elif k=='2':
      obj.deposit()
   elif k=='3':
      obj.withdrwal()
   elif k=='4':
      obj.user_details()
   else:
      break