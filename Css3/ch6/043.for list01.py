array = []

for i in range(0, 20, 2):
    array.append(i * i)

print(array)

# 축약
array = [i*i for i]
