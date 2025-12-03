# or, and, not 

# or 
temp = 20 
is_raining = True 

if temp > 30 or temp < 0 or is_raining:
    print('the event was cancelled')
else: 
    print('the event will take place')
    
print('===========================')

# and 
temp = 35
is_summer = True

if temp >= 30 and is_summer:
    print('lets go to the pool 🐠')
else:
    print('lets go to the ice cream shop 🍦')

print('===========================')

# not 
temp = 0 
is_snowing = False

if temp <=0 and not is_snowing:
    print('will been snowing yet 🎿')
else: 
    print('it will not snow today')