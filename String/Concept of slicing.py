#concept of slicing
name="Apple"
'''Apple
   .....
   .....
   .....
   .....
   .....
   01234'''
'''A   p   p l e
   .   .  .  . .
   .   .  .  . .
   .   .  .  . .
   .   .  .  . .
   .   .  .  . .
   -5 -4 -3 -2 -1'''
#In string when you are looking for some elements located in a specefic index it will
#exclude the last letter or element
name=name[0:3] 
name=name[-5:-2]
print(name)