#STUDENT MANAGEEMNET SYSTEM, UNIVERSITY LEVELWEISE

class Student:
    def __init__(self,name,Roll_no, GPs):
        self.name=name
        self.Roll_no=Roll_no
        self.GPs=GPs

#________________________________________________________________________            
    def GP_calculation(self):
        creadit_hrs=[4, 3, 3, 3, 2, 2]
        total_GP=sum(self.GPs)
        total_CH=sum(creadit_hrs)
        TOTAL_GPA=(total_GP/total_CH)
        return TOTAL_GPA
#_________________________________________________________        
    def get_Scolorships(self):
        GPA=self.GP_calculation()
        if (3.7<=GPA<=4.0):
            return"By behave of your result, you got Rs:20000 Scholarship"     

        elif (3.5<=GPA<=3.7):
            return"By behave of your result, you got Rs:15000 Scholarship"    

        elif (3.2<=GPA<=3.5):
            return"By behave of your result, you got Rs:8000 Scholarship"    

        elif (3.0<=GPA<=3.2):
            return"By behave of your result, you got Rs:5000 Scholarship"     

        elif (2.5<=GPA<=3.0):
            return"By behave of your result, you got Rs:2500 Scholarship"     

        elif (2.0<=GPA<=2.5):
            return"By behave of your result, you got No Scholarship"     
    
        elif (2.0 < GPA):
            return "Fail!,By behave of your result, you got  No Scholorship"    
    
        else:
            return "Invalid marks.\nTry Again!"     
#_________________________________________________________        
    def grade_selection(self):
        GPA=self.GP_calculation()
        if (3.7<=GPA<=4.0):
            return"GRADE A"     

        elif (3.5<=GPA<=3.7):
            return"GRADE -A"    

        elif (3.2<=GPA<=3.5):
            return"GRADE B+"    

        elif (3.0<=GPA<=3.2):
            return"GRADE B"     

        elif (2.5<=GPA<=3.0):
            return"GRADE C"     
    
        elif (2.0<=GPA<=2.5):
            return "D"    
    
        elif (2.0<=GPA):
            return "No GRADE"    
    
        else:
            return "Invalid marks.\nTry Again!"         
#________________________________________________________________________
    def status(self):
        if(self.GP_calculation()>= 2.0):
            return "PASS"
        else:
            return "FAIL"   
#________________________________________________________________________
    def marksheet(self):
    
        print(f"NAME :{self.name}")
        print(f"Status :{self.status()}")
        print(f"Roll NO :{self.Roll_no}")
        print(f"GPA Score :{self.GP_calculation():.2f} GPA")
        print(f"Grade :{self.grade_selection()}")
        print(f"Scholorship :{self.get_Scolorships()}")
#________________________________________________________________________
            
student1=Student("SHAYAN","TC-026",[14.8, 9, 7.4, 12, 7.4, 12])  
student1.marksheet()