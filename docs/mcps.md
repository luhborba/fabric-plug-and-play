# Os 13 MCPs do Microsoft Fabric: o que cada um precisa

Lista oficial: [Microsoft Learn, Fabric MCP servers](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list). Requisitos conferidos nas páginas oficiais em dez/2026. Onde a Microsoft não informa algo, está escrito "não informado".

## Requisito comum a todos

- **Conta de trabalho ou escola (Microsoft Entra ID)** com acesso ao Fabric. Conta pessoal (Outlook, Hotmail) não funciona.
- **A IA só faz o que você já pode fazer.** Os MCPs respeitam as permissões do seu usuário no Fabric; nenhum deles contorna a segurança.
- **No Claude Code:** [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) com `az login` feito. Os MCPs remotos deste kit pegam o token pelo `headersHelper` (mesmo mecanismo do plugin oficial `fabric-skills`) e nada fica salvo em arquivo.

## Tabela rápida

| # | MCP | Tipo | Status | Precisa instalar | Precisa no Fabric | Plugin |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Fabric Core | Remoto | Preview | Azure CLI | Acesso a 1 workspace | `fabric-mcp-essenciais` |
| 2 | Fabric MCP local | Local | GA (pacote) | Node.js LTS; Azure CLI | Nada para docs; workspace para OneLake | `fabric-mcp-essenciais` |
| 3 | Eventhouse | Remoto | Preview | Azure CLI | Capacidade Fabric, Eventhouse, Copilot no Fabric | `fabric-mcp-essenciais` |
| 4 | Data Warehouse | Remoto | Preview | Azure CLI | Warehouse ou SQL endpoint + permissões SQL | `fabric-skills` (oficial) |
| 5 | Fabric IQ | Remoto | GA | Azure CLI | Relatório ou modelo do Power BI | `fabric-skills` (oficial) |
| 6 | Power BI Authoring remoto | Remoto | Preview | Azure CLI | Configuração de tenant + Write/Build no modelo | `fabric-skills` (oficial) |
| 7 | Power BI Authoring local | Local | GA | Node.js 18+ (**não roda no macOS**) | XMLA Read Write + Write/Build no modelo | `fabric-mcp-local` |
| 8 | Real-Time Intelligence local | Local | Não informado | uv | Eventhouse ou cluster KQL | `fabric-mcp-local` |
| 9 | Data Factory | Local | Não informado | .NET 10 | Acesso aos itens de Data Factory | `fabric-mcp-local` |
| 10 | Activator | Remoto, por item | Preview | Azure CLI | Item Activator + fonte KQL | `fabric-mcp-activator` |
| 11 | Operations agent | Remoto, por item | Preview | Azure CLI | Operations agent + Contributor ou Admin | `fabric-mcp-operations-agent` |
| 12 | Data agent | Remoto, por item | Não informado | Azure CLI | **F2+ pago**, agente publicado | `fabric-mcp-data-agent` |
| 13 | Ontology | Remoto, por item | Preview | Azure CLI | **F2+ pago**, configurações de tenant | `fabric-mcp-ontology` |

> **Trial do Fabric:** serve para os essenciais (1 a 3). Data agent e Ontology exigem capacidade **paga** F2 ou superior (ou Premium P1+).

## Detalhe por MCP

### 1. Fabric Core (remoto)
- **Endpoint:** `https://api.fabric.microsoft.com/v1/mcp/core`
- **Precisa:** conta Entra com acesso a pelo menos um workspace do Fabric.
- **Faz:** workspaces, itens, pastas, permissões e capacidades. Para mudar dados *dentro* de um item (tabelas, código de notebook), use outro MCP ou o Fabric.
- **Se pedir aprovação de admin no login:** o tenant exige consentimento do administrador para o app.
- [Documentação](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/core-remote/overview-core-mcp-server)

### 2. Fabric MCP local
- **Comando:** `npx -y @microsoft/fabric-mcp@1.9.0 server start --mode all`
- **Precisa:** Node.js LTS (com npm e npx).
- **Login:** a documentação de APIs e as boas práticas funcionam **sem login**. Para OneLake e operações no Fabric, precisa de `az login`.
- [Documentação](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/pro-dev-local/get-started-local)

### 3. Eventhouse (remoto, endpoint global)
- **Endpoint:** `https://api.fabric.microsoft.com/v1/mcp/dataPlane/kqlEndpoint`
- **Precisa:** workspace em capacidade Fabric, um Eventhouse com tabelas KQL e permissão de leitura ou consulta no banco KQL.
- **Atenção:** com o **Copilot no Fabric** desativado, o MCP só roda consultas KQL e não consegue ler o schema do banco.
- [Documentação](https://learn.microsoft.com/fabric/real-time-intelligence/mcp-remote-eventhouse)

### 4. Data Warehouse (remoto) — vem no `fabric-skills`
- **Endpoint:** `https://api.fabric.microsoft.com/v1/mcp/dataPlane/sqlEndpoint`
- **Precisa:** acesso a um Warehouse ou SQL analytics endpoint, com papel no workspace e permissões SQL para o T-SQL que a IA vai rodar.
- [Documentação](https://learn.microsoft.com/fabric/data-warehouse/data-warehouse-mcp-server)

### 5. Fabric IQ (remoto) — vem no `fabric-skills`
- **Endpoint:** `https://fabriciq.svc.cloud.microsoft/v1/mcp/fabriciq`
- **Precisa:** acesso a pelo menos um relatório ou modelo semântico do Power BI. **Não precisa de capacidade Fabric nem Premium.**
- **Limites:** não funciona em regiões só de Power BI nem em nuvens soberanas; não aceita service principal; dashboards, relatórios paginados e apps não são suportados.
- **Se o tenant restringe consentimento:** um admin do Entra precisa aprovar o app.
- [Documentação](https://learn.microsoft.com/fabric/iq/connectors/fabric-iq-mcp)

### 6. Power BI Authoring remoto — vem no `fabric-skills`
- **Endpoint:** `https://api.fabric.microsoft.com/v1/mcp/powerbi/authoring`
- **Precisa:** um admin do Fabric habilitar **"Users can use the Power BI Model Context Protocol server endpoint"**; o modelo em workspace do Fabric; permissão **Write** (para criar e alterar) ou **Build** (só consultas DAX).
- **Limite:** não acessa modelos abertos no Power BI Desktop nem arquivos PBIP/TMDL locais.
- **Problema conhecido:** com o token do Azure CLI ele só lê ([issue #110](https://github.com/microsoft/skills-for-fabric/issues/110)). Para editar, use o local (7).
- [Documentação](https://learn.microsoft.com/power-bi/developer/mcp/power-bi-authoring-mcp)

### 7. Power BI Authoring local
- **Comando:** `npx -y @microsoft/powerbi-modeling-mcp@1.0.1 --start`
- **Precisa:** Node.js 18 ou superior. **Não é suportado no macOS.**
- **No Fabric:** endpoint XMLA em **Read Write** na capacidade (para modelos no serviço) e Write ou Build no modelo. Power BI Desktop só é necessário para editar um modelo aberto nele.
- [Documentação](https://learn.microsoft.com/power-bi/developer/mcp/power-bi-authoring-mcp)

### 8. Real-Time Intelligence local
- **Comando:** `uvx microsoft-fabric-rti-mcp@0.6.2`
- **Precisa:** [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado. Variáveis opcionais: `KUSTO_SERVICE_URI` e `KUSTO_SERVICE_DEFAULT_DB` (cluster e banco padrão).
- **No Fabric:** Eventhouse ou cluster Azure Data Explorer com acesso ao banco KQL.
- [Repositório](https://github.com/microsoft/fabric-rti-mcp)

### 9. Data Factory
- **Comando:** `dnx Microsoft.DataFactory.MCP --yes`
- **Precisa:** **.NET 10** ou superior.
- **Login:** pela ferramenta `authenticate_interactive` do próprio MCP (ou service principal).
- [Repositório](https://github.com/microsoft/DataFactory.MCP)

### 10. Activator (por item)
- **Endpoint:** `https://api.fabric.microsoft.com/v1/mcp/workspaces/{workspace}/reflexes/{item}`
- **Precisa:** um item Activator e uma fonte de dados **KQL** (Eventhouse do Fabric ou cluster do Azure Data Explorer). Só fontes KQL são suportadas.
- **IDs:** na URL do item, `/groups/<workspace-id>/reflexes/<item-id>`.
- [Documentação](https://learn.microsoft.com/fabric/real-time-intelligence/mcp-remote-activator)

### 11. Operations agent (por item)
- **Endpoints:** `.../workspaces/{workspace}/operationsAgents/{item}/configure` e `/query`
- **Precisa:** um operations agent no workspace, com seu usuário como **Contributor** ou **Admin**, e uma fonte de dados (Eventhouse/KQL ou Ontology) para gerar playbooks.
- **IDs:** na URL do item, `/groups/<workspace-id>/operationsagents/<item-id>`.
- [Documentação](https://learn.microsoft.com/fabric/real-time-intelligence/mcp-remote-operations-agent)

### 12. Data agent como MCP (por item)
- **Endpoint:** `.../workspaces/{workspace}/dataagents/{item}/agent`
- **Precisa:** capacidade **F2 ou superior paga** (ou Premium P1+ com Fabric); a configuração de tenant **"Cross-geo processing and cross-geo storing for AI"** habilitada; o agente **publicado** (antes disso o endpoint dá erro); leitura na fonte de dados do agente.
- [Documentação](https://learn.microsoft.com/fabric/data-science/data-agent-mcp-server)

### 13. Ontology (por item)
- **Endpoint:** `.../dataPlane/workspaces/{workspace}/items/{item}/ontologyEndpoint`
- **Precisa:** capacidade **F2 ou superior paga** (ou Premium P1+); as configurações de tenant **"Users can create ontology (preview) items"** e **"Users can create Fabric items"** habilitadas; um item Ontology.
- **Limite:** service principal ainda não funciona com este MCP.
- [Documentação](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-mcp-server)

## Fora da lista principal

A Microsoft também cita o **SQL MCP Server** (hospedado por você) e um **exemplo de MCP para API GraphQL** que você constrói e hospeda. Não entram neste kit porque dependem da sua própria infraestrutura.

## Versões

Os pacotes npm e PyPI estão com versão fixa para a demo ficar estável. Para atualizar, troque a versão em `plugins/<plugin>/.mcp.json` e suba o `version` do plugin.
