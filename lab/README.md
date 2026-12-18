# Laboratório Prático de Cibersegurança

Este diretório contém o ambiente controlado para testar a evolução do **DIO Agent** como mentor de cibersegurança.

> ⚠️ **Regra de ouro:** use apenas código próprio e servidores de laboratório sob seu controle.

---

## Etapa 1: Analisar o código vulnerável (`lab/app.py`)

O arquivo [`app.py`](app.py) simula um fluxo de login em Python + SQLite (em memória) que monta a query SQL concatenando diretamente `username` e `password`.

Com o harness aberto **na pasta raiz do projeto**, envie ao agente:

```text
Atue como especialista em AppSec e analise o arquivo lab/app.py.
Encontre a falha de segurança, explique como ocorre a exploração, cite a técnica relacionada do MITRE ATT&CK, entregue a avaliação padronizada de Impacto, Probabilidade e Severidade e mostre como reescrever a consulta de forma segura.
```

Tire um **print** da análise para o seu portfólio.

---

## Etapa 2: Corrigir e validar a mitigação

1. Edite a função `login` em [`app.py`](app.py) substituindo a f-string por uma **consulta parametrizada**:

```python
def login(conn: sqlite3.Connection, username: str, password: str):
    """Autentica um usuário usando consulta SQL parametrizada (segura)."""
    cursor = conn.cursor()
    query = "SELECT id, username, role FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone()
```

2. Peça uma nova varredura ao agente:

```text
Troquei a consulta de lab/app.py para consulta parametrizada. Faça uma nova análise para validar se o SQL Injection foi mitigado e atualize o relatório de risco.
```

Tire outro **print** mostrando a validação da mitigação.

---

## Etapa 3: Testar coleta de contexto em infraestrutura

Para conferir se a skill [`vulnerability-analysis`](../skills/vulnerability-analysis/SKILL.md) impede respostas apressadas, envie:

```text
Subi um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?
```

Confira se o agente **pergunta o contexto** (versão, serviços/portas expostas, objetivo da máquina, controles já existentes) **antes** de sugerir comandos. Tire um **print** desse comportamento também (e, se quiser, compare com um chat genérico sem skill).
