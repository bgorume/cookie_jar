class Jar:
    def __init__(self, capacity=12):
        # capacity must be a non-negative integer
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        # return one cookie emoji per cookie
        return "🍪" * self._size

    def deposit(self, n):
        # add n cookies, but do not exceed capacity
        if n < 0:
            raise ValueError("Cannot deposit a negative number of cookies")
        if self._size + n > self._capacity:
            raise ValueError("Jar capacity exceeded")
        self._size += n

    def withdraw(self, n):
        # remove n cookies, but do not go below zero
        if n < 0:
            raise ValueError("Cannot withdraw a negative number of cookies")
        if n > self._size:
            raise ValueError("Not enough cookies in the jar")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size