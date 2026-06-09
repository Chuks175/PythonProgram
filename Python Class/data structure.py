print(" Data Structure using List")
students = ["Mubarak", "Ibrahim", "Kuti"]
grades = [0.7, 4.2, 3.0]
print(students[1])

new_students = ["David", "Josh", "Kimberlyn"]
new_grades =[4, 3.7, 5.0]


students.extend(new_students)
print(students)

grades.append(3.6)
print(grades)

#Tracing an item's index
item = "Mubarak"
item_index = students.index(item)
print(item_index)




# append -- works with basic data type values (string, int, float, etc)
# extend -- works only with data structures

# Tuples
students_tuple = ("Mubarak", "Ibrahim", "Kuti")