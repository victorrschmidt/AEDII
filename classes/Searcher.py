from .Hashmap import Hashmap
from .Trie import Trie
import os

# Classe Searcher
class Searcher:
    def __init__(self, expected_key_amount: int):
        self.hashmap = Hashmap(expected_key_amount)
        self.trie = Trie()
        self.body_list = []

    # Limpa o console
    def __clear_console(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")

    # Remove um corpo celeste do Searcher
    def __delete(self, key: str) -> None:
        if self.hashmap.get(key) is not None:
            self.hashmap.delete(key)
            self.trie.delete(key)
            print(f"Corpo celeste '{key}' removido.")
        else:
            print(f"Corpo celeste '{key}' não encontrado.")

    # Mostra os corpos celestes que possuem o prefixo passado como parâmetro
    def __filter(self, preffix: str) -> None:
        bodies = self.trie.get_words(preffix)
        if not bodies:
            print("Nenhum corpo celeste encontrado.")
            return
        print(f"Foram encontrados {len(bodies)} corpo(s) celeste(s):")
        for body in bodies:
            print(body)

    # Mostra as informações de um corpo celeste
    def __search(self, name: str) -> None:
        body = self.hashmap.get(name)
        if body is None:
            print(f"Corpo celeste '{name}' não encontrado.")
            return
        body.debug()

    # Lê um inteiro no intervalo [mn, mx]
    def __readint(self, mn: int, mx: int) -> int:
        while True:
            n = int(input())
            if mn <= n <= mx:
                return n
            print("Erro. Digite uma opção válida.")

    # Define um conjunto de corpos cujo potencial é máximo para um determinado orçamento
    def __knapsack_calc(self, budget: int) -> None:
        n = len(self.body_list)
        dp = [0] * (budget + 1)
        selected = [[False] * (budget + 1) for _ in range(n)]
        for i in range(n):
            potential = self.body_list[i].potential
            for j in range(budget, potential - 1, -1):
                if dp[j - potential] + potential > dp[j]:
                    dp[j] = dp[j - potential] + potential
                    selected[i][j] = True
        used = []
        remaining = budget
        for i in range(n - 1, -1, -1):
            if selected[i][remaining]:
                used.append(self.body_list[i])
                remaining -= self.body_list[i].potential
        used = sorted([(body.id, body.potential) for body in used], key=lambda body: body[1])
        print("Sugestão de exploração que maximiza os custos:")
        for id, potential in used:
            print(f"-> {id}: +{potential}")
        print(f"Custo total da viagem: {budget - remaining}")

    # Insere um corpo celeste no Searcher
    def insert(self, key: str, value: dict) -> None:
        self.hashmap.insert(key, value)
        self.trie.insert(key)
        self.body_list.append(self.hashmap.get(key))

    # Roda o programa
    def run(self) -> None:
        while True:
            print("Operações:")
            print("1 - Mostrar todos os corpos celestes")
            print("2 - Filtrar corpos celestes por prefixo")
            print("3 - Mostrar informações de corpo celeste")
            print("4 - Deletar corpo celeste")
            print("5 - Programar exploração de potencial máximo")
            print("6 - Sair")
            option = self.__readint(1, 6)
            self.__clear_console()
            match option:
                case 1:
                    print("Corpos celestes:")
                    for word in self.trie.get_all_words():
                        print(word)
                case 2:
                    preffix = input("Digite o prefixo do corpo celeste: ")
                    self.__filter(preffix)
                case 3:
                    name = input("Digite o nome do corpo celeste: ")
                    self.__search(name)
                case 4:
                    name = input("Digite o nome do corpo celeste: ")
                    self.__delete(name)
                case 5:
                    print("Digite o valor do orçamento da missão (entre 1 e 800.000): ", end='')
                    budget = self.__readint(1, 800_000)
                    self.__knapsack_calc(budget)
                case _:
                    break
            print('-' * 42)
        print("Encerrando o programa...")
