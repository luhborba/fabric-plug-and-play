# Os 13 MCPs do Microsoft Fabric

Lista oficial: [Microsoft Learn, Fabric MCP servers](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list) (atualizada em nov/2026). Status conferido em dez/2026; o que a documentação não informa está marcado como "não informado".

**Autenticação**: os MCPs remotos deste kit usam um `headersHelper` que pede ao Azure CLI um token para `https://api.fabric.microsoft.com`. É o mesmo mecanismo do plugin oficial `fabric-skills`. O token não fica salvo em arquivo.

## Remotos (hospedados pela Microsoft)

| MCP | Endpoint | Status | Plugin | Doc |
| --- | --- | --- | --- | --- |
| Fabric Core | `https://api.fabric.microsoft.com/v1/mcp/core` | Preview | `fabric-mcp-essenciais` | [link](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/core-remote/overview-core-mcp-server) |
| Data Warehouse | `.../v1/mcp/dataPlane/sqlEndpoint` (global) | Preview | `fabric-skills` | [link](https://learn.microsoft.com/fabric/data-warehouse/data-warehouse-mcp-server) |
| Eventhouse | `.../v1/mcp/dataPlane/kqlEndpoint` (global) | Preview | `fabric-mcp-essenciais` | [link](https://learn.microsoft.com/fabric/real-time-intelligence/mcp-remote-eventhouse) |
| Activator | `.../v1/mcp/workspaces/{ws}/reflexes/{id}` | Preview | `fabric-mcp-activator` | [link](https://learn.microsoft.com/fabric/real-time-intelligence/mcp-remote-activator) |
| Operations agent | `.../v1/mcp/workspaces/{ws}/operationsAgents/{id}/configure` e `/query` | Preview | `fabric-mcp-operations-agent` | [link](https://learn.microsoft.com/fabric/real-time-intelligence/mcp-remote-operations-agent) |
| Fabric IQ | `https://fabriciq.svc.cloud.microsoft/v1/mcp/fabriciq` | GA | `fabric-skills` | [link](https://learn.microsoft.com/fabric/iq/connectors/fabric-iq-mcp) |
| Power BI Authoring (remoto) | `.../v1/mcp/powerbi/authoring` | Preview | `fabric-skills` | [link](https://learn.microsoft.com/power-bi/developer/mcp/power-bi-authoring-mcp) |
| Data agent como MCP | `.../v1/mcp/workspaces/{ws}/dataagents/{id}/agent` | Não informado | `fabric-mcp-data-agent` | [link](https://learn.microsoft.com/fabric/data-science/data-agent-mcp-server) |
| Ontology | `.../v1/mcp/dataPlane/workspaces/{ws}/items/{id}/ontologyEndpoint` | Preview | `fabric-mcp-ontology` | [link](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-mcp-server) |

## Locais

| MCP | Comando | Pré-requisito | Plugin | Doc |
| --- | --- | --- | --- | --- |
| Fabric MCP (local) | `npx -y @microsoft/fabric-mcp@1.9.0 server start --mode all` | Node.js; Azure CLI para operações reais | `fabric-mcp-essenciais` | [link](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/pro-dev-local/get-started-local) |
| Power BI Authoring (local) | `npx -y @microsoft/powerbi-modeling-mcp@1.0.1 --start` | Node.js 18+ | `fabric-mcp-local` | [link](https://learn.microsoft.com/power-bi/developer/mcp/power-bi-authoring-mcp) |
| Real-Time Intelligence (local) | `uvx microsoft-fabric-rti-mcp@0.6.2` | uv | `fabric-mcp-local` | [repo](https://github.com/microsoft/fabric-rti-mcp) |
| Data Factory | `dnx Microsoft.DataFactory.MCP --yes` | .NET 10; login pela ferramenta `authenticate_interactive` | `fabric-mcp-local` | [repo](https://github.com/microsoft/DataFactory.MCP) |

As versões dos pacotes npm e PyPI estão fixadas para a demo ficar estável. Para atualizar, troque a versão em `plugins/<plugin>/.mcp.json` e suba o `version` do plugin.

## Fora da lista principal

A Microsoft também cita o **SQL MCP Server** (hospedado por você) e um **exemplo de MCP para API GraphQL** que você constrói e hospeda. Não entram neste kit porque dependem da sua própria infraestrutura.
