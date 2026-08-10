def total_marks(Maths, English, Science, history, Computer):
    total_marks= Maths+English+Science+history+Computer
    return total_marks

def avg_marks(x):
    avg_marks= x/5
    return avg_marks

def grade(y):
    if y > 90:
        return "A+"
    elif y > 80 and y <= 90:
        return "A"
    elif y > 70 and y <= 80:
        return "B"
    elif y > 60 and y <= 70:
        return "C"
    elif y <= 60:
        return "D"


if __name__ == "__main__":
    Student_name = input("enter Student Name: ")
    Maths = int(input("enter maths marks: "))
    English = int(input("enter English marks: "))
    Science = int(input("enter Science marks: "))
    history = int(input("enter history marks: "))
    Computer = int(input("enter Computer marks: "))

    marks = total_marks(Maths, English, Science, history, Computer)
    avg = avg_marks(marks)
    grad = grade(avg)

    print("Student Name: ", Student_name)
    print("Total Marks: ", marks)
    print("Average: ", avg)
    print("Grade: ",grad)