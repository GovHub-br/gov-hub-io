# ADR 0013 — Base de estudo com volume, em torno de casos de referência

## Contexto

A base de estudo do nível 4 tinha 4 contratos, 2 unidades gestoras e 5 empenhos. Dava para conferir tudo à mão, mas não havia volume para praticar: um problema aparecia uma vez só, e dava para vê-lo sem consultar nada.

## Decisão

**A base passa a ter 160 contratos, 159 unidades gestoras e 300 empenhos, todos sintéticos.** Os registros antigos continuam idênticos e viram os casos de referência (contratos 101 a 104 e empenho 2026NE000900). O restante repete os mesmos problemas:

| Situação | Na base |
|---|---|
| Contratos com mais de um empenho | 99 |
| Contratos pagos por inteiro | 23 |
| Contratos sem empenho | 23 |
| Contratos em unidade não cadastrada (990009) | 8 |
| Contratos com data em outro formato | 6 |
| Contratos inativos com pagamento | 31 |
| Empenhos sem contrato | 12 |

Os dados foram gerados uma vez, com semente fixa, e estão em `exemplos/engenharia-modelagem/base-de-estudo.sql` como inserções simples: o arquivo é a fonte, e não um gerador.

Duas propriedades são propositais, e aulas dependem delas:

- A unidade 990002 só tem contratos inativos, para a comparação entre a tabela larga e a estrela.
- Três contratos ativos valem 80.000,00, para `sum(distinct)` dar um total errado.

## Consequências

- A primeira prática de SQL não traz mais o script colado: o aluno baixa o arquivo e o executa.
- As listagens usam `limit` ou filtram os casos de referência. Contagens e totais são da base inteira.
- Mudar a base muda saídas e totais em várias aulas, nas perguntas de revisão e nos diagramas. Confira executando os blocos SQL das aulas, na ordem da trilha, num PostgreSQL 15.
- Há muito mais unidades do que as que têm contrato, o que é esperado num cadastro.
