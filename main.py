import numpy as np

data_type = [("name", "S15"), ("class", int), ("height", float)]
student_details = [("james", 5, 5.3), ("tracy", 6, 5.7), ("mike", 4, 4.6), ("anna", 5, 5.1), ("sophia", 6, 5.4)]

# create a structured array
student = np.array(student_details, dtype=data_type)
print("Original array:")
print(student)
print("Sorted by height;")
print(np.sort(student, order="height"))