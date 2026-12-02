# Trabalho de Algoritmos e Estruturas de Dados II

## Autor
Victor Rodrigues Schmidt.

## Resumo
Este repósitorio tem como objetivo armazenar os arquivos do trabalho de
Algoritmos e Estruturas de Dados II. O programa baseia-se em extrair dados de
corpos celestes presentes em uma API, e partir disso, inserir os dados em
estruturas de dados denominadas Hashmap e Trie.

## Atributos para modelagem
Os atributos relevantes de cada planeta, que são considerados na hora do
armazenamento são:

- ID
- Nome
- Massa
- Volume
- Densidade
- Gravidade
- Raio
- Temperatura
- Tipo
- Potencial exploratório*
- Posição*

*Trata-se de um atributo fictício, cuja definição será especificada mais para
frente.

## Estruturas
As estruturas de Hashmap e Trie possuem operações de inserção, busca e remoção
de elementos, além de possuírem em suas estruturas internas um log responsável
por registrar todas as operações e estatísticas de uso. O programa também conta
com um módulo que implementa o algoritmo de Huffman, responsável por compactar
as informações da API em um arquivo de texto.

## Algoritmo de programação dinâmica
Dentre as funcionalidades do programa, inclui a de calcular o máximo potencial
exploratório que pode ser acumulado dado um determinado orçamento. Cada corpo
celeste possui como atributo o potencial exploratório, definido como:

$$P = \frac{R}{G \cdot T}$$

- P: Potencial exploratório
- R: Raio
- G: Gravidade
- T: Temperatura

O algoritmo funciona da seguinte forma: Dado um orçamento X, o programa
seleciona um conjunto de corpos celestes tal que a soma dos potenciais
exploratórios de cada corpo é máxima e menor ou igual a X. O algoritmo trata-se
de um Knapsack 0/1, que utiliza programação dinâmica.

## Algoritmos de grafos
Cada corpo celeste possui uma posição no espaço, com coordenadas X, Y e Z. A
partir dessa definição, o programa monta um grafo bidirecional onde o peso da
aresta é a distância euclidiana entre os dois corpos. Para determinar se existe
uma aresta entre um par de corpos celestes, a distância euclidiana deve ser
menor ou igual a 4000 (valor padrão, que pode ser alterado).

Obs: Quando um corpo celeste é removido pelo usuário, o grafo é reconfigurado
para se adequar à ausência do corpo celste removido.

### Algoritmo de Dijkstra
Uma das funcionalidades é a de calcular a distância (definida, de forma lúdica,
em anos-luz) entre dois corpos celestes. O cálculo é feito através do algoritmo
de Dijkstra.

### Algoritmo de Prim
Outra funcionalidade é a de calcular o peso da menor árvore geradora (Minimum
Spanning Tree) do grafo. O cálculo é feito através do algoritmo de Prim.

## Funcionalidades
As funcionalidades presentes no programa são:
- Exibir todos os nomes dos corpos celestes presentes na memória.
- Filtrar corpos celestes por nome a partir de um prefixo informado.
- Exibir todas as informações de um corpo celeste informado.
- Remover um corpo celeste da memória.
- Calcular o potencial máximo de exploração dado um orçamento específico.
- Calcular o menor caminho entre dois corpos celestes.
- Exibir o custo total da menor árvore geradora dos corpos celestes.

## API

### Sobre
A API utilizada para o trabalho é a _The Solar System OpenData_, que contém
informações sobre corpos celestes.

### Link (acessado em 28/09/2026)
https://api.le-systeme-solaire.net

### Endpoint
O módulo da API resgata todos os corpos celestes presentes na API
(cerca de 550 corpos), através da requisição:

https://api.le-systeme-solaire.net/rest/bodies

### Retorno da API
A API retorna um objeto JSON, que contém um array de todos os corpos celestes
presentes na base de dados. Exemplo de um corpo celeste:

```javascript
{
    "id": "skathi",
    "name": "Skathi",
    "englishName": "Skathi",
    "isPlanet": false,
    "moons": null,
    "semimajorAxis": 15541000,
    "perihelion": 0,
    "aphelion": 0,
    "eccentricity": 0.27,
    "inclination": 148.5,
    "mass": {
        "massValue": 3.5,
        "massExponent": 14
    },
    "vol": null,
    "density": 2.3,
    "gravity": 0.0,
    "escape": 0.0,
    "meanRadius": 3.0,
    "equaRadius": 4.0,
    "polarRadius": 0.0,
    "flattening": 0.0,
    "dimension": "",
    "sideralOrbit": 728.2,
    "sideralRotation": 0.0,
    "aroundPlanet": {
        "planet": "saturne",
        "rel": "https://api.le-systeme-solaire.net/rest/bodies/saturne"
    },
    "discoveredBy": "John J. Kavelaars, Brett J. Gladman",
    "discoveryDate": "23/09/2000",
    "alternativeName": "S/2000 S 8",
    "axialTilt": 0,
    "avgTemp": 0,
    "mainAnomaly": 0.0,
    "argPeriapsis": 0.0,
    "longAscNode": 0.0,
    "bodyType": "Moon",
    "rel": "https://api.le-systeme-solaire.net/rest/bodies/skathi"
}
```

## Utilização
É necessário possuir o Python 3.11 ou superior.

### Instale o projeto
```cmd
git clone https://github.com/victorrschmidt/AEDII.git
```

### Executar

#### Chamada da API
Para fazer a chamada da API durante a execução, mude a variável:
```python
RETRIEVE_FROM_API = False
```

para

```python
RETRIEVE_FROM_API = True
```

#### Codificação da API
Para fazer a codificação dos dados da API, mude a variável:
```python
APPLY_HUFFMAN = False
```

para

```python
APPLY_HUFFMAN = True
```

### Distância máxima entre nós
A distância máxima entre dois corpos celestes para que haja uma aresta é
definida pela variável:

```python
MAX_NODE_DIST = 4000
```

seu valor pode ser alterado, para assim obter diferentes configurações de grafo.

#### Executar no Windows
```cmd
py main.py
```

#### Executar no Linux
```cmd
python3 main.py
```
