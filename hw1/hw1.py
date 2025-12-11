import pandas as pd

#讀取資料
df = pd.read_csv("Automobile.csv")

#讓使用者輸入年份
y = int(input("Input model_year (70~82): "))

#篩選該年份資料
filtered = df[df['model_year'] == y]

#顯示該年份的 mpg 值
print(filtered['mpg'])

#計算平均油耗
if not filtered.empty:
    avg = filtered['mpg'].mean()
    print(f"The fuel efficiency of year {y} is {avg}")
else:
    print("No data found for this year.")