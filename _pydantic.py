from pydantic import BaseModel ,EmailStr,AnyUrl,Field ,field_validator , model_validator
from typing import List , Dict ,Optional,Annotated
#pydantic model
class Patient(BaseModel):
    name : Annotated[str,Field(max_length=50,title="name of the patient",description="Give the name of the patient in less than 50 words",examples=["divyanshu","kamta"])]
    email : EmailStr
    linkdin_url :  AnyUrl
    age : int
    weight: Annotated[float, Field(gt=0,strict=True)]
    married: Annotated[bool,Field(default=None,description="Is patient married or not ",examples=[True,False])]
    allergies:Annotated[list[str],Field(default=None,max_length=5,description="Enter the allergies of the patient")]
    contact_detail : Dict[str,str]

    @field_validator("email")
    @classmethod
    def email_checking(cls,value):
        valid_domains = ["hdfc.com","icici.com"]
        split_words = value.split("@")[-1]
        if split_words not in valid_domains:
            raise ValueError("not a valid domain")
        return value

    @field_validator("name")
    @classmethod
    def transform(cls , value):
        return value.capitalize()


    # mode before and by default it is after
    #value after type cursion "202" --> <int> pydantic is smart enough
    @field_validator("age",mode="before")
    @classmethod
    def verifing(cls , value):
        if 0<value<100:
            return value
        ValueError ("age should be between 0 and 100")

    @model_validator(mode="after")
    def checking_valid_emergency_contact(cls,model):
        if model.age>60 and "emergency" not in model.contact_detail:
            ValueError("patient age is greater than 60 it must have a emergency contact number")
        return model



#dictionary
data = {"name":"divyanshu sonare","linkdin_url":"https://www.linkedin.com/in/divyanshu-sonare-b88547396/","email":"dakshusonare@hdfc.com","age" : 70,"weight":30,"married":"True","allergies":["pollen","dust"],"contact_detail":{"email":"dakshusonare@hdfc.com","contact":"235244525","emergency":"2452525"}}


#ccreated an object
patient1 = Patient(**data)

#function that take argument of type Patient // function(name : str)
def Update_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print("updated")

Update_patient_data(patient1)