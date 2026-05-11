
import networkx as nx
from pyvis.network import Network
import json
from collections import deque
import os

# ─────────────────────────────────────────────
#  MODELAGEM DO GRAFO
# ─────────────────────────────────────────────

def criar_grafo() -> nx.Graph:
    """Cria e retorna o grafo não-direcionado com usuários e amizades."""
    G = nx.Graph()

    # Vértices (usuários)
    usuarios = [
        "Alice", "Bruno", "Carla", "Diego", "Elena",
        "Felipe", "Gabi", "Hugo", "Isis", "João"
    ]
    G.add_nodes_from(usuarios)

    # Arestas (amizades)
    amizades = [
        ("Alice", "Bruno"),
        ("Alice", "Carla"),
        ("Bruno", "Diego"),
        ("Bruno", "Elena"),
        ("Carla", "Felipe"),
        ("Diego", "Gabi"),
        ("Elena", "Hugo"),
        ("Felipe", "Isis"),
        ("Hugo", "João"),
        ("Gabi", "João"),
        ("Isis", "João"),
        ("Alice", "Elena"),
    ]
    G.add_edges_from(amizades)
    return G


# ─────────────────────────────────────────────
#  ALGORITMO BFS
# ─────────────────────────────────────────────

def bfs_grau_separacao(G: nx.Graph, origem: str, destino: str):
    """
    Calcula o grau de separação entre dois usuários usando BFS.
    Retorna (grau, caminho) ou (None, None) se não há conexão.
    """
    if origem not in G or destino not in G:
        return None, None

    visitados = {origem}
    fila = deque([(origem, [origem])])

    while fila:
        atual, caminho = fila.popleft()
        for vizinho in G.neighbors(atual):
            if vizinho == destino:
                return len(caminho), caminho + [vizinho]
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append((vizinho, caminho + [vizinho]))

    return None, None  # sem conexão


def amigos_de_amigos(G: nx.Graph, usuario: str) -> list:
    """
    Retorna sugestões de 'amigos de amigos' (grau 2)
    que ainda não são amigos diretos do usuário.
    """
    if usuario not in G:
        return []

    amigos_diretos = set(G.neighbors(usuario))
    sugestoes = set()

    for amigo in amigos_diretos:
        for amigo_do_amigo in G.neighbors(amigo):
            if amigo_do_amigo != usuario and amigo_do_amigo not in amigos_diretos:
                sugestoes.add(amigo_do_amigo)

    return sorted(sugestoes)


def amigos_diretos(G: nx.Graph, usuario: str) -> list:
    """Retorna lista de amigos diretos de um usuário."""
    if usuario not in G:
        return []
    return sorted(G.neighbors(usuario))


# ─────────────────────────────────────────────
#  VISUALIZAÇÃO COM PYVIS
# ─────────────────────────────────────────────

def gerar_html_grafo(G: nx.Graph, caminho_destacado: list = None, output: str = "grafo.html"):
    """Gera arquivo HTML interativo do grafo usando Pyvis."""
    net = Network(
        height="600px",
        width="100%",
        bgcolor="#0f0f1a",
        font_color="#e0e0ff",
        heading=""
    )
    net.barnes_hut(gravity=-8000, central_gravity=0.3, spring_length=150)

    caminho_set = set()
    arestas_caminho = set()
    if caminho_destacado:
        caminho_set = set(caminho_destacado)
        arestas_caminho = set(
            (caminho_destacado[i], caminho_destacado[i+1])
            for i in range(len(caminho_destacado)-1)
        )

    # Adiciona nós
    for node in G.nodes():
        if node in caminho_set:
            color = "#ff6b6b" if node in (caminho_destacado[0], caminho_destacado[-1]) else "#ffd93d"
            size = 35
            border = "#ffffff"
        else:
            color = "#6c63ff"
            size = 25
            border = "#9d97ff"

        net.add_node(
            node,
            label=node,
            color={"background": color, "border": border, "highlight": {"background": "#ff6b6b", "border": "#fff"}},
            size=size,
            font={"size": 14, "color": "#ffffff", "face": "monospace"},
            title=f"👤 {node}<br>Amigos: {', '.join(sorted(G.neighbors(node)))}"
        )

    # Adiciona arestas
    for u, v in G.edges():
        par = (u, v)
        par_inv = (v, u)
        destaque = par in arestas_caminho or par_inv in arestas_caminho
        net.add_edge(
            u, v,
            color="#ff6b6b" if destaque else "#444466",
            width=4 if destaque else 1.5,
            smooth={"type": "continuous"}
        )

    net.set_options("""
    {
      "interaction": {
        "hover": true,
        "navigationButtons": true,
        "keyboard": true
      },
      "physics": {
        "enabled": true,
        "stabilization": {"iterations": 150}
      }
    }
    """)

    net.save_graph(output)
    print(f"\n✅ Grafo salvo em: {output}")


# ─────────────────────────────────────────────
#  INTERFACE CLI
# ─────────────────────────────────────────────

def menu():
    G = criar_grafo()
    usuarios = sorted(G.nodes())

    print("\n" + "="*55)
    print("     🌐  MINIRREDE SOCIAL - GRAFOS  🌐")
    print("="*55)
    print(f"  Usuários cadastrados: {', '.join(usuarios)}")
    print("="*55)

    while True:
        print("\n📋 MENU:")
        print("  [1] Ver amigos de um usuário")
        print("  [2] Grau de separação entre dois usuários (BFS)")
        print("  [3] Sugestões de 'amigos de amigos'")
        print("  [4] Gerar grafo visual (HTML)")
        print("  [5] Gerar grafo com caminho destacado (HTML)")
        print("  [0] Sair")
        print()

        opcao = input("Escolha: ").strip()

        if opcao == "0":
            print("\n👋 Encerrando. Até mais!\n")
            break

        elif opcao == "1":
            u = input("Nome do usuário: ").strip()
            amigos = amigos_diretos(G, u)
            if amigos:
                print(f"\n✅ Amigos de {u}: {', '.join(amigos)}")
            else:
                print(f"\n⚠️  '{u}' não encontrado ou não possui amigos.")

        elif opcao == "2":
            u = input("Usuário de origem: ").strip()
            v = input("Usuário de destino: ").strip()
            grau, caminho = bfs_grau_separacao(G, u, v)
            if grau is not None:
                print(f"\n✅ Grau de separação entre {u} e {v}: {grau - 1}")
                print(f"   Caminho: {' → '.join(caminho)}")
            else:
                print(f"\n⚠️  Sem conexão entre {u} e {v}.")

        elif opcao == "3":
            u = input("Nome do usuário: ").strip()
            sugestoes = amigos_de_amigos(G, u)
            if sugestoes:
                print(f"\n✅ Sugestões para {u}: {', '.join(sugestoes)}")
            else:
                print(f"\n⚠️  Nenhuma sugestão encontrada para '{u}'.")

        elif opcao == "4":
            gerar_html_grafo(G, output="grafo.html")

        elif opcao == "5":
            u = input("Usuário de origem: ").strip()
            v = input("Usuário de destino: ").strip()
            grau, caminho = bfs_grau_separacao(G, u, v)
            if caminho:
                print(f"\n✅ Caminho: {' → '.join(caminho)}")
                gerar_html_grafo(G, caminho_destacado=caminho, output="grafo_caminho.html")
            else:
                print(f"\n⚠️  Sem caminho entre {u} e {v}.")

        else:
            print("⚠️  Opção inválida.")


if __name__ == "__main__":
    menu()
