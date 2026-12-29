from pydantic import BaseModel

class Patient(BaseModel):
    patient_name:str
    age: int
    email: str

p=Patient(patient_name="Rizwan",age=28,email="rizwanrazik724@gmail.com")
print(p,type(p))
print(p.patient_name)

# accepting default values and none

class Student(BaseModel):
    name: str
    age:int
    dept: str
    school: str ="AES"
    backlogs: int | None = None

s=Student(name="Rizwan",age=29,dept="CS")

s1=Student(name="Rizwan",age=29,dept="CS",backlogs=2)

print(s)
print(s1)

# handling invalid data . we use the class ValidationError
# in the below example we give backlogs an invalid datatype

from pydantic import ValidationError

try:
    student1 = Student(
        name="Rizwan",
        age="29k",
        dept="CS",
        school="bhavans",
        backlogs="2"

    )
    print(student1)

except ValidationError as e:
    print(e)