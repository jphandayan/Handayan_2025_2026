speed= int (input ("What is the runner's speed in kilometers per hour?"))
def s(time):
      hour= int (time)
      s=time-hour
      round (s)
      t= s*60
      second= int (t)
      print("It will take approximately", hour ,"hours", second,"minutes to finish the track.")
distance= 42.195
time= distance/speed
s(time)

#1. The purpose of the function is to separate the hour and minutes to estimate the time in a detailed manner.
#2. Time is the global variables I have in my code, while hour is a local variable in my function.
#3. Variable scope is important so that our variables wont be messed up.
