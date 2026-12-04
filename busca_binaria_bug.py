"""
Problema: descobrir em qual versão de um programa um bug apareceu pela
primeira vez (o que faz o comando `git bisect`).

Algoritmo: busca binária sobre uma condição monotônica
(versões boas ... boas | ruins ... ruins).
Complexidade: O(log n) testes e O(1) de memória.
"""


def primeira_versao_com_bug(versoes, tem_bug):
    """Retorna o índice da primeira versão em que tem_bug(versao) é True.

    versoes: lista em ordem cronológica. A primeira é sabidamente boa e a
             última sabidamente tem o bug.
    tem_bug: função que testa uma versão (compila, roda os testes...)
             e devolve True se o bug aparece nela.
    """
    boa = 0                       # índice de uma versão que funciona
    ruim = len(versoes) - 1       # índice de uma versão com o bug

    while ruim - boa > 1:         # ainda há versões não testadas no meio
        meio = (boa + ruim) // 2
        if tem_bug(versoes[meio]):
            ruim = meio           # o bug já existia: está em meio ou antes
        else:
            boa = meio            # ainda funcionava: o bug veio depois
    return ruim                   # boa e ruim são vizinhas


if __name__ == "__main__":
    # 16 versões do aplicativo; o bug entrou na versão 1.11
    versoes = [f"1.{i}" for i in range(16)]
    testadas = []

    def tem_bug(versao):
        testadas.append(versao)
        numero = int(versao.split(".")[1])
        return numero >= 11       # simula o resultado da bateria de testes

    i = primeira_versao_com_bug(versoes, tem_bug)
    print("Versões testadas:", " -> ".join(testadas))
    print(f"Primeira versão com o bug: {versoes[i]} ({len(testadas)} testes)")

    # Conferência: a busca binária concorda com a busca linear
    for bug in range(1, 200):
        lista = list(range(200))
        assert primeira_versao_com_bug(lista, lambda v: v >= bug) == bug
    print("Conferência com busca linear: OK")
