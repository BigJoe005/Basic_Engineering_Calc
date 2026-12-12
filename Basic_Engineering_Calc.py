def ohmsLaw():
    
    def voltage():
        try:
            current = float(input("Current: "))
            resistance = float(input('Resistance: '))
            
        except ValueError:
            print('invalid')
            
        voltage = current * resistance
        print(f'Voltage: {round(voltage, 2)}')
        
    def current():
        try:
            voltage = float(input("Voltage: "))
            resistance = float(input('Resistance: '))
            
        except ValueError:
            print('invalid')
            
        current = voltage / resistance

        print(f'Current: {round(current, 2)}')
        
        
    def resistance():
        try:
            voltage = float(input('Voltage: '))
            current = float(input('Current: '))
        
        except ValueError:
            print('invalid')
            
        resistance = voltage / current
            
        print(f'Resistance: {round(resistance, 2)}')
        
        
    def ElectricPower():
        try:
            current = float(input('Current: '))
            voltage = float(input('Voltage: '))
        except ValueError:
            print('invalid')
        Electric_power = current * voltage
        
        print(f'Electric power: {round(Electric_power, 2)}')
        
    def RegArea():
        try:
            length = float(input('Length: '))
            breadth = float(input('Breadth: '))
            
        except ValueError:
            print('invalid')                       
        Area = length * breadth
        
        print(f'Area: {round(Area, 2)}')
                        
    prob = input("Problem: ").upper()
    while prob not in ('V', 'I', 'R', 'E', 'A'):
        prob = input("Problem: ").upper()
    else:
        if prob == 'V':
            
            voltage()
            
            
        elif prob == 'I':
            
            current()
            
            
        elif prob == 'R':
            
            resistance()
        
        elif prob == 'E':
            ElectricPower()
            
        elif prob == 'A':
            RegArea()        
                   
ohmsLaw()      