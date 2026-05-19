def calculate_average(backend,frontend,design):
    return (backend+frontend+design)/3

def get_grade(average):
    if average>=80:
        return "A"
    if average>=70:
        return "B"
    if average>=60:
        return "C"
    if average>=50:
        return "D"
    else:
        return "E"

def create_report_dict(name,backend,frontend,design):
    avg_score=calculate_average(backend,frontend,design)
    student_grade=get_grade(avg_score)

    report={
    'name':name,
    'Backend':backend,
    'Frontend':frontend,
    'Design':design,
    'Average':avg_score,
    'grade':student_grade

    }
    print(report)

name=input("Enter student name: ")
backend=int(input("Enter Backend Marks: "))
frontend=int(input("EnterFrontend Marks: "))
design=int(input("Enter Design Marks: "))

create_report_dict(name,backend,frontend,design)