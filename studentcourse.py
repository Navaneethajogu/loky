from abc  import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay (self,amount):
        pass
    
class GooglePay(Payment):
        def pay (self,amount):
            print(f"{amount} paid successfully via Google pay")
            
class PhonePe(Payment):
        def pay (self,amount):
            print(f"{amount} paid successfully via PhonePe")

class batch:
    def __init__(self, batch_name):
        self.batch_name=batch_name

class course:
    def __init__(self,course_name,course_duration,course_fee):
        self.course_name=course_name
        self.course_duration=course_duration
        self.course_fee=course_fee
        
class student:
    def __init__(self,name,mobile_num):
        self.name=name
        self.mobile_num=mobile_num
        self.paid_amount=0


print("welcome to our 1000coders institute:")

student_name= input("enter your name:")
student_mobile_num = input("enter your mobile number:")
batch_name= input("enter batch name:")

student_obj=student(student_name,student_mobile_num)
batch_obj= batch( batch_name)
course_selection_obj=input("1.python 2.java 3.javascript")

match course_selection_obj:
    case"1":
        course_selected=course("python",3,9000)
    case"2":
        course_selected=course("java",4,12000)
    case"3":
        course_selected=course("javascript",5,15000)
        
    case _:
        print("Invalid selection")
        
        #### course+payment flow###
if course_selected:
    print("\n------ COURSE DETAILS ------")
    print("Course:", course_selected.course_name)
    print("Duration:", course_selected.course_duration, "months")
    print("Fee:", course_selected.course_fee)
    
    print("\nChoose payment method:")
    print("1.GooglePay")
    print("2.PhonePe")
    payment_choice = input("Enter your Choice: ")
    amount = int(input("Enter amount to pay: "))
    paymenment_status = "Failed"
    
    if amount==course_selected.course_fee:
        print("Amount is verified")
        match payment_choice:
            case "1":
               payment_method = GooglePay()
               payment_method.pay(amount)
               paymenment_status = "Success"
            case "2":
                payment_method = PhonePe()
                payment_method.pay(amount)
                paymenment_status = "Success"
            case _:
                 print("Invalid payment method")
    else:
        print(" Amonnt is Mismatch.Please enter the correct amount")
        amount=0
    student_obj.paid_amount=amount

print("\n------ STUDENT REPORT ------")
print("Name:", student_obj.name)
print("Mobile:", student_obj.mobile_num)
print("Batch:", batch_obj.batch_name)
if course_selected:
    print("Course:", course_selected.course_name)
    print("Duration:", course_selected.course_duration, "months")
    print("Paid Amount:", student_obj.paid_amount)
else:
    print("Course not selected")