def get_average(marks):
  total = 0
  for number in marks:
      total = total + number
  average = total / len(marks)
  return average
file = open("grades.txt", "w")
for i in range(3):
  name = input("Enter student name: ")
  marks_text = input("Enter marks (comma-separated): ")
  split_marks = marks_text.split(",")
  marks = []
  for item in split_marks:
      number = int(item)
      marks.append(number)
  avg = get_average(marks)
  file.write(name + ": " + str(avg) + "\n")
file.close()
print("File contents:")
file = open("grades.txt", "r")
for line in file:
  print(line.strip())

'''
Working on this assignment helped me understand how using the creative process allows me to express ideas in my own way while building confidence and resilience through problem-solving.
'''
