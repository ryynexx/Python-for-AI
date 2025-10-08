#will solve according to precedence rule
print("Result 1 : ", 5 + 3 * 2 ** 2) 

#in this case the brackets will solve first then the rest of the evalution will be done by precedence rule
print("Result 2 :", (5 + 3) * 2 ** 2)
print("Result 3 :",5 + (3 * 2) ** 2)

'''
In programming languages there are precedence rules for operators in this case the precedence is like this
- (**) has the highest precedence so will evaluate first
- (*) will then evaluate second 
- (+) has the lowest precedence so will evaluate last
but when we place brackets in a expression that the brackets ahve to solve first 
- so you can say that the brackets have greatest precedence
'''
