# 🌐 Minirrede Social — Grafos com BFS

> Trabalho prático da disciplina de **Estruturas de Dados Não Lineares** — aplicação de Teoria dos Grafos para modelar uma rede social simples com algoritmo de busca em largura (BFS).

---

## 📌 Sobre o Projeto

A aplicação modela uma **minirrede social** utilizando um **Grafo Não-Direcionado**, onde:

- **Vértices** → Usuários da rede
- **Arestas** → Relações de amizade (bidirecionais)

O foco está na correta **estruturação dos dados** e na **implementação do algoritmo BFS** para calcular grau de separação e recomendar novas conexões.

---

## 🧮 Modelagem Matemática

```
G = (V, E)

V = {Alice, Bruno, Carla, Diego, Elena, Felipe, Gabi, Hugo, Isis, João}

E = {
  (Alice, Bruno), (Alice, Carla), (Alice, Elena),
  (Bruno, Diego), (Bruno, Elena),
  (Carla, Felipe),
  (Diego, Gabi),
  (Elena, Hugo),
  (Felipe, Isis),
  (Hugo, João), (Gabi, João), (Isis, João)
}
```

| Propriedade       | Valor                  |
| ----------------- | ---------------------- |
| Tipo              | Grafo Não-Direcionado |
| Vértices         | 10 usuários           |
| Arestas           | 12 amizades            |
| Pesos             | Não (grafo simples)   |
| Algoritmo Central | BFS (Busca em Largura) |

---

## ⚙️ Funcionalidades

| # | Funcionalidade                    | Descrição                                       |
| - | --------------------------------- | ------------------------------------------------- |
| 1 | **Amigos diretos**          | Lista todos os amigos de um usuário              |
| 2 | **Grau de separação**     | Calcula a distância entre dois usuários via BFS |
| 3 | **Amigos de amigos**        | Sugere novas conexões (nós a distância 2)      |
| 4 | **Visualização do grafo** | Gera `grafo.html` interativo com Pyvis          |
| 5 | **Caminho destacado**       | Gera grafo com o caminho BFS em destaque visual   |

---

## 🔍 Algoritmo BFS

O **BFS (Breadth-First Search)** percorre o grafo camada por camada a partir de um nó de origem, garantindo encontrar sempre o **caminho de menor número de arestas** entre dois vértices.

```
Entrada:  origem = "Alice", destino = "João"
Saída:    grau = 2, caminho = Alice → Elena → Hugo → João
```

**Complexidade:** O(V + E) — linear em relação ao número de vértices e arestas.

---

## 🚀 Como Executar

### 1. Instale as dependências

```bash
pip install networkx pyvis
```

### 2. Execute a aplicação

```bash
python app.py
```

### 3. (Opcional) Abra o grafo visual

Após usar as opções **4** ou **5** do menu, abra o arquivo gerado no navegador:

```bash
# Linux/macOS
xdg-open grafo.html   # ou: open grafo.html no macOS

# Windows
start grafo.html
```

---

## 🖥️ Demonstração do Menu

```
=======================================================
     🌐  MINIRREDE SOCIAL - GRAFOS  🌐
=======================================================
  Usuários cadastrados: Alice, Bruno, Carla, Diego ...

📋 MENU:
  [1] Ver amigos de um usuário
  [2] Grau de separação entre dois usuários (BFS)
  [3] Sugestões de 'amigos de amigos'
  [4] Gerar grafo visual (HTML)
  [5] Gerar grafo com caminho destacado (HTML)
  [0] Sair
```

---

## 📁 Estrutura do Projeto

```
minirrede-social/
├── app.py        # Código principal (grafo + BFS + CLI + visualização)
└── README.md     # Documentação
```

---

## 🛠️ Tecnologias

- **Python 3.x**
- **NetworkX** — instanciação e manipulação do grafo
- **Pyvis** — geração do grafo visual interativo em HTML

---

## 📊 Critérios Atendidos

| Critério                                          | Status |
| -------------------------------------------------- | ------ |
| Modelagem correta como Grafo Não-Direcionado      | ✅     |
| BFS implementado manualmente                       | ✅     |
| Exibe amigos de um usuário                        | ✅     |
| Calcula grau de separação entre dois usuários   | ✅     |
| Recomenda "amigos de amigos"                       | ✅     |
| Visualização interativa do grafo (Pyvis → HTML) | ✅     |

---

## 👥 Autores

- **[Matheus dos Santos]**
- **[Matheus Vasconcelos]**

> Disciplina: Estruturas de Dados Avançada
