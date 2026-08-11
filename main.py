#Massege Welcome
print("\n\n===Welcome to time converter time calculator===\n\n")
#Input total seconds from user 
total_seconds=int(input("Please enter the total number of seconds:\n"))


#convert to hours,minutes,second
hours=total_seconds//3600
remaining_seconds=total_seconds%3600
minutes=(remaining_seconds%3600)//60
seconds=remaining_seconds%60


#Display time to hours,minutes and second
print("\n" + "=" *30)
print(f"Time breakdown:")
print(f"Hours : {hours}")
print(f"Minutes : {minutes}")
print(f"Seconds : {seconds}")
print(f"Total time is:{hours} hours and,{minutes},minutes and,{seconds} seconds")
print("=" * 30 + "\n")
