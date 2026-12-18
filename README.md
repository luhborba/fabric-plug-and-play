# Fabric Plug and Play

Os **13 MCPs oficiais do Microsoft Fabric** e as **Fabric Skills** da Microsoft no Claude Code, com instalação em dois comandos.

> Feito para o Recife Data Saturday (6ª edição) por Luciano Borba.

## Como funciona

| Camada | O que faz | De onde vem |
| --- | --- | --- |
| **Skills** | Ensinam a IA a fazer certo no Fabric (boas práticas, padrões, arquiteturas) | Plugin oficial [`fabric-skills`](https://github.com/microsoft/skills-for-fabric) da Microsoft |
| **MCPs** | Dão as mãos para a IA agir no Fabric (criar, consultar, monitorar) | Este repositório + os 3 que já vêm no `fabric-skills` |
| **Azure CLI** | Faz o login. Todos os MCPs remotos usam o seu `az login` | Sua máquina |

A IA só enxerga o que o seu usuário já pode ver no Fabric. Nenhum token fica salvo em arquivo.

## Pré-requisitos

- [Claude Code](https://code.claude.com)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) com login feito: `az login`
- [Node.js](https://nodejs.org) 20 ou superior
- Acesso a um workspace do Fabric (o [trial gratuito](https://learn.microsoft.com/fabric/fundamentals/fabric-trial) serve)

## Instalação (2 comandos)

```bash
claude plugin marketplace add microsoft/skills-for-fabric
claude plugin marketplace add luhborba/fabric-plug-and-play
claude plugin install fabric-kit@fabric-plug-and-play
```

O `fabric-kit` instala junto o `fabric-skills` (oficial) e o `fabric-mcp-essenciais`. Depois, abra o Claude Code e rode:

```text
/fabric-kit:fabric-check
```

**Atalho:** clone este repositório e abra o Claude Code dentro da pasta. O arquivo `.claude/settings.json` já registra os dois marketplaces e oferece a instalação quando você confiar na pasta.

## Os 13 MCPs

| # | MCP | Tipo | Status | Plugin |
| --- | --- | --- | --- | --- |
| 1 | Fabric Core | Remoto | Preview | `fabric-mcp-essenciais` |
| 2 | Fabric MCP (local) | Local (npx) | GA | `fabric-mcp-essenciais` |
| 3 | Eventhouse (KQL, endpoint global) | Remoto | Preview | `fabric-mcp-essenciais` |
| 4 | Data Warehouse (T-SQL) | Remoto | Preview | `fabric-skills` (oficial) |
| 5 | Fabric IQ (relatórios e DAX) | Remoto | GA | `fabric-skills` (oficial) |
| 6 | Power BI Authoring (remoto) | Remoto | Preview | `fabric-skills` (oficial) |
| 7 | Power BI Authoring (local) | Local (npx) | GA | `fabric-mcp-local` |
| 8 | Real-Time Intelligence (local) | Local (uvx) | ver repositório | `fabric-mcp-local` |
| 9 | Data Factory | Local (dnx, .NET 10) | ver repositório | `fabric-mcp-local` |
| 10 | Activator | Remoto, por item | Preview | `fabric-mcp-activator` |
| 11 | Operations agent | Remoto, por item | Preview | `fabric-mcp-operations-agent` |
| 12 | Data agent como MCP | Remoto, por item | ver documentação | `fabric-mcp-data-agent` |
| 13 | Ontology | Remoto, por item | Preview | `fabric-mcp-ontology` |

Detalhes, endpoints e fontes oficiais em [`docs/mcps.md`](docs/mcps.md).

### Plugins opcionais

Começam **desligados** para não carregar ferramentas que você não usa:

```bash
# MCPs locais extras (precisa de uv e .NET 10)
claude plugin install fabric-mcp-local@fabric-plug-and-play

# MCPs ligados a um item específico: pedem o Workspace ID e o ID do item na instalação
claude plugin install fabric-mcp-activator@fabric-plug-and-play
claude plugin install fabric-mcp-operations-agent@fabric-plug-and-play
claude plugin install fabric-mcp-data-agent@fabric-plug-and-play
claude plugin install fabric-mcp-ontology@fabric-plug-and-play
```

Os IDs estão na URL do item no Fabric: `app.fabric.microsoft.com/groups/<workspace-id>/<tipo>/<item-id>`. Para trocar depois, use `/config`.

## Comandos do kit

| Comando | O que faz |
| --- | --- |
| `/fabric-kit:fabric-check` | Checa Azure CLI, login, token (sem exibi-lo), Node e o status dos MCPs |
| `/fabric-kit:fabric-demo [workspace]` | Demo guiada: arquitetura medalhão criada pela IA, com o seu "ok" antes de cada passo |

## Problemas comuns

- **MCP remoto com erro de "dynamic client registration"**: o `az login` expirou ou não existe no ambiente onde o Claude Code roda (WSL e containers têm login próprio). Rode `az login` e reinicie o Claude Code.
- **Servidor duplicado em `/mcp`**: um registro antigo em escopo local ou de usuário está sobrepondo o plugin. Veja com `claude mcp list` e remova só o antigo.
- **Power BI Authoring remoto só lê e não escreve**: limitação conhecida do token do Azure CLI ([issue #110](https://github.com/microsoft/skills-for-fabric/issues/110)). Para editar modelos, use o Power BI Authoring local (`fabric-mcp-local`).

## Desafio

Em 30 dias, publique um projeto Fabric + IA no seu GitHub usando este kit e me marque no LinkedIn: [linkedin.com/in/luhborba](https://linkedin.com/in/luhborba).

## Licença

MIT. As Fabric Skills e os servidores MCP são da Microsoft e seguem as licenças dos repositórios originais.
