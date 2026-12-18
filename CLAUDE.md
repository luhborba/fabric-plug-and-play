# Fabric Plug and Play

Este repositório é um marketplace de plugins do Claude Code com os MCPs do Microsoft Fabric. Ao trabalhar com Fabric nesta pasta:

- Use as Fabric Skills (plugin `fabric-skills`) para decidir **como** fazer, e os MCPs para **executar**.
- Antes de criar, alterar ou apagar qualquer item no Fabric, mostre o plano e espere a confirmação do usuário.
- Nunca imprima, salve ou cole tokens de acesso. A autenticação é feita pelo Azure CLI (`az login`) via `headersHelper`.
- Se um MCP falhar, rode a skill `/fabric-kit:fabric-check` antes de tentar outra abordagem.

## Manutenção do repositório

- Cada plugin fica em `plugins/<nome>/`, com `.claude-plugin/plugin.json` e `.mcp.json`.
- Ao mudar um plugin, suba o `version` no `plugin.json` e na entrada correspondente de `.claude-plugin/marketplace.json`.
- Valide antes de publicar: `claude plugin validate .` e `claude plugin validate plugins/<nome>`.
- Não duplique os MCPs que o `fabric-skills` oficial já traz (`FabricIQ`, `powerbi-modeling-mcp`, `fabric-sqlendpoint`).
