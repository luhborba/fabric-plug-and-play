# Guia: Claude Desktop e Claude no navegador

O kit foi feito para o **Claude Code**, onde tudo funciona com dois comandos. No Desktop e no navegador dá para usar boa parte dele, mas com limites. Escolha seu caminho:

| Onde você usa o Claude | Skills | MCPs locais (2, 7, 8, 9) | MCPs remotos (1, 3 a 6, 10 a 13) | Esforço |
| --- | --- | --- | --- | --- |
| **Claude Code** (terminal) | Sim | Sim | Sim, com `az login` | Baixo |
| **Claude Desktop, aba Code** | Sim | Sim | Sim, com `az login` | Baixo |
| **Claude Desktop, chat** | Sim (upload) | Sim (arquivo de configuração) | Só como conector personalizado (avançado) | Médio |
| **Claude no navegador** (claude.ai) | Sim (upload) | **Não** | Só como conector personalizado (avançado) | Alto |

**Recomendação:** se você tem o Claude Desktop, use a **aba Code**. É o Claude Code dentro do app, com a mesma instalação do README.

---

## 1. Claude Desktop, aba Code (recomendado)

1. Instale o [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) e o [Node.js LTS](https://nodejs.org), e rode `az login`.
2. Abra o Claude Desktop, vá na aba **Code** e abra uma sessão **local** (os plugins não ficam disponíveis em sessões na nuvem nem no WSL).
3. Pelo menu **+**, adicione os marketplaces `microsoft/skills-for-fabric` e `luhborba/fabric-plug-and-play` e instale o `fabric-kit`. Ou rode no terminal os comandos do [README](../README.md#instalação-2-comandos), que valem para os dois.
4. Peça: `/fabric-kit:fabric-check`.

---

## 2. Claude Desktop, chat

### 2.1 MCPs locais (arquivo de configuração)

Os MCPs locais rodam na sua máquina e usam o seu login, então funcionam no chat do Desktop.

1. Instale o que cada MCP pede (veja [docs/mcps.md](mcps.md)): Node.js para o Fabric MCP e o Power BI local, uv para o RTI, .NET 10 para o Data Factory.
2. Rode `az login`.
3. No Claude Desktop: **Settings > Developer > Edit Config**. O arquivo é:
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
4. Copie para dentro dele os servidores que você quer de [`desktop/claude_desktop_config.exemplo.json`](../desktop/claude_desktop_config.exemplo.json). Se o arquivo já tiver outros servidores, junte dentro do mesmo `mcpServers`.
5. Feche o Claude Desktop por completo e abra de novo.

> O Power BI Authoring local não é suportado no macOS: no Mac, remova o `powerbi-authoring-local` do arquivo.

### 2.2 Skills (upload)

Veja a [seção 4](#4-skills-no-desktop-e-no-navegador).

### 2.3 MCPs remotos

Veja a [seção 5](#5-mcps-remotos-como-conector-personalizado-avançado).

---

## 3. Claude no navegador (claude.ai)

No navegador o Claude não roda nada na sua máquina. Por isso:

- **MCPs locais não funcionam.**
- **Skills funcionam por upload** ([seção 4](#4-skills-no-desktop-e-no-navegador)), mas como conhecimento: o Claude no navegador não tem o seu `az login`, então as skills que executam comandos (`*-cli`) não chegam ao seu Fabric por conta própria.
- **MCPs remotos só como conector personalizado** ([seção 5](#5-mcps-remotos-como-conector-personalizado-avançado)).

Para uma demo ou uso real no Fabric, prefira o Claude Desktop (aba Code) ou o Claude Code.

---

## 4. Skills no Desktop e no navegador

O Claude aceita skills em `.zip`, uma por arquivo. As skills oficiais apontam para arquivos compartilhados da pasta `common/`, então use o script deste repositório, que copia esses arquivos para dentro de cada skill:

```bash
git clone --depth 1 https://github.com/microsoft/skills-for-fabric
python scripts/empacotar_skills.py skills-for-fabric e2e-medallion-architecture e2e-fabric-cost-estimation semantic-model-authoring
```

Sem nomes, o script empacota todas. Os arquivos saem em `dist/skills/`.

Depois:

1. Ative **Code execution and file creation** nas configurações (em planos Team e Enterprise, o admin precisa liberar Skills na organização).
2. Vá em **Customize > Skills**, clique em **+** e envie cada `.zip`.

**Boas skills para começar no chat:** `e2e-medallion-architecture` (desenho de arquitetura), `e2e-fabric-cost-estimation` (estimativa de capacidade) e `semantic-model-authoring` (modelagem).

---

## 5. MCPs remotos como conector personalizado (avançado)

> **Atenção:** este caminho **não foi testado** neste kit. O Microsoft Entra ID não faz registro dinâmico de cliente, então o Claude precisa de um app registrado por você, e há relatos de conectores protegidos por Entra que falham no claude.ai. Para uso garantido, use o Claude Code ou a aba Code do Desktop.

### 5.1 Registrar o app no Entra (precisa de permissão para registrar apps)

1. No [portal do Entra](https://entra.microsoft.com): **App registrations > New registration**, single tenant.
2. **Redirect URI (Web):** `https://claude.ai/api/mcp/auth_callback`. Adicione também `https://claude.com/api/mcp/auth_callback`.
3. **API permissions > Add > Power BI Service (delegated):** para o Core, `Workspace.ReadWrite.All`, `Item.ReadWrite.All`, `Capacity.Read.All`, `OneLake.ReadWrite.All` e `Catalog.Read.All`; para o Fabric IQ, `Item.Read.All` e `Item.Execute.All`. Peça consentimento do admin se o tenant exigir.
4. **Certificates & secrets:** crie um client secret e anote o **Application (client) ID** e o secret.

### 5.2 Adicionar o conector no Claude

1. **Customize > Connectors > Add custom connector** (em Team e Enterprise, o admin adiciona em Organization settings > Connectors).
2. **URL:** a do MCP (tabela em [docs/mcps.md](mcps.md)). Exemplo: `https://api.fabric.microsoft.com/v1/mcp/core`.
3. **Advanced settings:** cole o client ID e o client secret.
4. Clique em **Connect** e faça login com a sua conta de trabalho.

Se der erro de autorização, volte para o Claude Code ou a aba Code do Desktop: lá o login usa o Azure CLI e não depende de app registrado.
