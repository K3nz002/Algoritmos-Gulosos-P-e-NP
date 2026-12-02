from itertools import permutations

grafo = {
    'A': {'B': 4, 'C': 2, 'D': 7},
    'B': {'A': 4, 'C': 1, 'E': 8},
    'C': {'A': 2, 'B': 1, 'D': 3, 'E': 6, 'F': 8},
    'D': {'A': 7, 'C': 3, 'E': 2, 'F': 4, 'G': 7},
    'E': {'B': 8, 'C': 6, 'D': 2, 'F': 3, 'G': 5},
    'F': {'C': 8, 'D': 4, 'E': 3, 'G': 2},
    'G': {'D': 7, 'E': 5, 'F': 2},
}


def resolver_tsp_decisao(grafo, inicio='A', limite=28):
    outros = sorted(v for v in grafo if v != inicio)
    circuitos_validos = []
    circuitos_ate_limite = []

    for perm in permutations(outros):
        rota = [inicio] + list(perm) + [inicio]
        custo = 0
        valido = True
        detalhes = []

        for i in range(len(rota) - 1):
            u, v = rota[i], rota[i + 1]
            if v not in grafo[u]:
                valido = False
                break
            peso = grafo[u][v]
            custo += peso
            detalhes.append((u, v, peso))

        if valido:
            circuitos_validos.append((custo, rota, detalhes))
            if custo <= limite:
                circuitos_ate_limite.append((custo, rota, detalhes))

    circuitos_validos.sort(key=lambda x: x[0])
    circuitos_ate_limite.sort(key=lambda x: x[0])
    return circuitos_validos, circuitos_ate_limite


if __name__ == '__main__':
    LIMITE = 28
    todos, ate_limite = resolver_tsp_decisao(grafo, inicio='A', limite=LIMITE)

    print(f"=== PARTE B: TSP (Decisao: custo <= {LIMITE}) ===\n")
    print(f"Total de circuitos hamiltonianos validos encontrados: {len(todos)}")
    print(f"Circuitos com custo <= {LIMITE}: {len(ate_limite)}")

    if ate_limite:
        print(f"\nResposta: SIM (existe circuito com custo <= {LIMITE})\n")
        melhor_custo, melhor_rota, detalhes = ate_limite[0]
        print("Exemplo de circuito valido:", " -> ".join(melhor_rota))
        print("Calculo do custo total:")
        soma_str = " + ".join(f"{u}{v}({p})" for u, v, p in detalhes)
        print(f"  {soma_str} = {melhor_custo}")
    else:
        print(f"\nResposta: NAO (nenhum circuito tem custo <= {LIMITE})")
        if todos:
            menor_custo, menor_rota, _ = todos[0]
            print(f"Menor custo possivel encontrado: {menor_custo} ({' -> '.join(menor_rota)})")
