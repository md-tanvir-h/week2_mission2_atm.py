from datetime import datetime


print("Choose your option given on the screen?\n")

print("     i) Withdraw         ii) Deposit\n")

option = input("You have chosen : ")
t = 3
x = t
amnt_bfr_w = 50000.00           #amnt_bfr_w = Amount before withdraw
while t>=0:
    current_moment = datetime.now()
    date_today = current_moment.strftime("%d-%m-%Y")      
    time_now = current_moment.strftime("%I:%M:%S %p") 
    if option == "withdraw" or option == "Withdraw" or option == "i" or option == "1":
        card_pin = int(input("\nEnter your four digit pin code: "))
        
        if card_pin == 1234:
            print("\nEnter the amount you want to withdraw, Amount must have to be multiple of 500.\n")
            amnt_w = int(input("Your withdrawn amount is: ৳ "))     #amnt_w = Current withdrawl amount

                
            if amnt_w <= 20000.00 and amnt_w % 500 == 0 and amnt_w != 0:
                print(f"\nAre you sure, you want to withdraw ৳ {amnt_w} ?")
                print("     i) yes         ii) no\n")
                op_1 = input("Your choice : ")
                
                if op_1 == "y" or op_1 == "yes" or op_1 == "YES" or op_1 == "Yes" or op_1 == "i" or op_1 == "1":        #op_1 = user opinion 1
                    if amnt_bfr_w < amnt_w:
                        print(f"Insufficient Balance! Your current available balance is : ৳ {amnt_bfr_w}\n")
                        exit()                    
                        
                    
                    print(f"Cash rendering successfully done!। You can now collect your ৳ {amnt_w} cash from the cash chamber, Thank  you.\n")
                    print("Your Withdrawn Recipt is given below: \n")
                    print("__________________________________________________________________")
                    print("                       First Security Bank.Ltd              ")
                    print("                     Address : Chattogram Branch            ")
                    print("---------------------****************************------------------")
                    print("                        WITHDRAWL RECEIPT                   ")
                    print(f"                           ৳ {amnt_w:.2f}                      ")
                    print("----------------------------------------------------------------\n")
                    print("A/C Holder   : Moahammad Tanvir Hossain","       Date:", date_today)
                    print("Phone No     : 018 4*** ****","                  Time:", time_now)
                    print("A/C Name     : Tech Tanvir Store")
                    print("A/C No       : 8876 **** ******")
                    print("----------------------------------------------------------------\n")
                    print("Card       : DEBIT***** ***558")
                    print("Status     : LEGIT                             Sequence: #8451")
                    print("Network    : STAR#c969d66")
                    print("----------------------------------------------------------------")
                    print("                         WITHDRAW BREAKDOWN")
                    
                    amnt_1000 = amnt_w//1000                # amnt_1000 = 1000 er note no        
                    print(f"1000 x {amnt_1000}    :                                     ৳ {1000 * amnt_1000:.2f}")
                    
                    amnt_500 = (amnt_w - (amnt_1000*1000)) // 500       # amnt_500 = 500 er note no 
                    
                    print(f"500 x {amnt_500}      :                                     ৳ {500 * (amnt_500):.2f}")
                    print(f"Subcharge    :                                     ৳ {amnt_w * .005:.2f}")
                    print(f"Total Amount :                                     ৳ {amnt_w+(amnt_w * .005):.2f}")
                    print("----------------------------------------------------------------\n")
                    print(f"Availabe Balance:                                  ৳ {amnt_bfr_w - (amnt_w+(amnt_w * .005)):.2f}")
                    print("----------------------------------------------------------------")
                    print("                         *************                          ")
                    print("                          SUCCESSFULL                          ")
                    print("                         *************                          ")
                    print("                        NGFSBCODE #8451                         ")
                    print("__________________________________________________________________")
                    print("FSB ATM SERVICE                                      VERSION 2.1.5\n")
                    print("***********************THANK YOU FOR BANKING***********************\n\n")
                    
                    amnt_bfr_w = amnt_bfr_w - (amnt_w + (amnt_w * .005))
                    op_2 = input("Do you want to withdraw more? : ")        #op_2 = user opinion 2
                    amnt_w = 0


                    
                    if op_2 ==  "no" or op_2 == "NO" or op_2 == "No" or op_2 == "n" or op_2 == "N" :
                        exit()
                    else:
                        x=x-1
                        if x==0:
                            print("You have withdrawn 3 times today.No more limit of withdrawn left. Thank You.")
                            exit()
                    
                elif op_1 == "n" or op_1 == "no" or op_1 == "NO" or op_1 == "No" or op_1 == "ii" or op_1 == "2":
                    print("\nYou have selected 'NO'.\nYour withdrawl process is canceled. Please try again.\nTHANK YOU FOR BANKING")
            elif amnt_w > 20000:
                print("\nYour limit to withdraw is ৳ 20,000 at once.")
                print(f"Only {t-1} attempt left.")
                t=t-1
                if t == 1:
                    print("\nWarning! Last attempt left.")
                elif t == 0:
                    print("Your Card is stucked. Please Contact to your dedicated bank.")
                    exit()
            elif amnt_w % 500 != 0:
                print("\nYou cannot withdraw invalid amount except multiple of ৳ 500.")
            elif amnt_w == 0:
                print("\nYour withdrawl process is canceled. Please try again.")
            else:
                print("\nYou have chosen no, Please try again.")
        else:
            
                
            print(f"Pin Error! Only {t-1} attempt left.")
            t=t-1
            if t == 1:
                print("\nWarning! Last attempt left.")
            elif t == 0:
                    print("Your Card is stucked. Please Contact to your dedicated bank.")
                    exit()
                    
    elif option == "deposit" or option == "Deposit" or option == "ii" or option == "2":
        print("Deposit is now diasble.")
        exit()
    else:
        print("Invalid option chosen.")
        exit()

            
        
    
        
        


        
        
    




