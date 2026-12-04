# Atividade – Problema Real: achar a versão que introduziu um bug com busca binária

**Problema real:** descobrir em qual versão (commit) de um programa um bug apareceu pela primeira vez, testando o menor número possível de versões (o que faz o comando `git bisect`).
**Algoritmo:** busca binária sobre uma condição monotônica (versões boas, depois versões com bug).
**Complexidade:** O(log n) testes de tempo e O(1) de memória, contra O(n) da busca linear.

## Arquivos

- `Atividade_Busca_Binaria_Bug.pdf` – documento de 3 páginas (também em `.docx`): o problema, a solução, o trecho do algoritmo e a análise Big-O
- `busca_binaria_bug.py` – implementação completa, com o exemplo do documento

## Como executar

```
python busca_binaria_bug.py
```

Saída esperada:

```
Versões testadas: 1.7 -> 1.11 -> 1.9 -> 1.10
Primeira versão com o bug: 1.11 (4 testes)
Conferência com busca linear: OK
```
