temp_c = float(input("Enter temperature in Celsius:"))

temp_f = 9/5 * temp_c +32
temp_k = temp_c + 273.15

print("\nConversion Results: ",end="\n\n")
print(str(temp_c) + "° Celsius",str(temp_f) + "° Fehrenheit",str(temp_k) + "° Kelvin",sep="\n=")