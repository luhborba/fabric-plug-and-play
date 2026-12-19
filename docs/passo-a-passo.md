# Passo a passo: do zero ao primeiro resultado

Ao final deste guia, você conversa com o Claude Code e ele lista, explica e cria itens no seu Microsoft Fabric, sempre pedindo a sua aprovação antes de criar algo.

- **Tempo:** 20 a 30 minutos
- **Precisa:** uma conta de trabalho ou escola com acesso ao Fabric. Conta pessoal (Outlook, Hotmail) não funciona.
- **Sistema:** Windows, macOS ou Linux

---

## 1. Instale as ferramentas

| Ferramenta | Para quê | Onde baixar | Para conferir |
| --- | --- | --- | --- |
| Claude Code | O agente de IA | https://code.claude.com | `claude --version` |
| Azure CLI | Fazer login no Fabric | https://learn.microsoft.com/cli/azure/install-azure-cli | `az version` |
| Node.js LTS | Rodar o Fabric MCP local | https://nodejs.org | `node --version` |

Depois de instalar, **feche e abra o terminal** para os comandos serem reconhecidos.

---

## 2. Tenha um workspace com capacidade

1. Acesse https://app.fabric.microsoft.com.
2. Crie um workspace para testar, por exemplo `Meu Lab Fabric`.
3. Em **Workspace settings > License info**, confirme que ele está em capacidade **Trial** ou **Fabric (F)**.

Sem capacidade, o Fabric não cria Lakehouse. Se você não tem, ative o [trial gratuito do Fabric](https://learn.microsoft.com/fabric/fundamentals/fabric-trial).

---

## 3. Faça login

```bash
az login --allow-no-subscriptions
```

Vai abrir o navegador: entre com a conta que acessa o Fabric. Se você tem mais de um tenant, use:

```bash
az login --tenant <tenant-id> --allow-no-subscriptions
```

Teste se o login serve para o Fabric (o comando mostra só a validade, nunca o token):

```bash
az account get-access-token --resource https://api.fabric.microsoft.com --query expiresOn -o tsv
```

- **Apareceu uma data:** pronto.
- **Deu erro:** o login não funcionou. Veja a seção [Problemas comuns](#7-problemas-comuns).

---

## 4. Instale o kit

```bash
claude plugin marketplace add microsoft/skills-for-fabric
claude plugin marketplace add luhborba/fabric-plug-and-play
claude plugin install fabric-kit@fabric-plug-and-play
```

Isso instala:

- as **Fabric Skills** oficiais da Microsoft, que ensinam a IA a trabalhar no Fabric;
- os **MCPs essenciais**, que deixam a IA agir no Fabric: Core, Fabric MCP local e Eventhouse.

---

## 5. Confira se está funcionando

Abra o Claude Code:

```bash
claude
```

Dentro dele, digite:

```text
/mcp
```

Procure `fabric-core`, `fabric-local` e `fabric-eventhouse`. Os três precisam aparecer **conectados**. Depois rode a checagem completa:

```text
/fabric-kit:fabric-check
```

Ela confere login, token, Node e MCPs e diz o que falta. Os avisos de **uv** e **.NET** podem ser ignorados: eles só servem para os plugins opcionais.

---

## 6. Primeiros usos

Copie e cole os prompts no Claude Code. Troque `Meu Lab Fabric` pelo nome do seu workspace.

### 6.1 Ver o que você tem

```text
Liste os meus workspaces no Fabric e os itens do workspace Meu Lab Fabric.
```

A IA usa o MCP `fabric-core` e só enxerga o que o seu usuário já pode ver.

### 6.2 Pedir uma recomendação

```text
Sem criar nada: qual arquitetura você recomenda para levar vendas de um CSV até um relatório no Power BI, dentro do Fabric? Responda em até 6 linhas.
```

A resposta vem das Fabric Skills, com as boas práticas da Microsoft.

### 6.3 Criar uma arquitetura medalhão

```text
/fabric-kit:fabric-demo Meu Lab Fabric
```

1. A IA mostra uma tabela com o que vai criar: `demo_bronze`, `demo_silver`, `demo_gold` e um notebook.
2. Ela **para e espera** a sua aprovação. Nada é criado antes disso.
3. Se estiver de acordo, responda:

```text
ok, pode criar
```

4. Abra o workspace no portal do Fabric e atualize a página: os itens estão lá.

### 6.4 Continuar daqui

Alguns pedidos para seguir explorando:

```text
Explique o que cada item demo_ faz e qual seria o próximo passo para carregar dados no demo_bronze.
```

```text
Quanto de capacidade essa arquitetura consumiria para 10 GB de dados por dia? Use a skill de estimativa de custo.
```

---

## 7. Problemas comuns

| O que aparece | Causa provável | Como resolver |
| --- | --- | --- |
| `az: command not found` ou `claude: command not found` | Terminal aberto antes da instalação | Feche e abra o terminal |
| Erro de autenticação ou "dynamic client registration" | Login expirou ou não foi feito | Rode `az login` e reabra o Claude Code. Dentro dele, `! az login` também funciona |
| Login funciona, mas o token do Fabric dá erro | Conta pessoal ou tenant errado | Use a conta de trabalho ou escola com `az login --tenant <tenant-id>` |
| `fabric-core` não aparece em `/mcp` | Plugin não carregou | Saia com `/exit` e abra `claude` de novo. Se continuar, rode `claude plugin install fabric-kit@fabric-plug-and-play` outra vez |
| `fabric-local` com erro | Node.js ausente ou antigo | Instale o Node.js LTS e reabra o terminal |
| Erro ao criar Lakehouse | Workspace sem capacidade | Coloque o workspace em Trial ou F (passo 2) |
| "Já existe um item com esse nome" | Você rodou a demo antes | Peça: `use o prefixo demo2_ em vez de demo_` |
| Usa WSL ou container | O login do Windows não vale lá dentro | Rode `az login` dentro do WSL ou do container |

Se nada disso resolver, rode `/fabric-kit:fabric-check` e abra uma [issue](https://github.com/luhborba/fabric-plug-and-play/issues) com o resultado. Não cole tokens.

---

## 8. Limpeza

Para apagar o que a demo criou, o caminho mais simples é pelo portal do Fabric: selecione os itens `demo_*` e exclua. Se preferir pedir à IA:

```text
Liste os itens demo_ do workspace Meu Lab Fabric e apague, pedindo minha confirmação item por item.
```

---

## Próximos passos

- **Mais MCPs:** Activator, Data agent, Ontology e outros estão no [README](../README.md#os-13-mcps-e-o-que-cada-um-precisa), com o que cada um precisa.
- **Claude Desktop ou navegador:** veja o [guia para Desktop e navegador](guia-claude-desktop-e-web.md).
