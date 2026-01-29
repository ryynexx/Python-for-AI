from .numutils import circle_area, mean_variance
from .randutils import new_password
from .timeutils import greeting

print("Area of Circle: ",circle_area(9))

data = [5,9,11,7,3,23,5,8]
mean,varience = mean_variance(data)
print("mean: ", mean)
print("varience: ",varience)

print("Password: ", new_password(8))\

print(greeting())

__all__ = ["circle_area","mean_variance", "new_password", "greeting"]