cap = 10
arr = [None] * 10


def indeAll(value):
    global cap
    return value % cap

def insert(value):
    global cap

    if None not in arr:
        print("Hash Table is Full")
        return

    ind = indeAll(value)

    while arr[ind] is not None:
        ind = (ind + 1) % cap

    arr[ind] = value
    print("Value insert in table: ", ind)


def search(key):
    global cap

    if arr[0] == key:
        print(key, "found at Index 0")
        return

    ind = indeAll(key)
    start = ind
    
    while arr[ind] is not None:
        if arr[ind] == key:
            print("Key Found at: ", ind)
            return
        ind = (ind + 1) % cap
        if ind == start:
                print("Key not found")
                return
def display():
    global arr
    print("HashTable: ", arr)

insert(10)
insert(11)
insert(12)
insert(20) 
insert(21)

insert(10)
insert(11)
insert(12)
insert(20) 
insert(211)

display()

search(21)
search(211)