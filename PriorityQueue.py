class Array2PQ:
    def isEmpty(self):
        return self.num == 0

    def __init__(self):
        self.pq = []  # The underlying array to store elements (tuples of (distance, node))
        self.num = 0  # Number of elements in the queue

    def push(self, a):
        self.pq.append(a)
        self.num += 1

    def pop(self):
        if self.num <= 0:
            print("The queue is empty")
            return None

        minimum = (float('inf'), -1)  # Initialize minimum as (distance, node)
        result = -1

        # Linear search for the element with the smallest distance
        for i in range(self.num):
            if self.pq[i][0] < minimum[0]:  # Compare based on distance
                minimum = self.pq[i]
                result = i

        ans = self.pq.pop(result)  # Remove the minimum element from the array
        self.num -= 1
        return ans


class MinHeap2PQ:
    def isEmpty(self):
        return self.num == 0

    def __init__(self):
        self.pq = []  # Underlying array representing the heap
        self.num = 0  # Number of elements in the heap

    # Sift the element at index i upwards to maintain heap property
    def siftUp(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.pq[parent] > self.pq[i]:  # Min-heap: parent should be smaller
                self.pq[parent], self.pq[i] = self.pq[i], self.pq[parent]
                i = parent
            else:
                break

    # Sift the element at index i downwards to maintain heap property
    def siftDown(self, i):
        left = i * 2 + 1
        right = i * 2 + 2
        smallest = i

        if left < self.num and self.pq[left] < self.pq[smallest]:
            smallest = left
        if right < self.num and self.pq[right] < self.pq[smallest]:
            smallest = right

        if smallest != i:
            self.pq[smallest], self.pq[i] = self.pq[i], self.pq[smallest]
            self.siftDown(smallest)

    def pop(self):
        if self.num <= 0:
            print("The heap is empty")
            return None

        self.num -= 1
        if self.num == 0:
            return self.pq.pop()

        min_val = self.pq[0]  # Root element (smallest)
        self.pq[0] = self.pq.pop()  # Move the last element to the root
        self.siftDown(0)  # Restore heap property
        return min_val

    def push(self, a):
        self.pq.append(a)
        self.num += 1
        self.siftUp(len(self.pq) - 1)  # Restore heap property
