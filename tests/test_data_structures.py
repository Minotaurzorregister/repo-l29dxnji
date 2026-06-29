"""Comprehensive tests for data_structures module."""

import pytest

from src.utils.data_structures import LRUCache, LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty() is True
        assert s.size() == 0

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.peek()

    def test_repr(self):
        s = Stack()
        s.push(1)
        assert repr(s) == "Stack([1])"


class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        assert q.dequeue() == 2

    def test_front(self):
        q = Queue()
        q.enqueue(42)
        assert q.front() == 42
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty() is True

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        assert repr(q) == "Queue([1])"

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        for i in range(5):
            assert q.dequeue() == i


class TestLRUCache:
    def test_put_and_get(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        assert cache.get("a") == 1

    def test_get_missing(self):
        cache = LRUCache(2)
        assert cache.get("missing") is None

    def test_eviction(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        assert cache.get("a") is None
        assert cache.get("b") == 2
        assert cache.get("c") == 3

    def test_access_updates_order(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")
        cache.put("c", 3)
        assert cache.get("a") == 1
        assert cache.get("b") is None

    def test_update_existing_key(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("a", 10)
        assert cache.get("a") == 10
        assert cache.size == 1

    def test_contains(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        assert cache.contains("a") is True
        assert cache.contains("b") is False

    def test_size_property(self):
        cache = LRUCache(3)
        assert cache.size == 0
        cache.put("a", 1)
        assert cache.size == 1

    def test_capacity_property(self):
        cache = LRUCache(5)
        assert cache.capacity == 5

    def test_clear(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.clear()
        assert cache.size == 0
        assert cache.get("a") is None

    def test_invalid_capacity(self):
        with pytest.raises(ValueError):
            LRUCache(0)

    def test_repr(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        assert "capacity=2" in repr(cache)
        assert "size=1" in repr(cache)


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.to_list() == [1, 2]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert ll.to_list() == [2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.delete(1) is True
        assert ll.to_list() == [2]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.delete(2) is True
        assert ll.to_list() == [1]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert ll.to_list() == [1, 3]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(99) is False

    def test_delete_empty(self):
        ll = LinkedList()
        assert ll.delete(1) is False

    def test_find(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.find(1) is True
        assert ll.find(99) is False

    def test_find_empty(self):
        ll = LinkedList()
        assert ll.find(1) is False

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_reverse_single(self):
        ll = LinkedList()
        ll.append(1)
        ll.reverse()
        assert ll.to_list() == [1]

    def test_len(self):
        ll = LinkedList()
        assert len(ll) == 0
        ll.append(1)
        ll.append(2)
        assert len(ll) == 2

    def test_iter(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert list(ll) == [1, 2, 3]

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        assert repr(ll) == "LinkedList([1])"
