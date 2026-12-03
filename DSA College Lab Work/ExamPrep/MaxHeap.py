heap = []

def insert(val):
    heap.append(val)
    i = len(heap) - 1

    while i > 0:
        parent = (i - 1) // 2

        if heap[parent] < heap[i]:
            heap[parent], heap[i] = heap[i], heap[parent]
            i = parent
        else:
            break


def display():
    print("Max Heap:", heap)


insert(10)
insert(20)
insert(30)
insert(5)
insert(40)

display()