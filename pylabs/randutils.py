import random
import string

def new_password(length):
   # elements = 
    password = ''.join(random.choices(string.ascii_letters+string.digits+string.punctuation, k = length))
    return password

