import pandas as pd

car_details={
    "car-ID":[201,202,203],
    "brand name":["BMW","marcedes","Kia"],
    "price":["80,00,000","75,00,000","25,00,000"],
    "fuel":["CNG","diesal","petrol"],
    "mileage":["33 km/kg","24.2 kmpl","26kmpl"]
}
df=pd.DataFrame(car_details)
print("\n car details dataframe \n")
print(df)

print("\n car information \n")
print(df.info())

print("\n car description \n")
print(df.describe())

#4.patient details

import pandas as pd

patient_detail={
    "patient_ID":[1,2,3],
    "name":["yug","krishna","arpi"],
    "age":[21,25,28],
    "gender":["male","female","female"],
    "disease":["COVID-19","TB","malaria"],
    "doctor name":["Dr.dave","Dr.khunt","Dr.tanna"]
}
df=pd.DataFrame(patient_detail)
print("\n patient details dataframe \n")
print(df)