import uuid
import heapq
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Зберігаємо колір вузла
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор

def add_edges(graph, node, pos, x=0, y=0, layer=1):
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

def create_tree(heap):
    nodes = [Node(value) for value in heap]  # Створюємо об’єкти Node
    for i in range(len(heap)):
        left_index = 2 * i + 1
        right_index = 2 * i + 2
        if left_index < len(heap):
            nodes[i].left = nodes[left_index]
        if right_index < len(heap):
            nodes[i].right = nodes[right_index]
    return nodes[0]  # Повертаємо корінь дерева

def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=2500, node_color=colors, font_size=10, font_weight="bold")
    plt.show()

# Генерація кольору: плавний перехід від темного до світлого
def generate_color(step, total_steps):
    intensity = int(80 + (175 * (step / total_steps)))  # 80 → 255
    return f'#{0:02X}{intensity:02X}{128:02X}'  # від темно-зеленого до світло-зеленого

def dfs_iterative(root, size):
    if root is None:
        return
    visited = set()
    stack = [root]
    while stack:
        node = stack.pop()
        if node.id not in visited:
            visited.add(node.id)
            node.color = generate_color(len(visited), size)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

def bfs_iterative(root, size):
    if root is None:
        return
    visited = set()
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node.id not in visited:
            visited.add(node.id)
            node.color = generate_color(len(visited), size)
            if node.left and node.left.id not in visited:
                queue.append(node.left)
            if node.right and node.right.id not in visited:
                queue.append(node.right)

# === Приклад використання ===
heap = [15, 3, 32, 21, 2, 5, 8, 22, 11, 12, 13, 24, 4]
# heapq.heapify(heap)  # якщо хочеш зберегти саме структуру heap, розкоментуй

# DFS
root_dfs = create_tree(heap)
dfs_iterative(root_dfs, len(heap))
draw_tree(root_dfs, title="DFS Traversal")

# BFS
root_bfs = create_tree(heap)
bfs_iterative(root_bfs, len(heap))
draw_tree(root_bfs, title="BFS Traversal")
