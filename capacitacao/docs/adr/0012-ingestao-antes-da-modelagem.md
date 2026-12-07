# ADR 0012 — Ingestão antes de SQL, modelagem e dbt

## Contexto

A trilha de Engenharia de Dados ensinava a modelagem (nível 3) antes da ingestão (nível 4). Num pipeline, a ordem é a contrária: primeiro o dado chega à raw, depois é transformado. O dbt também ficava partido: as aulas de regras no dbt, histórico e entrega, no nível 3, vinham antes da aula que apresenta o dbt e da sua prática, no nível 4.

## Decisão

**Os dois níveis trocam de lugar, e todo o dbt fica no de modelagem.**

- **Nível 3, Ingestão e orquestração** (8 aulas): ingestão, orquestração, cargas e idempotência, coleta em Python, gravação em bancos, Airflow, reprocessamento e a referência de fontes.
- **Nível 4, SQL, modelagem de dados e dbt** (12 aulas): as duas práticas de SQL, planejamento, camadas, granularidade, formas de entrega, **transformação**, **prática de dbt**, regras reutilizáveis, histórico, entrega e a **referência de comandos**.

A explicação de transformação e a prática de dbt entram depois das formas de entrega. As seis primeiras aulas do nível trabalham em SQL, na base de estudo; depois vem o dbt, sobre a coleta do PNCP; e as aulas de histórico e validação retomam a base de estudo. Logo depois da aula de camadas, onde o dbt chegou a ficar, o aluno trocava de base três vezes em poucas aulas (PNCP, estudo, PNCP, estudo).

As duas bases continuam separadas. A de estudo tem de propósito os casos difíceis (contrato sem empenho, empenho sem contrato, soma repetida), e a coleta do PNCP é uma tabela só, sem empenhos.

A referência de comandos cobre Airflow, dbt e banco. Ela vai para o nível 4, quando as três ferramentas já foram usadas, em vez de ser dividida em duas.

## Consequências

- Os caminhos e os IDs das aulas não mudam, então o progresso salvo e as perguntas da revisão continuam valendo.
- Quem concluiu o antigo nível 3 passa a vê-lo como parte do nível 4. Um nível só conta como concluído com todas as aulas feitas, e o nível 4 ganhou três.
- O nível 3 mantém menções curtas ao dbt como ponte para o nível seguinte, por exemplo na DAG diária do dbt, que é um exemplo de agendamento.
- As referências por número nas aulas dos níveis 0 e 5 foram atualizadas. Os ADRs 0008 a 0011 descrevem a numeração da época e não foram reescritos.
