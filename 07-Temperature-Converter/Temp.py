def temp():
    Temperature = float(input("Enter Temperature: "))
    Unit = str(input("In °C or °F or K: ")).upper()
    Conversion = str(input("To °C or °F or K: ")).upper()
    if (Unit == 'C' or Unit == '°C') and (Conversion == 'F' or Conversion == '°F'):
        #print('Temperature in Fahrenheit =',round(Temperature * 1.8 + 32,2),'°F')
        print(f'Temperature in Fahrenheit = {round(Temperature * 1.8 + 32,2)} °F')
    elif (Unit == 'C' or Unit == '°C') and (Conversion == 'K'):     
        print(f'Temperature in Kelvin = {round(Temperature + 273.15,2)} K')
    elif (Unit == 'F' or Unit == '°F') and (Conversion == 'C' or Conversion == '°C'):
        #print('Temperature in Celsius =',round((Temperature - 32) / 1.8,2),'°C')
        print(f'Temperature in Celsius = {round((Temperature - 32) / 1.8,2)} °C')
    elif (Unit == 'F' or Unit == '°F') and (Conversion == 'K'):
        print(f'Temperature in Kelvin = {round((Temperature + 459.67) * 5/9,2)} K')    
    elif (Unit == 'K') and (Conversion == 'C' or Conversion == '°C'):
          print(f'Temperature in Celcius = {round(Temperature - 273.15,2)} °C')
    elif (Unit == 'K') and (Conversion == 'F' or Conversion == '°F'):
        print(f'Temperature in Fahrenheit = {round(Temperature * 1.8 - 459.67,2)} °F')   
    elif (Unit == 'C' or Unit == '°C') and (Conversion == 'C' or Conversion == '°C'):
        print(f'Temperature is {Temperature} °C') 
    elif (Unit == 'F' or Unit == '°F') and (Conversion == 'F' or Conversion == '°F'):
        print(f'Temperature is {Temperature} °F')
    elif (Unit == 'K') and (Conversion == 'K'):
        print(f'Temperature is {Temperature} K')                    
    else:
        print('Please enter the following units') 
temp()   
yn = ""     
while yn != "No" and yn != "N":
    print("-----------------------------")
    yn = str(input("Want to continue? : ")).title()
    print("-----------------------------")
    if yn == "Yes" or yn == "Y":
        temp()
    elif yn == "No" or yn == "N":   
        print("Exit-") 
    else:
        print("Please enter Yes or No")    
       
    
    
