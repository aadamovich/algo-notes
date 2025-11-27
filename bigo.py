
def find_pairs(numbers, target_sum):
    count = 0
    for i in range(len(numbers)):
        for j in range(5, len(numbers)):
            if numbers[i] + numbers[j] == target_sum:
                count += 1
    return count
  

def process_data(data):
    total = 0
    for i in range(0, len(data), 2):  # increment by 2
        total += data[i]
    return total

def varied_loops(n):
    count = 0
    for i in range(n):
        for j in range(1, 100):
            count += 1
    return count
  
def mixed_operations(n):
    sum = 0
    for i in range(n):
        sum += i
        k = n
        while k > 0:
            k //= 2
    return sum
  
def recursive_function(n):
    if n == 1:
        return n
    else:
        return recursive_function(n - 1)
      
def recursive_function(n):
    if n <= 1:
        return n
    else:
        return recursive_function(n - 1) + recursive_function(n - 2)
      
def complex_loops(n):
    total = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                total += i * j * k
    return total

def sumEvens(lst): # n = len(lst)
    result = 0
    for i in range(len(lst)):
        if lst[i] % 2 == 0:
          result = result + lst[i]
    return result


def printContains(lst, x): # n = len(lst)
  result = linearSearch(lst, x)
  print(x, "in lst?", result)

def printContains(lst, x): # n = len(lst)
  result = binarySearch(lst, x)
  print(x, "in lst?", result)
  
def countAll(lst): # n = len(lst)
  for i in range(len(lst)): 
    count = lst.count(i) 
    print(i, "occurs", count, "times") 