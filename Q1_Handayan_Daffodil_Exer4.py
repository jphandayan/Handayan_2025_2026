print ("Enter unit of measurement (Celsius, Fahrenheit, Kelvin):")
unit=input()
if unit !="Celsius" and unit !="Kelvin" and unit !="Fahrenheit":
    print ("INVALID")
else:
   print ("Enter temperature:")
   temp= float(input())
   if unit=="Fahrenheit":
        c= (temp-32)*5/9
   else:
      if unit =="Kelvin":
        c= temp-273.15
      else:
        c= temp
   if c<0:
    print ("Too cold")
   else:
      if c<=35:
        print ("safe temperature")
      else:
        print ("Too hot")
