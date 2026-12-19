---
name: fabric-workspace
description: Cria um workspace no Microsoft Fabric já atribuído a uma capacidade, usando o MCP fabric-core. Use quando o usuário pedir para criar ou preparar um workspace, ou quando a demo precisar de um workspace que não existe.
argument-hint: "[nome do workspace]"
---

# Criar um workspace no Fabric com capacidade

Cria o workspace pelo MCP `fabric-core` (ferramentas `list_workspaces`, `list_capacities`, `create_workspace`, `get_workspace`). O workspace precisa de capacidade para receber Lakehouse e notebooks.

## Regras

- **Nada é criado sem o "ok" do usuário.** Mostre o plano e espere a confirmação.
- Não altere nem apague workspaces existentes.
- Não tente ativar trial nem mudar configurações de tenant: isso é feito pelo usuário ou pelo admin no portal.

## Passo a passo

1. **Nome**: use `$ARGUMENTS`; se vier vazio, sugira `Meu Lab Fabric` e pergunte. Com `list_workspaces`, confira se o nome já existe. Se existir, avise e pergunte se o usuário quer usar o existente ou outro nome.

2. **Capacidade**: rode `list_capacities` e mostre uma tabela com nome, SKU, região e estado. Considere só as de estado `Active`.
   - **Uma capacidade**: proponha essa.
   - **Várias**: pergunte qual usar. Sugira a de menor SKU ou a trial, para não pesar em capacidade de produção.
   - **Nenhuma**: pare e explique em poucas linhas:
     - Para quem não tem capacidade, o caminho é o trial gratuito: no portal do Fabric (https://app.fabric.microsoft.com), clicar na foto de perfil > **Start trial** (ou **Free trial**). Depois, rodar este comando de novo.
     - Numa empresa com capacidade paga, o usuário precisa ser **Contributor** ou **Admin** da capacidade; quem concede é o admin da capacidade.

3. **Plano**: mostre e espere o "ok":

   | Campo | Valor |
   | --- | --- |
   | Nome | (nome) |
   | Capacidade | (nome e SKU) |
   | Descrição | Workspace de testes criado pelo Fabric Plug and Play |

4. **Criação**: chame `create_workspace` com `displayName`, `capacityId` e `description`.

5. **Conferência**: chame `get_workspace` e confirme que o workspace tem `capacityId` preenchido.
   - Se ficou sem capacidade (a ferramenta não aceitou o `capacityId`), diga ao usuário para atribuir no portal: **Workspace settings > License info > Edit**, escolhendo a capacidade.

6. **Fechamento**: mostre o nome, o ID do workspace e o link `https://app.fabric.microsoft.com/groups/<workspace-id>`. Sugira o próximo passo: `/fabric-kit:fabric-demo <nome>`.

## Erros comuns

| Erro | Causa | O que dizer ao usuário |
| --- | --- | --- |
| Sem permissão para criar workspace | O admin do Fabric restringiu a criação de workspaces (configuração **Create workspaces** no portal de administração) | Pedir ao admin para liberar o seu usuário ou criar o workspace para você |
| Sem permissão na capacidade | Usuário não é Contributor nem Admin da capacidade | Pedir ao admin da capacidade, ou usar o trial |
| Nome já usado | Workspace com o mesmo nome no tenant | Escolher outro nome |
