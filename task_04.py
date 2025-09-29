import uuid
import heapq
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())  # унікальний ID для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Рекурсивно додає вершини і ребра у граф для побудови дерева"""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def create_tree_from_heap(heap):
    """Створює бінарне дерево із масиву-купи"""
    if not heap:
        return None
    nodes = [Node(value) for value in heap]  # перетворюємо елементи купи у вузли
    for i in range(len(heap)):
        left_index = 2 * i + 1
        right_index = 2 * i + 2
        if left_index < len(heap):
            nodes[i].left = nodes[left_index]
        if right_index < len(heap):
            nodes[i].right = nodes[right_index]
    return nodes[0]  # корінь дерева


def draw_tree(tree_root):
    """Візуалізація бінарного дерева"""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels,
            arrows=False, node_size=2500, node_color=colors)
    plt.show()


# 🔹 Приклад використання:
heap = [15, 3, 32, 21, 2, 5, 8, 22, 11, 12]
heapq.heapify(heap)  # робимо масив купою

root = create_tree_from_heap(heap)  # будуємо дерево
draw_tree(root)  # візуалізуємо
