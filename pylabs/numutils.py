import math
import statistics

def circle_area(r):
    area = math.pi * (r**2)
    return area

def mean_variance(data):
    mean = statistics.mean(data)
    varience = statistics.variance(data)
    return mean, varience

