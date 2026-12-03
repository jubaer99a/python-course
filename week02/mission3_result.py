
# School Result Sheet Manager 📊


print("=========== Result Sheet Manager 📊 ===========")

n = int(input("Enter Student Count: "))

if n == 0:
    print("Noting to calculate")
elif n < 0:
    print("Kindly enter a valid number of students")
else:
    students = [[] for i in range(n)]
    sum = 0
    a_plus_count = 0
    fail_count = 0
    
    for i in range(n):
        print(f"{i + 1} nth students: ")
        name = input("Name: ")
        marks = -1
        grade = ""
        
        while True:
            marks = int(input("Marks: "))
            
            if marks < 0 or marks > 100:
                print("Kindly give a valid mark (0-100)")
            else:
                break
        
        sum += marks
        
        if marks >= 80:
            grade = "A+"
            a_plus_count += 1
            
        elif marks >= 70:
            grade = "A"
        elif marks >= 60:
            grade = "A-"
        elif marks >= 50:
            grade = "B"
        elif marks >= 40:
            grade = "C"
        elif marks >= 33:
            grade = "D"
        else:
            grade = "F"
            fail_count += 1
        
        students[i] = [name, marks, grade]
    
    
    highest_index = 0
    lowest_index = 0
    highest = students[0][1]
    lowest = students[0][1]
    
    for i in range(1, n):
        if students[i][1] > highest :
              highest_index = i
              highest = students[i][1]
        if students[i][1] < lowest:
            lowest_index = i
            lowest = students[i][1]
      
    
    print("------------ Result Sheet 📄 ------------")
    print()
    print(f"{'Name':<20}{'Makrs':<15}Grade")
    for i in range(n):
        print(f"{students[i][0]:<20}{students[i][1]:<15}{students[i][2]}")   
    
    print()
    print(f"Average Marks: {(sum / n):.2f}")
    print(f"Highest Scorer: {students[highest_index][0]} ({highest})")
    print(f"Lowest Scorer: {students[lowest_index][0]} ({lowest})")
    print(f"A+: {a_plus_count}")
    print(f"Pass: {n - fail_count}")
    print(f"Fail: {fail_count}")
    print()
    print("-----------------------------------------")
    
    
    