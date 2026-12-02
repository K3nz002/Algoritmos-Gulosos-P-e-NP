import heapq

grafo = {
    'A': {'B': 4, 'C': 2, 'D': 7},
    'B': {'A': 4, 'C': 1, 'E': 8},
    'C': {'A': 2, 'B': 1, 'D': 3, 'E': 6, 'F': 8},
    'D': {'A': 7, 'C': 3, 'E': 2, 'F': 4, 'G': 7},
    'E': {'B': 8, 'C': 6, 'D': 2, 'F': 3, 'G': 5},
    'F': {'C': 8, 'D': 4, 'E': 3, 'G': 2},
    'G': {'D': 7, 'E': 5, 'F': 2},
}


def dijkstra(grafo, inicio, destino):
    vertices = sorted(grafo.keys())
    distancias = {v: float('inf') for v in vertices}
    predecessores = {v: None for v in vertices}
    distancias[inicio] = 0

    visitados = set()
    fila = [(0, inicio)]
    passos = []

    while fila:
        dist_atual, u = heapq.heappop(fila)
        if u in visitados:
            continue
        visitados.add(u)

        for v, peso in sorted(grafo[u].items()):
            if v not in visitados:
                nova_dist = dist_atual + peso
                if nova_dist < distancias[v]:
                    distancias[v] = nova_dist
                    predecessores[v] = u
                    heapq.heappush(fila, (nova_dist, v))

        passos.append({
            'vertice': u,
            'distancias': dict(distancias),
            'predecessores': dict(predecessores),
        })

        if u == destino:
            break

    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]
    caminho.reverse()

    return distancias[destino], caminho, passos


if __name__ == '__main__':
    custo, caminho, passos = dijkstra(grafo, 'A', 'G')
    vertices = sorted(grafo.keys())

    print("=== PARTE A: Algoritmo de Dijkstra (A -> G) ===\n")
    cabecalho = f"{'Passo':<6} | {'Visitado':<8} | " + " | ".join(f"{v:<7}" for v in vertices)
    print(cabecalho)
    print("-" * len(cabecalho))

    for i, passo in enumerate(passos, start=1):
        cols = []
        for v in vertices:
            d = passo['distancias'][v]
            p = passo['predecessores'][v] or '-'
            d_str = "inf" if d == float('inf') else str(d)
            cols.append(f"{d_str}({p})".ljust(7))
        print(f"{i:<6} | {passo['vertice']:<8} | " + " | ".join(cols))

    print("\nCaminho minimo encontrado:", " -> ".join(caminho))
    print("Custo total:", custo)
