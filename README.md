# Atividade 4: Sudoku

**Nome:** ________________________________________  
**Data:** ________________________________________

## Introdução – Conhecendo o Desafio

Segundo a Wikipédia, o Sudoku, por vezes escrito Su Doku, é um jogo baseado na colocação lógica de números. O objetivo do jogo é a colocação de números de 1 a 9 em cada uma das células vazias em uma grade de $9 \times 9$, constituída por $3 \times 3$ subgrades chamadas regiões. O quebra-cabeça contém algumas pistas iniciais, que são números inseridos em algumas células, de maneira a permitir uma indução ou dedução dos números em células que estejam vazias. Cada coluna, linha e região só pode ter um número de 1 a 9. Resolver o problema requer apenas raciocínio lógico e algum tempo. Os problemas são normalmente classificados em relação à sua dificuldade. O aspecto do sudoku lembra outros quebra-cabeças de jornal.

| 5 | 3 |   |   | 7 |   |   |   |   |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **6** |   |   | **1** | **9** | **5** |   |   |   |
|   | **9** | **8** |   |   |   |   | **6** |   |
| **8** |   |   |   | **6** |   |   |   | **3** |
| **4** |   |   | **8** |   | **3** |   |   | **1** |
| **7** |   |   |   | **2** |   |   |   | **6** |
|   | **6** |   |   |   |   | **2** | **8** |   |
|   |   |   | **4** | **1** | **9** |   |   | **5** |
|   |   |   |   | **8** |   |   | **7** | **9** |

*Figure 1: Um exemplo de um jogo de Sudoku*

Em 2012, um grupo de pesquisadores demonstrou que um Sudoku $9 \times 9$ precisa ter pelo menos 17 pistas para garantir uma única solução. Para chegar a esse resultado, eles usaram supercomputadores e técnicas avançadas de matemática para analisar todos os possíveis quebra-cabeças com apenas 16 números preenchidos e mostraram que nenhum deles funciona sem gerar múltiplas soluções. Em outras palavras, 16 pistas nunca são suficientes, e 17 é realmente o mínimo absoluto para começar um Sudoku válido e único. Além disso, Sudokus com 17 pistas, embora sejam possíveis, são extremamente raros e muito mais difíceis de resolver, pois cada número dado é essencial e qualquer avanço no jogo exige um raciocínio mais profundo e preciso.

## Modelagem Matemática

Um Sudoku $9 \times 9$ pode ser representado por um grafo $G = (V, E)$, no qual:

* Cada célula do tabuleiro representa um vértice, totalizando 81 vértices;
* Dois vértices são adjacentes quando as células correspondentes pertencem à mesma linha, à mesma coluna ou ao mesmo bloco $3 \times 3$;
* Os números de 1 a 9 representam as nove cores disponíveis;
* As pistas iniciais representam vértices previamente coloridos, cujas cores não podem ser alteradas.

Resolver o Sudoku consiste em encontrar uma coloração própria do grafo, utilizando nove cores e respeitando as cores inicialmente atribuídas aos vértices.

## Resolução de Sudoku a Coloração de Grafos

O programa deverá gerar uma matriz $9 \times 9$, contendo uma quantidade de pistas definida pelo usuário. As demais células deverão ser preenchidas com zeros, indicando células vazias. As pistas deverão ser distribuídas de forma aleatória, respeitando as regras do Sudoku e garantindo que o tabuleiro gerado possua pelo menos uma solução válida.

Na sequência, deverá ser implementado um algoritmo de coloração de grafos capaz de atribuir cores aos vértices ainda não coloridos, respeitando as relações de adjacência e mantendo as cores dos vértices previamente coloridos. A solução deverá resultar em um tabuleiro completo e válido. A escolha do algoritmo de coloração, bem como das estratégias e heurísticas utilizadas, ficará a critério dos estudantes.

## O Produto Final

Cada aluno ou grupo deverá desenvolver um produto computacional funcional, com interface gráfica acessível tanto pelo computador quanto pelo celular.

O produto deverá permitir que:

* O usuário escolha a quantidade de pistas iniciais, entre 17 e 81;
* Ao clicar em um botão, seja gerado um tabuleiro válido, com a quantidade de pistas escolhida e distribuídas aleatoriamente;
* Ao clicar em um botão de resolução, as células vazias sejam preenchidas por meio de um algoritmo de coloração de grafos;
* As pistas iniciais e os números encontrados pelo algoritmo sejam apresentados de forma visualmente distinta;
* O tempo de execução do algoritmo seja apresentado ao usuário;
* O usuário possa gerar novos tabuleiros e realizar novas simulações.

A interface gráfica, a linguagem visual e as funcionalidades adicionais ficarão a critério dos estudantes.

## Funcionalidades Adicionais

Os estudantes poderão, de forma opcional, incorporar outras funcionalidades ao produto, tais como:

* Visualização do processo de coloração;
* Representação gráfica dos vértices e arestas;
* Contagem de tentativas realizadas pelo algoritmo;
* Verificação da unicidade da solução;
* Possibilidade de o usuário resolver manualmente o Sudoku;
* Comparação entre diferentes algoritmos ou heurísticas de coloração.

## Entrega

Cada aluno ou grupo deverá entregar:

* O produto computacional funcional, por meio de um link de acesso ou arquivo executável;
* O código-fonte desenvolvido;
* Um breve relatório explicando como o Sudoku foi representado por meio da Teoria dos Grafos, qual algoritmo de coloração foi utilizado e como foi realizada a validação da solução.

O produto será avaliado considerando seu funcionamento, a aplicação dos conceitos matemáticos, a implementação computacional, a interface gráfica e a criatividade dos estudantes. A ideia é transformar o que foi programado em uma imagem bonita, clara e bem organizada, usando ferramentas, como, por exemplo, NetworkX, Matplotlib, PyVis ou Graphviz.

Vale mostrar como os nós se conectam, como as cores ou pesos aparecem no problema e qualquer detalhe que ajude a entender melhor o algoritmo. É uma chance de ir além do básico e mostrar criatividade, cuidado e compreensão profunda do que foi feito. **Seja criativo!!!**
