y = 2024
print(f"{y} leap? {(y%4==0 and y%100!=0) or y%400==0}")
print("FizzBuzz:", ["FizzBuzz" if i%15==0 else "Fizz" if i%3==0 else "Buzz" if i%5==0 else i for i in range(1,16)])
print("Even sum:", sum(i for i in range(2, 21, 2)))
for i in range(1, 5): print("*" * i)
arr, target = [10, 24, 36, 7376251, 99], 7376251
for idx, val in enumerate(arr):
    if val == target: print(f"Found {target} at index {idx}"); break
