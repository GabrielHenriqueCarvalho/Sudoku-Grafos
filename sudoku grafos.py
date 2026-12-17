import tkinter as tk
from tkinter import messagebox
import random
import time
import networkx as nx
import matplotlib.pyplot as plt

TAMANHO = 9

def construir_grafo():
    grafo = {}
    for i in range(9):
        for j in range(9):
            vizinhos = set()
            for k in range(9):
                if k != j:
                    vizinhos.add((i, k))
                if k != i:
                    vizinhos.add((k, j))
            inicio_linha = (i // 3) * 3
            inicio_coluna = (j // 3) * 3
            for r in range(inicio_linha, inicio_linha + 3):
                for c in range(inicio_coluna, inicio_coluna + 3):
                    if (r, c) != (i, j):
                        vizinhos.add((r, c))
            grafo[(i, j)] = vizinhos
    return grafo

GRAFO = construir_grafo()

def candidatos(tabuleiro, vertice):
    cores_vizinhas = {
        tabuleiro[v_linha][v_coluna]
        for v_linha, v_coluna in GRAFO[vertice]
        if tabuleiro[v_linha][v_coluna] != 0
    }
    return [cor for cor in range(1, 10) if cor not in cores_vizinhas]

def encontrar_vertice_nao_colorido(tabuleiro):
    melhor = None
    menores_opcoes = None

    for vertice in GRAFO:
        i, j = vertice
        if tabuleiro[i][j] == 0:
            opcoes = candidatos(tabuleiro, vertice)
            if menores_opcoes is None or len(opcoes) < len(menores_opcoes):
                melhor = vertice
                menores_opcoes = opcoes
                if len(opcoes) <= 1:
                    return melhor, menores_opcoes

    return melhor, menores_opcoes

def colorir_grafo(tabuleiro, estatisticas=None):
    if estatisticas is None:
        estatisticas = {"tentativas": 0}

    vertice, opcoes = encontrar_vertice_nao_colorido(tabuleiro)
    if vertice is None:
        return True

    linha, coluna = vertice
    for cor in opcoes:
        estatisticas["tentativas"] += 1
        tabuleiro[linha][coluna] = cor

        if colorir_grafo(tabuleiro, estatisticas):
            return True

        tabuleiro[linha][coluna] = 0

    return False

def gerar_tabuleiro_completo():
    tabuleiro = [[0 for _ in range(9)] for _ in range(9)]

    for inicio in (0, 3, 6):
        numeros = list(range(1, 10))
        random.shuffle(numeros)
        k = 0
        for i in range(inicio, inicio + 3):
            for j in range(inicio, inicio + 3):
                tabuleiro[i][j] = numeros[k]
                k += 1

    colorir_grafo(tabuleiro)
    return tabuleiro

def gerar_puzzle(quantidade_pistas):
    solucao = gerar_tabuleiro_completo()
    puzzle = [linha[:] for linha in solucao]

    casas = list(GRAFO.keys())
    random.shuffle(casas)

    quantidade_remover = 81 - quantidade_pistas
    for i, j in casas[:quantidade_remover]:
        puzzle[i][j] = 0

    return puzzle, solucao

class SudokuApp:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Sudoku")
        self.janela.resizable(False, False)

        self.puzzle = None
        self.solucao = None
        self.tabuleiro_atual = None
        self.campos = []
        self.pistas = set()

        topo = tk.Frame(janela, padx=10, pady=10)
        topo.pack()

        tk.Label(topo, text="Pistas (17 a 81):").pack(side=tk.LEFT)
        self.quantidade = tk.IntVar(value=20)
        tk.Spinbox(topo, from_=17, to=81, width=5,
                   textvariable=self.quantidade).pack(side=tk.LEFT, padx=6)

        tk.Button(topo, text="Gerar tabuleiro",
                  command=self.gerar).pack(side=tk.LEFT, padx=4)
        tk.Button(topo, text="Resolver",
                  command=self.resolver_sudoku).pack(side=tk.LEFT, padx=4)
        tk.Button(topo, text="Ver Grafo",
                  command=self.visualizar_grafo).pack(side=tk.LEFT, padx=4)

        grade = tk.Frame(janela, padx=10, pady=5)
        grade.pack()

        for i in range(9):
            linha_campos = []
            for j in range(9):
                campo = tk.Entry(
                    grade, width=2, font=("Arial", 18, "bold"),
                    justify="center", relief="solid", bd=1
                )
                campo.grid(
                    row=i, column=j,
                    padx=(2 if j % 3 == 0 else 0, 2 if j % 3 == 2 else 0),
                    pady=(2 if i % 3 == 0 else 0, 2 if i % 3 == 2 else 0),
                    ipady=5
                )
                linha_campos.append(campo)
            self.campos.append(linha_campos)

        self.status = tk.Label(janela, text="Gere um tabuleiro para começar",
                               pady=8)
        self.status.pack()

        legenda = tk.Label(
            janela,
            text="Azul: pistas iniciais    Verde: cores encontradas pelo algoritmo",
            pady=4
        )
        legenda.pack()

        self.gerar(mostrar_aviso=False)

    def mostrar_tabuleiro(self, tabuleiro, eh_novo=False):
        self.tabuleiro_atual = [linha[:] for linha in tabuleiro]
        if eh_novo:
            self.pistas = set()

        for i in range(9):
            for j in range(9):
                campo = self.campos[i][j]
                campo.config(state="normal")
                campo.delete(0, tk.END)

                numero = tabuleiro[i][j]
                if numero != 0:
                    campo.insert(0, str(numero))

                    if eh_novo:
                        self.pistas.add((i, j))

                    cor = "blue" if (i, j) in self.pistas else "green"
                    campo.config(fg=cor, disabledforeground=cor)

                campo.config(state="disabled")

    def gerar(self, mostrar_aviso=True):
        try:
            quantidade = int(self.quantidade.get())
            if not 17 <= quantidade <= 81:
                raise ValueError
        except (ValueError, tk.TclError):
            messagebox.showerror("Valor invalido",
                                 "Escolha uma quantidade entre 17 e 81")
            return

        self.puzzle, self.solucao = gerar_puzzle(quantidade)
        self.mostrar_tabuleiro(self.puzzle, eh_novo=True)

        mensagem = f"Novo tabuleiro gerado com {quantidade} pistas iniciais"
        self.status.config(text=mensagem)

        if mostrar_aviso:
            messagebox.showinfo("Sucesso", mensagem)

    def resolver_sudoku(self):
        if self.puzzle is None:
            return

        tabuleiro = [linha[:] for linha in self.puzzle]
        estatisticas = {"tentativas": 0}

        inicio = time.perf_counter()
        sucesso = colorir_grafo(tabuleiro, estatisticas)
        tempo = time.perf_counter() - inicio

        if sucesso:
            self.mostrar_tabuleiro(tabuleiro, eh_novo=False)
            self.status.config(
                text=f"Colorido em {tempo:.6f}s | "
                     f"Tentativas: {estatisticas['tentativas']}"
            )
        else:
            messagebox.showerror("Erro", "Nao foi encontrada uma solucao")

    def visualizar_grafo(self):
        if self.tabuleiro_atual is None:
            return

        G = nx.Graph()
        posicoes = {}
        cores_nos = []
        rotulos = {}

        paleta = {
            0: "#e0e0e0", 1: "#ff9999", 2: "#66b3ff",
            3: "#99ff99", 4: "#ffcc99", 5: "#c2c2f0",
            6: "#ffb3e6", 7: "#c4e17f", 8: "#76d7c4",
            9: "#f7dc6f"
        }

        for (i, j), vizinhos in GRAFO.items():
            G.add_node((i, j))
            posicoes[(i, j)] = (j, 8 - i)
            valor = self.tabuleiro_atual[i][j]
            cores_nos.append(paleta[valor])
            rotulos[(i, j)] = str(valor) if valor != 0 else ""

            for vizinho in vizinhos:
                G.add_edge((i, j), vizinho)

        plt.figure(figsize=(8, 8))
        nx.draw_networkx_edges(G, posicoes, alpha=0.12, edge_color="gray")
        nx.draw_networkx_nodes(G, posicoes, node_color=cores_nos,
                               node_size=550, edgecolors="black")
        nx.draw_networkx_labels(G, posicoes, labels=rotulos, font_size=10,
                                font_weight="bold")

        plt.title("Representação do Sudoku como Grafo (81 vértices, 810 arestas)")
        plt.axis("off")
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    raiz = tk.Tk()
    app = SudokuApp(raiz)
    raiz.mainloop()
