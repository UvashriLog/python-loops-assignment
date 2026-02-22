# Name: L Uvashri
# Roll Number: IITP_AIMLTN_2602723
# # Assignment: Python Loops & Automation - Subjective Question

#Task 1- Find highest and lowest
print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]

highest=temperatures[0]
lowest=temperatures[0]
for temp in temperatures:
 if temp>highest:
  highest=temp
 if temp<lowest:
  lowest=temp
print(f"Highest Temperature: {highest}°C")
print(f"Lowest Temperature: {lowest}°C")

#Task 2- count hot days
print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
count=0
for tmp in temperatures:
 if tmp<=30:
  continue
 else:
  count+=1
print(f"Hot Days (>30°C): {count}")

#Task 3-Alert system
print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
cnt=0
for day,tmps in enumerate(temperatures):
 if tmps>=30 and tmps<40:
  cnt+=1
  
 elif tmps>=40:
  break

print(f"Hot Days before alert: {cnt}")
print(f"Alert! Extreme temperature 40°C detected on Day {day} ")
