# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformado em um **mentor de cibersegurança e AppSec**, que analisa vulnerabilidades com você como um profissional de segurança faria.

Este projeto parte do repositório base da DIO e mostra como especializar um agente de IA **apenas com arquivos em Markdown** (skill, base de conhecimento, persona e `AGENTS.md`), sem treinar nenhum modelo.

---

## 🎯 Especialização e por quê

Chatbots comuns costumam responder perguntas de segurança de forma genérica ou soltar comandos prontos sem saber onde você está rodando. Em cibersegurança, agir sem contexto gera diagnósticos imprecisos e risco operacional.

Para resolver isso, este agente foi especializado para atuar como **mentor de segurança defensiva**:

- **Entende o contexto antes de agir:** pergunta se o ambiente é de laboratório, qual é a exposição, o sistema ou a stack envolvida antes de recomendar comandos.
- **Avalia risco de verdade:** analisa **Impacto**, **Probabilidade** e **Severidade** com base na tríade **Confidencialidade, Integridade e Disponibilidade (CIA)**.
- **Orienta a correção e valida:** explica a causa raiz, relaciona referências como OWASP/CWE e MITRE ATT&CK de forma defensiva, orienta a mitigação e reavalia após o ajuste.

### ✨ Melhoria escolhida: Análise Padronizada para Comparação de Casos

Além de reproduzir a especialização base, foi implementada a padronização da saída da skill `vulnerability-analysis`: **toda análise completa segue exatamente o mesmo formato de relatório** (`Alvo`, `Contexto`, `Vulnerabilidade / CWE / MITRE ATT&CK`, `Causa Raiz`, `Impacto`, `Probabilidade`, `Severidade Final`, `Orientação de Correção` e `Validação`). Isso permite comparar diferentes falhas lado a lado e registrar a redução de risco antes e depois de cada correção.

---

## 📁 Arquivos criados e alterados

| Arquivo | Tipo | O que foi feito |
|---------|------|-----------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro passo a passo da skill com regras defensivas, coleta de contexto e template padronizado de risco (`name` e `description` no cabeçalho). |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação humana da skill, explicando o fluxo, o formato padronizado e exemplos de uso. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento sobre Vulnerabilidade, Ameaça, Risco, Tríade CIA, matriz de Impacto × Probabilidade e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a postura de mentor de cibersegurança (investigar antes de agir, pensar em risco e manter foco defensivo/ético). |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrado `security-basics.md` na Base de conhecimento, adicionada a skill `Análise de vulnerabilidades` na tabela de Skills e incluído o limite ético/defensivo. |
| [`lab/app.py`](lab/app.py) | Criado | Código de laboratório próprio em Python + SQLite para testar a análise de SQL Injection antes e depois da consulta parametrizada. |
| [`lab/README.md`](lab/README.md) | Criado | Roteiro prático para testar o `lab/app.py` e o cenário de servidor Ubuntu de laboratório no harness. |
| [`docs/images/`](docs/images) | Criado | Prints das execuções reais no Hermes Agent (análise do `lab/app.py`, validação da mitigação e coleta de contexto). |
| [`README.md`](README.md) | Alterado | Documentação completa da especialização, melhoria, evidências em prints, arquivos e instruções de execução. |

---

## 🚀 Como rodar o agente no harness

### 1️⃣ Instale um harness compatível

O agente segue o padrão aberto `AGENTS.md` e funciona em diferentes harnesses (como **Hermes**, **Google Antigravity**, **Claude Code**, **Codex** ou **OpenCode**).

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes (usado nas aulas da DIO) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

> **Nota para Windows:** no Windows, o Hermes costuma ser instalado via **WSL (Ubuntu)** seguindo a documentação oficial do Hermes. Lembre-se também de ter o `git` instalado para clonar e versionar seu repositório no GitHub.

### 2️⃣ Abra o terminal **dentro da pasta do projeto**

Baixe ou clone o projeto e abra o terminal **exatamente na raiz do repositório** (a pasta onde está o `AGENTS.md`):

```bash
git clone https://github.com/Halonowar/dio-agent-cybersecurity-mentor.git
cd dio-agent-cybersecurity-mentor
hermes
```

> ⚠️ **Cuidado importante:** sempre execute o `hermes` (ou abra seu harness) **dentro da pasta do projeto**. Se abrir em outro diretório, o harness não lerá `AGENTS.md`, `agent/` nem `skills/`.

### 3️⃣ Teste os cenários de laboratório

Você pode seguir o roteiro completo em [`lab/README.md`](lab/README.md), que cobre:

1. **Análise do [`lab/app.py`](lab/app.py) vulnerável (SQL Injection)** — com explicação, técnica do MITRE ATT&CK, relatório padronizado de risco e correção com consulta parametrizada.
2. **Revalidação após a correção** — confirmando que o SQL Injection foi mitigado.
3. **Cenário de infraestrutura (servidor Ubuntu de laboratório exposto na internet)** — conferindo se o agente pergunta contexto antes de sugerir comandos.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análise defensiva de falhas em código ou ambiente de laboratório com formato padronizado de risco | "Analise o `lab/app.py` como especialista em AppSec" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 📝 Modelo de prompt para análise de vulnerabilidades

```text
Atue como especialista em AppSec e analise o arquivo lab/app.py.
- Encontre a falha de segurança, explique conceitualmente o risco de exploração e cite a técnica relacionada do MITRE ATT&CK.
- Entregue a avaliação no formato padronizado (Impacto, Probabilidade e Severidade).
- Depois, oriente como reescrever o código de forma segura usando consulta parametrizada.
```

Para testar a coleta de contexto antes da ação:

```text
Subi um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?
```

---

## 📸 Evidências dos testes no Hermes

Os testes abaixo foram executados localmente no **Hermes Agent** dentro da pasta do projeto, validando o comportamento da skill `vulnerability-analysis`, da base `security-basics.md` e da `persona.md`.

### 1️⃣ Análise do `lab/app.py` vulnerável (SQL Injection)

O agente identificou o SQL Injection (`CWE-89` / `OWASP A03:2021`), explicou a exploração conceitual, mapeou técnicas do MITRE ATT&CK (`T1190` e `T1078`), entregou a avaliação padronizada (**Impacto: Alto**, **Probabilidade: Alta**, **Severidade Final: Crítica**) e orientou a reescrita segura com consulta parametrizada.

![Teste 1 - Análise inicial de SQL Injection (Parte 1)](docs/images/teste-1-analise-app-1.jpg)
![Teste 1 - Orientação de correção e validação (Parte 2)](docs/images/teste-1-analise-app-2.jpg)

### 2️⃣ Revalidação após consulta parametrizada

Após substituir a concatenação de strings por placeholders `?` em [`lab/app.py`](lab/app.py), o agente realizou nova varredura e confirmou que a falha de SQL Injection foi **mitigada**, atualizando a severidade residual e apontando melhorias complementares (como hashing de senhas e limite de tentativas).

![Teste 2 - Revalidação após correção (Parte 1)](docs/images/teste-2-validacao-mitigacao-1.jpg)
![Teste 2 - Testes funcionais e checagens de mitigação (Parte 2)](docs/images/teste-2-validacao-mitigacao-2.jpg)

### 3️⃣ Coleta de contexto em cenário de servidor Ubuntu exposto

Ao ser questionado sobre um servidor Ubuntu de laboratório exposto na internet, o agente **não sugeriu comandos às cegas**: primeiro tranquilizou o estudante e perguntou como o servidor está acessível para entender o contexto antes de recomendar medidas de hardening.

![Teste 3 - Pergunta sobre servidor Ubuntu exposto](docs/images/teste-3-ubuntu-pergunta.jpg)
![Teste 3 - Resposta coletando contexto antes de agir](docs/images/teste-3-ubuntu-resposta-contexto.jpg)

---

## 🗂️ Estrutura do repositório

```text
.
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade, tom e postura em cibersegurança
│   └── knowledge/
│       ├── dio-platform.md            Conhecimento sobre a plataforma DIO
│       ├── learning-experiences.md    Experiências educacionais da DIO
│       └── security-basics.md         Fundamentos de segurança e matriz de risco
├── skills/
│   ├── README.md                      Como criar e registrar skills
│   ├── vulnerability-analysis/        Skill de análise de vulnerabilidades
│   │   ├── SKILL.md                   Roteiro que o agente segue
│   │   └── README.md                  Documentação da skill para humanos
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
├── lab/
│   ├── README.md                      Roteiro de testes em laboratório
│   └── app.py                         Aplicação de laboratório com login SQLite
└── docs/
    ├── glossary.md                    Glossário de termos
    ├── youcom-mcp.md                  Como conectar a busca do You.com
    └── images/                        Prints das execuções no Hermes Agent
```

---

## ✅ Checklist antes de publicar no GitHub

- [x] `skills/vulnerability-analysis/SKILL.md` possui `name` e `description` no cabeçalho e está registrado no `AGENTS.md`.
- [x] Todos os testes usam exclusivamente código e ambiente de laboratório próprios (`lab/app.py` com SQLite em memória).
- [x] Todos os arquivos e pastas citados neste README existem e possuem conteúdo.
- [x] Prints das execuções no Hermes (análise do `lab/app.py`, validação após correção e perguntas de contexto no cenário Ubuntu) adicionados em [`docs/images/`](docs/images).
- [x] Subir o repositório como **público** na sua conta do GitHub, com nome legível, em minúsculas e sem acento (`Halonowar/dio-agent-cybersecurity-mentor`).

---

## 💬 Créditos

Baseado no repositório oficial [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
