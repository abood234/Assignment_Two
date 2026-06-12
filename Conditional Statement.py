Math_Score = float(input("Enter Your Math mark "))
print(Math_Score)
if Math_Score >= 50 :
    print("pass")
else : 
    print("Fail")
Science_Score = float(input("Enter Your Science mark "))
print(Science_Score)
if Science_Score >= 50 :
    print("pass")
else : 
    print("Fail") 

History_Score = float(input("Enter Your History mark "))
print(History_Score)
if History_Score >= 50 :
    print("pass")
else : 
    print("Fail") 
Geography_Score = float(input("Enter Your Geography mark "))
print(History_Score)
if Geography_Score >= 50 :
    print("pass")
else : 
    print("Fail") 
English_Score = float(input("Enter Your English mark "))
print(English_Score)
if English_Score >= 50 :
    print("pass")
else : 
    print("Fail") 
Final_Average = (Math_Score + Science_Score + History_Score + Geography_Score + English_Score)/ 5
print(f"The Final Average is {Final_Average}")
if Final_Average >= 85:
    print("Excellent")
if Final_Average >= 75:
        print("very Good")
if Final_Average >=65:
    print("Good")
if Final_Average>=50:
 print("Pass")
else:
    print("Fail")
    print("========================================================")
if(Final_Average >=85 and Math_Score >=80) or (Final_Average <85 and Math_Score >=90):
    print("Student can join the competition")
else:
    print("Student can not join the competition")   
    