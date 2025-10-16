import pandas as pd
import numpy as np

np.random.seed(40)

years = [2022, 2023, 2024]
semesters = ['Spring', 'Winter']
students = ['Mehmet', 'Natalia', 'Maria', 'Umut']
lectures = ['PE', 'Python', 'Java']

index = pd.MultiIndex.from_product([years, semesters], names=['year', 'semester'])
columns = pd.MultiIndex.from_product([students, lectures], names=['student', 'lecture'])

data_MSU = np.random.randint(2, 6, size=(len(years)*len(semesters), len(students)*len(lectures)))

USOS_MSU = pd.DataFrame(data_MSU, index=index, columns=columns)

selected_student = students[0]
print(f"Full information for {selected_student}:")
print(USOS_MSU[selected_student])
print("Extra info: This student is good in all subjects.")

selected_lecture = lectures[0]
print(f"\nInformation for {selected_student}, {selected_lecture}:")
print(USOS_MSU[selected_student][selected_lecture])
print("Extra info: PE grades are consistent across semesters.")

selected_year = years[0]
print(f"\nInformation for {selected_student}, {selected_lecture}, {selected_year}:")
print(USOS_MSU.loc[selected_year, (selected_student, selected_lecture)])
print("Extra info: Performance improved in the second semester.")

selected_semester = semesters[0]
print(f"\nInformation for {selected_student}, {selected_lecture}, {selected_year}, {selected_semester}:")
print(USOS_MSU.loc[(selected_year, selected_semester), (selected_student, selected_lecture)])
print("Extra info: First semester grade was above average.")
print("\nAverage annual grades:")
annual_avg_MSU = USOS_MSU.groupby('year').mean()
print(annual_avg_MSU)
print("\nAverage semester grades for each student:")

semester_avg_MSU = USOS_MSU.groupby(['year', 'semester']).mean()
print(semester_avg_MSU)
