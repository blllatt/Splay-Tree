import random
import time

class SplayNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None

class SplayTree:
    def __init__(self):
        self.root = None
        self.ops = 0
    
    def _rotate_right(self, x):
        y = x.left
        if y:
            x.left = y.right
            if y.right:
                y.right.parent = x
            y.parent = x.parent
            if not x.parent:
                self.root = y
            elif x == x.parent.left:
                x.parent.left = y
            else:
                x.parent.right = y
            y.right = x
            x.parent = y
            self.ops += 1
    
    def _rotate_left(self, x):
        y = x.right
        if y:
            x.right = y.left
            if y.left:
                y.left.parent = x
            y.parent = x.parent
            if not x.parent:
                self.root = y
            elif x == x.parent.left:
                x.parent.left = y
            else:
                x.parent.right = y
            y.left = x
            x.parent = y
            self.ops += 1
    
    def _splay(self, x):
        while x.parent:
            if not x.parent.parent:
                if x == x.parent.left:
                    self._rotate_right(x.parent)
                else:
                    self._rotate_left(x.parent)
            elif x == x.parent.left and x.parent == x.parent.parent.left:
                self._rotate_right(x.parent.parent)
                self._rotate_right(x.parent)
            elif x == x.parent.right and x.parent == x.parent.parent.right:
                self._rotate_left(x.parent.parent)
                self._rotate_left(x.parent)
            elif x == x.parent.right and x.parent == x.parent.parent.left:
                self._rotate_left(x.parent)
                self._rotate_right(x.parent)
            else:
                self._rotate_right(x.parent)
                self._rotate_left(x.parent)
    
    def insert(self, key):
        self.ops = 0
        node = SplayNode(key)
        if not self.root:
            self.root = node
            return self.ops
        current = self.root
        parent = None
        while current:
            parent = current
            self.ops += 1
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                self._splay(current)
                return self.ops
        node.parent = parent
        if key < parent.key:
            parent.left = node
        else:
            parent.right = node
        self._splay(node)
        return self.ops
    
    def find(self, key):
        self.ops = 0
        current = self.root
        while current:
            self.ops += 1
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                self._splay(current)
                return self.ops
        return self.ops
    
    def delete(self, key):
        self.ops = 0
        if not self.root:
            return self.ops
        self.find(key)
        if self.root and self.root.key == key:
            left_subtree = self.root.left
            right_subtree = self.root.right
            if left_subtree:
                left_subtree.parent = None
            if right_subtree:
                right_subtree.parent = None
            if not left_subtree:
                self.root = right_subtree
                return self.ops
            self.root = left_subtree
            current = self.root
            while current.right:
                current = current.right
            self._splay(current)
            self.root.right = right_subtree
            if right_subtree:
                right_subtree.parent = self.root
        return self.ops

print("Splay Tree (Расширяющееся дерево)")

random.seed(42)
data = [random.randint(1, 100000) for _ in range(10000)]
print(f"\nСгенерирован массив из {len(data)} случайных чисел")

tree = SplayTree()

print("\nВставка 10000 элементов")
insert_times = []
insert_ops = []
for i, val in enumerate(data):
    start = time.perf_counter()
    ops = tree.insert(val)
    end = time.perf_counter()
    insert_times.append(end - start)
    insert_ops.append(ops)
    if (i+1) % 2000 == 0:
        print(f"    Вставлено {i+1}/10000 элементов")

print("\nПоиск 100 случайных элементов")
search_elements = random.sample(data, 100)
search_times = []
search_ops = []
for i, val in enumerate(search_elements):
    start = time.perf_counter()
    ops = tree.find(val)
    end = time.perf_counter()
    search_times.append(end - start)
    search_ops.append(ops)

print("\nУдаление 1000 случайных элементов")
delete_elements = random.sample(data, 1000)
delete_times = []
delete_ops = []
for i, val in enumerate(delete_elements):
    start = time.perf_counter()
    ops = tree.delete(val)
    end = time.perf_counter()
    delete_times.append(end - start)
    delete_ops.append(ops)
    if (i+1) % 200 == 0:
        print(f"    Удалено {i+1}/1000 элементов")

print("РЕЗУЛЬТАТЫ ЭКСПЕРИМЕНТА")

avg_insert_time = sum(insert_times) / len(insert_times)
avg_insert_ops = sum(insert_ops) / len(insert_ops)

avg_search_time = sum(search_times) / len(search_times)
avg_search_ops = sum(search_ops) / len(search_ops)

avg_delete_time = sum(delete_times) / len(delete_times)
avg_delete_ops = sum(delete_ops) / len(delete_ops)

print(f"\n{'Операция':<12} {'Среднее время (сек)':<22} {'Среднее число операций':<22}")
print(f"{'Вставка':<12} {avg_insert_time:<22.8f} {avg_insert_ops:<22.2f}")
print(f"{'Поиск':<12} {avg_search_time:<22.8f} {avg_search_ops:<22.2f}")
print(f"{'Удаление':<12} {avg_delete_time:<22.8f} {avg_delete_ops:<22.2f}")

