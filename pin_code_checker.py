import random
pin_computer = str(random.randint(1000,9999))
pin = input("Enter a 4-dijit PIN code : ")
if len(pin) != 4 :
   print ("please enter 4 dijit ")
else : 
   if pin_computer != pin :
      print("Failure! PIN cod did not match . \n The computer generated this PIN :" + pin_computer)
   else :
      print("Congratulations (╯ ͡❛ ͜ʖ ͡❛)╯ , matching code . \n the computer generated this PIN : " + pin_computer)
      