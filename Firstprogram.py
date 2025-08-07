# num=int(input("enter a number:"))
# rem=num%2
# if(rem==0):
#     print("even")
# else:
#     print("odd")
# num=int(input("enter a number:"))
# rem=num%7
# if(rem==0):
#     print("multiple of seven")
# else:
#     print("not a multiple of 7")
# i=1
# while i <= 100:
#     print("gaurav deepanshi",i)
#     i+=1
# i=1
# while i<=5:
#      print("gaurav shivi",i)
#      i+=1
# num=1
# while num<=100:
#     print(num)
#     num+=1
# i=1
# while i<=10:
#     print(i*i)
#     i+=1
# tuple=(1,2,3,4,6,7,3)
# x=3
# i=0
# while i<len(tuple):
#     if(tuple[i]==x):
#         print("found at",i)
#     else:
#         print("searching...")
#     i+=1
# tuple=(1,2,3,4,6,7,3)
# x=3
# for x in tuple:
#     print("found")
# list=[1,4,9,16,25,36,49,64,81,100]
# for el in list:
#     print(el)
# list=[1,4,9,16,25,36,49,64,81,100]
# for x in list:
#     if(x==36):
#         print("found")
#     else:
#         print("searching...")
# for i in range(101):
#     print(i)
# for i in range(100,0,-1):
#     print(i)
# n=int(input("enter a number:"))
# for i in range(1,11):
#     print(n*i)
# n=5
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)
# fact=1
# i=1
# while i<=6:
#     fact*=i
#     i+=1
# print(fact)
# def check(n):
#     rem=n%2
#     if (rem==0):
#         print("EVEN")
#     else:
#         print("ODD")
# check(76)
# x=("my name is deepanshi ")
# print(x)
# print(x.endswith("gaurav"))
# print(x.find("python"))
# l = [5,8,6,7,8,8,9,7,7,9,5,7,6,9,3,6,8,8,8,8,8,8,6,5,6,6,3,4,8,8,4,8,8,7,7,8,8,6,7,5,9,8,3,9,7,8,9,9,7,8,3,7,6,7,7,8,5,2,8,7,8,8,7,9,10,8,8,7,8,8,5,5,6,7,6,6]
# avg = sum(l)/len(l)
# print(avg)  
import pandas as pd
import matplotlib.pyplot as plt

# Load the Excel file (assuming the file is named 'temperature_data.xlsx')
df = pd.read_excel('temperature data.xlsx', engine='openpyxl')

# Display the first few rows of the dataset to inspect the structure
print(df.head())

# Ensure the 'Date' column is in datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Set the 'Date' column as the index
df.set_index('Date', inplace=True)

# Plot the time series of daily temperatures
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Temperature'], color='tab:blue')
plt.title('Daily Temperatures Over a Year')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.xticks(rotation=45)  # Rotate x-axis labels for better readability
plt.tight_layout()  # Adjust layout to prevent clipping of labels
plt.show()
  
