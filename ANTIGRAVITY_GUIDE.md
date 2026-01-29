# Guia do Antigravity para o Sistema Multiagente Cursor

Este projeto foi adaptado para funcionar perfeitamente com o Antigravity. Ele aproveita **Workflows** para integrar seus Agentes, Skills e Scripts existentes.

## Workflows Disponíveis

O Antigravity usa workflows definidos em `.agent/workflows`. Você pode acioná-los usando linguagem natural ou pelo nome do arquivo.

| Workflow | Descrição | Exemplo de Comando |
|----------|-----------|--------------------|
| **Carregar Agente** | Carrega uma persona de agente específica de `core/agents/`. | "Carregar Assistente de Trabalho" |
| **Carregar Skill** | Carrega uma skill específica de `skills/`. | "Carregar Skill FastAPI" |
| **Daily Standup** | Executa o script de standup diário. | "Rodar daily standup" |
| **Status do Projeto** | Verifica o status de todos os projetos. | "Verificar status do projeto" |
| **Gerenciar Git** | Gerencia repositórios git. | "Gerenciar git" ou "Git status" |

## Como Funciona

### Agentes e Skills
Quando você executa "Carregar Agente" ou "Carregar Skill", o Antigravity irá:
1. Listar as opções disponíveis.
2. Ler o arquivo selecionado para o contexto atual.
3. Adotar a persona ou aplicar as regras da skill definidas naquele arquivo.

### Scripts
Workflows como "Daily Standup" e "Status do Projeto" executam diretamente seus scripts Python existentes encontrados em `core/scripts/` ou `scripts/`. Isso garante que você esteja sempre usando a única fonte de verdade para suas automações.

## Estrutura de Diretórios
- `.agent/workflows/`: Contém as definições de workflow do Antigravity.
- `core/agents/`: Suas personas de agente existentes (arquivos `.mdc`).
- `skills/`: Sua biblioteca de skills existente.
- `scripts/`: Seus scripts utilitários existentes.
