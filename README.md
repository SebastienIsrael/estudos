# Meus estudos

Repositório onde acompanho meu progresso nos estudos de programação e tecnologia.
Aqui ficam exercícios, projetos e anotações, organizados por assunto.

## Estrutura

```text
estudos/
├── python/                             # exercícios e projetos de Python
│   ├── algoritmos/                     # ordenação, busca e problemas clássicos
│   ├── class-and-object/               # orientação a objetos
│   ├── dicionaries-and-set/            # dicionários e conjuntos
│   └── estruturas-de-dados-lineares/   # lista ligada, tabela hash, etc.
└── sql/                                # exercícios de SQL (consultas, modelagem)
```

## Como navegar

- Cada pasta dentro de `python/` representa um tema; dentro dela, cada subpasta é um exercício ou projeto.
- Convenção de nomes: pastas em `kebab-case` (`binary-search/`) e arquivos Python em `snake_case` (`merge_sort.py`).
- Para executar um exercício a partir da raiz do repositório:

```powershell
python python/algoritmos/merge-sort/merge_sort.py
```

## Como adicionar conteúdo

1. Crie uma pasta em `python/` ou `sql/` usando `kebab-case`.
2. Adicione o arquivo com a solução (`.py` para Python, `.sql` para SQL).
3. Rode `git add .`, `git commit -m "descreva o exercício"` e `git push`.

O histórico dos exercícios de Python foi mantido: o conteúdo original foi movido para `python/` com `git mv`.
