"""Custom data structure implementations."""

from typing import Any, Dict, Iterator, List, Optional, Tuple


class Stack:
    """A simple stack (LIFO) data structure."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> Any:
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()

    def __repr__(self) -> str:
        return f"Stack({self._items})"


class Queue:
    """A simple queue (FIFO) data structure."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()

    def __repr__(self) -> str:
        return f"Queue({self._items})"


class LRUCache:
    """A Least Recently Used (LRU) cache with a fixed capacity."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._capacity = capacity
        self._cache: Dict[Any, Any] = {}
        self._order: List[Any] = []

    def get(self, key: Any) -> Optional[Any]:
        """Get a value from the cache. Returns None if not found."""
        if key not in self._cache:
            return None
        self._order.remove(key)
        self._order.append(key)
        return self._cache[key]

    def put(self, key: Any, value: Any) -> None:
        """Put a key-value pair into the cache."""
        if key in self._cache:
            self._order.remove(key)
        elif len(self._cache) >= self._capacity:
            oldest = self._order.pop(0)
            del self._cache[oldest]
        self._cache[key] = value
        self._order.append(key)

    def contains(self, key: Any) -> bool:
        """Check if a key is in the cache."""
        return key in self._cache

    @property
    def size(self) -> int:
        """Return the current number of items."""
        return len(self._cache)

    @property
    def capacity(self) -> int:
        """Return the cache capacity."""
        return self._capacity

    def clear(self) -> None:
        """Clear all items from the cache."""
        self._cache.clear()
        self._order.clear()

    def __repr__(self) -> str:
        return f"LRUCache(capacity={self._capacity}, size={self.size})"


class LinkedList:
    """A singly linked list."""

    class _Node:
        def __init__(self, data: Any, next_node: Optional['LinkedList._Node'] = None):
            self.data = data
            self.next = next_node

    def __init__(self) -> None:
        self._head: Optional[LinkedList._Node] = None
        self._size = 0

    def append(self, data: Any) -> None:
        """Append an item to the end of the list."""
        new_node = self._Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data: Any) -> None:
        """Prepend an item to the beginning of the list."""
        self._head = self._Node(data, self._head)
        self._size += 1

    def delete(self, data: Any) -> bool:
        """Delete the first occurrence of data. Returns True if found."""
        if self._head is None:
            return False
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: Any) -> bool:
        """Check if data exists in the list."""
        current = self._head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self) -> List[Any]:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def reverse(self) -> None:
        """Reverse the linked list in place."""
        prev = None
        current = self._head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator:
        current = self._head
        while current:
            yield current.data
            current = current.next

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"
