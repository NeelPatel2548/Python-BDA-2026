array = [78,56,98,23,45,12,62,20,30,40]

def bubble(array):
    l = len(array)
    for i in range(l-1):
        for j in range(0, l-i-1):
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]

    print("Bubble:", array)

def selection(array):
    l = len(array)
    for i in range(0,l):
        min = i
        for j in range(i+1, l):
            if array[j] < array[min]:
                min = j
        array[i],array[min] = array[min],array[i]

    print("Selection: ", array)

def insertion(array):
    l = len(array)
    for i in range(1,l):
        min = array[i]
        j = i - 1
        while j >= 0 and array[j] > min:
            array[j + 1] = array[j]
            j -= 1
        array[j+1]=min
    print("Insertion: ", array)

print("Original array: ",array)
bubble(array)
selection(array)
insertion(array)