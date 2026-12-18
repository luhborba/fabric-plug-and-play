---
name: fabric-check
description: Verifica se o ambiente está pronto para usar os MCPs e as Fabric Skills (Azure CLI, login, token do Fabric, Node, uv, .NET e status dos MCPs). Use quando o usuário pedir para checar, validar ou diagnosticar a instalação, ou quando um MCP do Fabric falhar ao conectar.
---

# Checagem do ambiente Fabric

Rode as verificações abaixo, uma por vez, e monte uma tabela final com **item, status (OK / falta / aviso) e como corrigir**.

## Regras de segurança

- **Nunca** imprima, copie ou salve um access token. Ao testar o token, consulte apenas a data de expiração (`--query expiresOn`).
- Não rode `az login` por conta própria: se o login faltar, diga ao usuário qual comando rodar.
- Não altere nem remova configurações de MCP sem a aprovação explícita do usuário.

## Verificações

1. **Azure CLI instalado**: `az version --output json` (ler o campo `azure-cli`)
   - Falta: instalar em https://learn.microsoft.com/cli/azure/install-azure-cli
2. **Login e tenant**: `az account show --query "{tenant:tenantId, usuario:user.name}" --output json`
   - Falta: `az login --tenant <tenant-id> --allow-no-subscriptions`
3. **Token do Fabric (só a validade)**: `az account get-access-token --resource https://api.fabric.microsoft.com --query expiresOn --output tsv`
   - Falha aqui significa que os MCPs remotos não vão autenticar.
4. **Node.js 20 ou superior** (Fabric MCP local e Power BI local): `node --version`
5. **uv** (só para o plugin `fabric-mcp-local`, servidor de Real-Time Intelligence): `uvx --version`
6. **.NET 10** (só para o Data Factory MCP do plugin `fabric-mcp-local`): `dotnet --version`
7. **Status dos MCPs**: `claude mcp list`
   - Conferir os servidores `fabric-core`, `fabric-local` e `fabric-eventhouse` (deste kit) e `FabricIQ`, `powerbi-modeling-mcp` e `fabric-sqlendpoint` (do plugin oficial `fabric-skills`).
   - Se um servidor aparecer duplicado por um registro antigo, mostre ao usuário o nome e o escopo e pergunte antes de remover.

Itens 5 e 6 só importam se o plugin opcional `fabric-mcp-local` estiver ativo; nesse caso, marque-os como aviso, não como erro.

## Fechamento

Termine com uma linha dizendo se o ambiente está pronto para a demo (`/fabric-kit:fabric-demo`) ou qual é o próximo passo.
