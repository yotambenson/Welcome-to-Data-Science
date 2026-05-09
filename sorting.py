import numpy as np

data_type = [('name', 'S15'), ('class', int), ("height", float)]

student_details = [("John", 6, 5.5), ("Jane", 7, 5.7), ("Doe", 1, 5.6), ("Smith", 3, 5.8), ("Emily", 2, 5.5)]
student =  np.array(student_details, dtype=data_type)

print("Original array:")
print(student)
print("\nSorted by height:")
print(np.sort(student, order='height'))
print("\nSorted by class:")
print(np.sort(student, order='class'))
print("\nSorted by name:")
print(np.sort(student, order='name'))