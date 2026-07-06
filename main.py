from typing import List, Dict, Tuple, Optional


class Node:

    def __init__(self, name: str):
        self.name = name
        self.connections: List[Tuple['Node', int, int]] = []

    def add_connection(self, neighbor: 'Node', bandwidth: int, loss_percent: int) -> None:
        # Добавляет связь с другим узлом
        self.connections.append((neighbor, bandwidth, loss_percent))

    def __repr__(self) -> str:
        conns = ', '.join([f"{n.name}({bw}, {loss}%)" for n, bw, loss in self.connections])
        return f"Node({self.name}): [{conns}]"


def matrixNet() -> Dict[str, Dict[str, Tuple[int, int]]]:

    # Инициализация пустой матрицы
    network: Dict[str, Dict[str, Tuple[int, int]]] = {
        'A': {},
        'B': {},
        'C': {},
        'D': {},
        'E': {},
        'F': {}
    }

    # Заполнение связей
    # A - B
    network['A']['B'] = (1500, 90)
    network['B']['A'] = (1500, 60)

    # A - C
    network['A']['C'] = (1000, 50)
    network['C']['A'] = (1000, 50)

    # A - D
    network['A']['D'] = (500, 20)
    network['D']['A'] = (500, 20)

    # B - F
    network['B']['F'] = (1500, 60)
    network['F']['B'] = (1500, 60)

    # C - D
    network['C']['D'] = (900, 5)
    network['D']['C'] = (900, 5)

    # D - E
    network['D']['E'] = (2500, 1)
    network['E']['D'] = (2500, 1)

    # E - F
    network['E']['F'] = (300, 85)
    network['F']['E'] = (300, 85)

    return network


def nodesNet() -> Dict[str, Node]:

    # Создание все узлов
    nodes = {
        'A': Node('A'),
        'B': Node('B'),
        'C': Node('C'),
        'D': Node('D'),
        'E': Node('E'),
        'F': Node('F')
    }

    # Создание связей между узлами (двунаправленные)
    # A - B
    nodes['A'].add_connection(nodes['B'], 1500, 90)
    nodes['B'].add_connection(nodes['A'], 1500, 60)

    # A - C
    nodes['A'].add_connection(nodes['C'], 1000, 50)
    nodes['C'].add_connection(nodes['A'], 1000, 50)

    # A - D
    nodes['A'].add_connection(nodes['D'], 500, 20)
    nodes['D'].add_connection(nodes['A'], 500, 20)

    # B - F
    nodes['B'].add_connection(nodes['F'], 1500, 60)
    nodes['F'].add_connection(nodes['B'], 1500, 60)

    # C - D
    nodes['C'].add_connection(nodes['D'], 900, 5)
    nodes['D'].add_connection(nodes['C'], 900, 5)

    # D - E
    nodes['D'].add_connection(nodes['E'], 2500, 1)
    nodes['E'].add_connection(nodes['D'], 2500, 1)

    # E - F
    nodes['E'].add_connection(nodes['F'], 300, 85)
    nodes['F'].add_connection(nodes['E'], 300, 85)

    return nodes


if __name__ == "__main__":
    print("=" * 60)
    print("Схема сети в виде матрицы (matrixNet):")
    print("=" * 60)

    matrix = matrixNet()
    for node, connections in matrix.items():
        print(f"{node}:")
        for neighbor, (bw, loss) in connections.items():
            print(f"  -> {neighbor}: {bw} МБ, {loss}% потерь")

    print("\n" + "=" * 60)
    print("Схема сети в виде связанных узлов (nodesNet):")
    print("=" * 60)

    nodes = nodesNet()
    for name, node in nodes.items():
        print(f"{node}")

    print("\n" + "=" * 60)
    print("Проверка связей (из узла A):")
    print("=" * 60)

    node_a = nodes['A']
    for neighbor, bw, loss in node_a.connections:
        print(f"A -> {neighbor.name}: {bw} МБ, {loss}% потерь")