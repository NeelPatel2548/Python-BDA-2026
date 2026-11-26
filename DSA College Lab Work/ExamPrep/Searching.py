array = [12,15,89,96,100,105]

def linear(a,key):
    for i in range(len(array)):
        if a[i] == key:
            print("Key found at index: ", i)

def binary(a, key):
    if len(a) == 0:
        print("Key Not Found")
        return

    mid = len(a) // 2

    if key == a[mid]:
        print("Key Found")
        return

    if key < a[mid]:
        binary(a[:mid], key)
    else:
        binary(a[mid+1:], key)
    

linear(array, 96)
binary(array,96)