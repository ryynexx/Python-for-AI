import numpy as np

maths = np.array([45,34,70,78,90,100,85])
science = np.array([57,65,90,67,43,87,70])
english = np.array([89,73,85,89,76,34,26])
marks = np.vstack((maths,science,english)).reshape(7,3)
print("Students marks:\n",marks)


student_average = np.mean(marks,axis= 1)
print("\nAverage Per student:\n",student_average)
subject_max = np.max(marks,axis= 0)
print("\nMaximum marks per-subject:\n",subject_max)
subject_min = np.min(marks,axis= 0)
print("\nMinimum marks per-subject:\n",subject_min)


class_average = np.mean(marks)
print("\nClass Average:\n",class_average)

high_avg = marks > class_average              # Boolean matrix
student_high_avg= np.all(high_avg, axis=1)  
print("Students with higher marks than average:\n",student_high_avg)