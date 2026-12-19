# Fabric Plug and Play

Os **13 MCPs oficiais do Microsoft Fabric** e as **Fabric Skills** da Microsoft no Claude Code, com instalação em dois comandos.

> Feito para o Recife Data Saturday (6ª edição) por Luciano Borba.

**Quer só fazer funcionar?** Siga o [passo a passo: do zero ao primeiro resultado](docs/passo-a-passo.md).

## Como funciona

| Camada | O que faz | De onde vem |
| --- | --- | --- |
| **Skills** | Ensinam a IA a fazer certo no Fabric (boas práticas, padrões, arquiteturas) | Plugin oficial [`fabric-skills`](https://github.com/microsoft/skills-for-fabric) da Microsoft |
| **MCPs** | Dão as mãos para a IA agir no Fabric (criar, consultar, monitorar) | Este repositório + os 3 que já vêm no `fabric-skills` |
| **Azure CLI** | Faz o login. Todos os MCPs remotos usam o seu `az login` | Sua máquina |

A IA só enxerga o que o seu usuário já pode ver no Fabric. Nenhum token fica salvo em arquivo.

## Pré-requisitos

Para o pacote principal (`fabric-kit`):

- [Claude Code](https://code.claude.com) no terminal, ou a aba **Code** do Claude Desktop
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) com login feito: `az login`
- [Node.js](https://nodejs.org) LTS
- Conta de trabalho ou escola (Microsoft Entra ID) com acesso a um workspace do Fabric. O [trial gratuito](https://learn.microsoft.com/fabric/fundamentals/fabric-trial) serve para os MCPs essenciais.

Cada MCP opcional tem requisitos próprios: veja a coluna **O que precisa** na tabela abaixo.

> **Usa o Claude Desktop (chat) ou o Claude no navegador?** Veja o [guia para Desktop e navegador](docs/guia-claude-desktop-e-web.md).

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

## Os 13 MCPs e o que cada um precisa

Todos usam a sua conta e respeitam as suas permissões no Fabric. Os remotos precisam de `az login`.

| # | MCP | Tipo | Status | O que precisa | Plugin |
| --- | --- | --- | --- | --- | --- |
| 1 | Fabric Core | Remoto | Preview | Acesso a 1 workspace | `fabric-mcp-essenciais` |
| 2 | Fabric MCP local | Local | GA (pacote) | Node.js LTS; `az login` só para OneLake e operações | `fabric-mcp-essenciais` |
| 3 | Eventhouse (KQL) | Remoto | Preview | Eventhouse em capacidade Fabric; Copilot no Fabric ligado para ler schema | `fabric-mcp-essenciais` |
| 4 | Data Warehouse (T-SQL) | Remoto | Preview | Warehouse ou SQL endpoint + permissões SQL | `fabric-skills` (oficial) |
| 5 | Fabric IQ (relatórios e DAX) | Remoto | GA | Acesso a um relatório ou modelo; não precisa capacidade | `fabric-skills` (oficial) |
| 6 | Power BI Authoring remoto | Remoto | Preview | Admin habilitar o endpoint MCP do Power BI; Write ou Build no modelo | `fabric-skills` (oficial) |
| 7 | Power BI Authoring local | Local | GA | Node.js 18+; **não roda no macOS**; XMLA Read Write | `fabric-mcp-local` |
| 8 | Real-Time Intelligence local | Local | Não informado | [uv](https://docs.astral.sh/uv/getting-started/installation/); Eventhouse ou cluster KQL | `fabric-mcp-local` |
| 9 | Data Factory | Local | Não informado | [.NET 10](https://dotnet.microsoft.com/download); login pela ferramenta do MCP | `fabric-mcp-local` |
| 10 | Activator | Remoto, por item | Preview | Item Activator + fonte KQL; Workspace ID e ID do item | `fabric-mcp-activator` |
| 11 | Operations agent | Remoto, por item | Preview | Contributor ou Admin no workspace; IDs do agente | `fabric-mcp-operations-agent` |
| 12 | Data agent | Remoto, por item | Não informado | **Capacidade F2+ paga**; agente publicado; IDs do agente | `fabric-mcp-data-agent` |
| 13 | Ontology | Remoto, por item | Preview | **Capacidade F2+ paga**; configurações de tenant da Ontology; IDs do item | `fabric-mcp-ontology` |

Detalhes de cada um (endpoints, nomes exatos das configurações de tenant, limites e links oficiais) em [`docs/mcps.md`](docs/mcps.md).

### Plugins opcionais

Começam **desligados** para não carregar ferramentas que você não usa. Instale só o que tiver os requisitos:

```bash
# MCPs locais extras (7, 8 e 9)
# Precisa: Node.js 18+ (Power BI, não roda no macOS), uv (Real-Time Intelligence) e .NET 10 (Data Factory).
# Sem algum deles, só aquele MCP falha; os outros funcionam.
claude plugin install fabric-mcp-local@fabric-plug-and-play

# Activator (10). Precisa: item Activator com fonte KQL.
claude plugin install fabric-mcp-activator@fabric-plug-and-play

# Operations agent (11). Precisa: papel Contributor ou Admin no workspace.
claude plugin install fabric-mcp-operations-agent@fabric-plug-and-play

# Data agent (12). Precisa: capacidade F2+ paga e o agente publicado.
claude plugin install fabric-mcp-data-agent@fabric-plug-and-play

# Ontology (13). Precisa: capacidade F2+ paga e as configurações de tenant da Ontology.
claude plugin install fabric-mcp-ontology@fabric-plug-and-play
```

Os plugins 10 a 13 pedem o **Workspace ID** e o **ID do item** na instalação. Os IDs estão na URL do item no Fabric: `app.fabric.microsoft.com/groups/<workspace-id>/<tipo>/<item-id>`. Para trocar depois, use `/plugin configure <nome-do-plugin>@fabric-plug-and-play` no Claude Code.

## Claude Desktop e navegador

| Onde | Como usar |
| --- | --- |
| Claude Desktop, aba **Code** | Igual ao Claude Code: mesma instalação acima |
| Claude Desktop, chat | MCPs locais pelo arquivo de configuração ([exemplo](desktop/claude_desktop_config.exemplo.json)) e skills por upload |
| Claude no navegador | Skills por upload; MCPs locais não funcionam |

Passo a passo, script para empacotar as skills e o caminho avançado dos MCPs remotos como conector personalizado: [docs/guia-claude-desktop-e-web.md](docs/guia-claude-desktop-e-web.md).

## Comandos do kit

| Comando | O que faz |
| --- | --- |
| `/fabric-kit:fabric-check` | Checa Azure CLI, login, token (sem exibi-lo), Node e o status dos MCPs |
| `/fabric-kit:fabric-workspace [nome]` | Cria um workspace já atribuído a uma capacidade, pelo MCP Core, com o seu "ok" antes |
| `/fabric-kit:fabric-demo [workspace]` | Demo guiada: arquitetura medalhão criada pela IA, com o seu "ok" antes de cada passo |

## Problemas comuns

- **MCP remoto com erro de "dynamic client registration"**: o `az login` expirou ou não existe no ambiente onde o Claude Code roda (WSL e containers têm login próprio). Rode `az login` e reinicie o Claude Code.
- **Servidor duplicado em `/mcp`**: um registro antigo em escopo local ou de usuário está sobrepondo o plugin. Veja com `claude mcp list` e remova só o antigo.
- **Power BI Authoring remoto só lê e não escreve**: limitação conhecida do token do Azure CLI ([issue #110](https://github.com/microsoft/skills-for-fabric/issues/110)). Para editar modelos, use o Power BI Authoring local (`fabric-mcp-local`).

## Desafio

Em 30 dias, publique um projeto Fabric + IA no seu GitHub usando este kit e me marque no LinkedIn: [linkedin.com/in/luhborba](https://linkedin.com/in/luhborba).

## Licença

MIT. As Fabric Skills e os servidores MCP são da Microsoft e seguem as licenças dos repositórios originais.
