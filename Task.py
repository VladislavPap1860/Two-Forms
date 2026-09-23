class Node:
    """Класс, представляющий узел бинарного дерева."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Класс, реализующий бинарное дерево поиска."""
    def __init__(self):
        self.root = None

    # 1) Поиск элемента с заданным ключом
    def search(self, key):
        """Возвращает узел с заданным ключом или None, если ключ не найден."""
        return self.search_recursive(self.root, key)

    def search_recursive(self, current, key):
        if current is None or current.key == key:
            return current
        
        if key < current.key:
            return self.search_recursive(current.left, key)
        return self.search_recursive(current.right, key)

    # 2) Вставка элемента в дерево
    def insert(self, key):
        """Вставляет новый ключ в дерево."""
        self.root = self.insert_recursive(self.root, key)

    def insert_recursive(self, current, key):
        if current is None:
            return Node(key)

        if key < current.key:
            current.left = self.insert_recursive(current.left, key)
        elif key > current.key:
            current.right = self.insert_recursive(current.right, key)
        # Если key == current.key, дубликаты обычно не добавляются

        return current

    # 3) Удаление узла
    def delete(self, key):
        """Удаляет узел с заданным ключом из дерева."""
        self.root = self.delete_recursive(self.root, key)

    def delete_recursive(self, current, key):
        if current is None:
            return current

        # Поиск удаляемого узла
        if key < current.key:
            current.left = self.delete_recursive(current.left, key)
        elif key > current.key:
            current.right = self.delete_recursive(current.right, key)
        else:
            # Узел найден. Обработка 3 случаев:

            # СЛУЧАЙ А: Узел без потомков (лист)
            if current.left is None and current.right is None:
                return None

            # СЛУЧАЙ Б: Узел с одним потомком
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left

            # СЛУЧАЙ В: Узел с двумя потомками
            # Находим наименьший элемент в правом поддереве (преемник)
            min_larger_node = self.get_min(current.right)
            # Копируем его ключ в текущий узел
            current.key = min_larger_node.key
            # Удаляем преемник из правого поддерева
            current.right = self.delete_recursive(current.right, min_larger_node.key)

        return current

    def get_min(self, current):
        """Вспомогательный метод для поиска узла с минимальным ключом."""
        while current.left is not None:
            current = current.left
        return current

    # Дополнительный метод для визуализации/вывода дерева (центрированный обход)
    def inorder_walk(self, current=None, is_root=True):
        if is_root:
            current = self.root
        if current is not None:
            self.inorder_walk(current.left, is_root=False)
            print(current.key, end=" ")
            self.inorder_walk(current.right, is_root=False)
            if is_root:
                print()


#Пример использования
# bst = BinarySearchTree()

# # Вставка элементов
# elements = [50, 30, 20, 40, 70, 60, 80]
# for el in elements:
#     bst.insert(el)

# print("Дерево (отсортированное):", end=" ")
# bst.inorder_walk()  # Выведет: 20 30 40 50 60 70 80

# # Поиск
# found = bst.search(40)
# print("Найден узел:" if found else "Не найден", found.key if found else "")

# # Спучай А: Удаление листа (20)
# bst.delete(20)

# # Случай Б: Удаление узла с одним потомком
# bst.insert(35)
# bst.delete(40)

# # Случай В: Удаление узла с двумя потомками (50)
# bst.delete(50)

# print("Дерево после удалений:", end=" ")
# bst.inorder_walk()  # Выведет: 30 35 60 70 80

bst = BinarySearchTree()

# Вставка элементов
# elements = [8, 12, 10, 15, 20, 25, 18]
# for el in elements:
#      bst.insert(el)

# bst.inorder_walk()
# # Удаляем лист без потомка
# bst.delete(18)

# bst.inorder_walk()



# elements = [15,10,8,12,20,30,18,16,19]
# for el in elements:
#      bst.insert(el)

# bst.inorder_walk()
# bst.delete(20)
# bst.inorder_walk()


elements = [15,10,8,12,20,25,18,16,19,30]
for el in elements:
     bst.insert(el)

bst.inorder_walk()
bst.delete(25)
bst.inorder_walk()




