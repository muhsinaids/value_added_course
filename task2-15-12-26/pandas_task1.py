import pandas as pd
df = pd.read_excel("student_dataset_30.xlsx")
print(df)
print(df.head(10))
print(df.tail(10))
print("\nShape of the DataFrame:\n")
print(df.shape)
print("\n null values in each column:\n")
print(df.isnull().sum())
print("\nDuplicate rows in the DataFrame:\n")
print(df.duplicated())

low_attendance = df[df['Attendance'] < 70]
print(low_attendance)

top_students = df.loc[df.groupby('Department')['Internal Exam Mark'].idxmax()]
print(top_students[['Name', 'Department', 'Internal Exam Mark']])


avg_attendance = df.groupby('Department')['Attendance'].mean()
top_department = avg_attendance.idxmax()

print("Department with highest average attendance:", top_department)
print("\nAverage attendance:", avg_attendance.max())

correlation = df['Study Hours'].corr(df['Internal Exam Mark'])
print("\nCorrelation:", correlation,"\n")

students = df[(df['Attendance'] >= 85) &(df['Internal Exam Mark'] < 60)]
print(students[['Name', 'Department', 'Attendance','Internal Exam Mark']])


backlog_students = df[df['Backlogs'] > 2]
print(backlog_students[['Name', 'Department', 'Backlogs']])

placement_percentage = (
    df.groupby('Department')['Placement Status']
      .apply(lambda x: (x == 'Placed').sum() / len(x) * 100)
      .round(2)
)

print(placement_percentage)