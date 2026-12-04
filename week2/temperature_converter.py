#Exercise!
#Temperature converter!!

temperature = input("Enter the temperature: ")
if temperature.find("F"):
   fahrenheit = float(temperature[1:])
   celcius = (fahrenheit - 32) * 5 / 9
   print(f"{celcius:.2f}") 
elif temperature.find("C"):
   celcius = float(temperature[1:])
   fahrenheit = (celcius *  9 / 5) + 32
   print(f"{fahrenheit:.2f}") 
else:
    print("Invalid input.Please enter the temperature withthe correct 'C' or 'F' prefix")
