# Fundamentos de Cibersegurança

Este arquivo reúne os conceitos centrais que o **DIO Agent** usa ao atuar como mentor de cibersegurança e analisar vulnerabilidades.

---

## 1. Vulnerabilidade, Ameaça e Risco

Esses três termos costumam ser confundidos, mas representam peças diferentes do mesmo cenário:

- **Vulnerabilidade:** é uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada.
  - *Exemplo:* montar uma consulta SQL concatenando diretamente o texto digitado pelo usuário.
- **Ameaça:** é qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (um atacante, um script automatizado, um erro operacional).
  - *Exemplo:* um bot ou usuário mal-intencionado enviando entradas manipuladas no formulário de login.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, às pessoas ou aos dados.
  - *Resumo:* sem vulnerabilidade (ou sem exposição/ameaça), o risco diminui drasticamente.

---

## 2. A Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto em segurança avalia quais pilares da informação são afetados:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados tenham acesso à informação.
  - *Quando falha:* vazamento de senhas, dados pessoais, tokens ou registros do banco.
- **Integridade:** garantir que os dados e o comportamento do sistema não sejam alterados de forma indevida ou sem autorização.
  - *Quando falha:* adulteração de registros no banco, bypass de autenticação, alteração de arquivos do servidor.
- **Disponibilidade:** garantir que o sistema e os dados estejam acessíveis para quem precisa, quando precisa.
  - *Quando falha:* derrubada de serviço (DoS), exclusão de tabelas ou travamento da aplicação.

---

## 3. Critérios Padronizados: Impacto, Probabilidade e Severidade

Para comparar vulnerabilidades de forma consistente, use sempre esta referência:

### Impacto (baseado na Tríade CIA)
- **Baixo:** afeta apenas dados públicos ou ambiente isolado sem dados sensíveis; impacto mínimo em C, I ou D.
- **Médio:** exposição limitada de informações internas ou degradação parcial de funcionalidade não crítica.
- **Alto:** acesso indevido a dados sensíveis, bypass de autenticação em funcionalidade relevante ou alteração de dados importantes.
- **Crítico:** comprometimento total do sistema/banco de dados, execução remota de código ou vazamento massivo de credenciais/dados críticos.

### Probabilidade
- **Baixa:** exige condições raras, acesso local privilegiado ou interação complexa difícil de reproduzir.
- **Média:** exige autenticação prévia comum ou conhecimento específico da arquitetura, mas é reproduzível.
- **Alta:** superfície exposta publicamente (como internet ou tela de login), exploração simples e automatizável sem privilégios prévios.

### Severidade Final (Matriz Simplificada)

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo**               | Baixa | Baixa | Média |
| **Médio**               | Baixa | Média | Alta |
| **Alto**                | Média | Alta  | Crítica |
| **Crítico**             | Alta  | Crítica | Crítica |

---

## 4. Boas Práticas Defensivas

1. **Consultas parametrizadas (Prepared Statements):** nunca concatene entrada do usuário em comandos SQL; separe instrução SQL dos dados usando placeholders (`?`, `%s`, etc.).
2. **Validação e sanitização de entrada:** valide tipo, tamanho e formato esperado no back-end antes de processar dados.
3. **Princípio do menor privilégio:** conceda a usuários, contas de banco e processos apenas as permissões mínimas necessárias.
4. **Proteção de credenciais e segredos:** nunca guarde senhas em texto puro (use hashing seguro como Argon2 ou bcrypt) e mantenha chaves fora do código-fonte.
5. **Superfície mínima e hardening:** em servidores, feche portas desnecessárias, mantenha pacotes atualizados, prefira autenticação por chave no SSH e ative firewall.
6. **Validação contínua em laboratório:** após corrigir uma falha, execute novamente os testes de verificação em ambiente isolado para confirmar que o problema foi realmente mitigado.
