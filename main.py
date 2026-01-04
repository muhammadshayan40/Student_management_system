#STUDENT MANAGEEMNET SYSTEM

class Student:
    def __init__(self,name, marks):
        self.name=name
        self.marks=marks
#_________________________________________________________        
    def grade_selection(self):
        perc=self.percentage()
        if (91<=perc<=100):
            return"GRADE A"     

        elif (81<=perc<=90):
            return"GRADE B"    

        elif (71<=perc<=80):
            return"GRADE C"    

        elif (61<=perc<=70):
            return"GRADE D"     

        elif (51<=perc<=60):
            return"GRADE E"     
    
        elif (50 < perc):
            return "Fail"    
    
        else:
            return "Invalid marks.\nTry Again!" 
#________________________________________________________________________            
    def percentage(self):
        total=sum(self.marks)
        percentage=(total/len(self.marks))
        return percentage
#________________________________________________________________________
    def report(self):
        
        grade= self.grade_selection()
        perc= self.percentage()
        
        print(f"{self.name} secured {perc:.2f}% and got {grade}")

#________________________________________________________________________
            
s1=Student("Shayan",[97,87,90,89,77])
s1.report()      
