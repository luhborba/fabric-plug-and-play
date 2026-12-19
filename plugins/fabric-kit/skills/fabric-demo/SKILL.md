---
name: fabric-demo
description: Roteiro guiado da demo "do zero a um Lakehouse medalhão só conversando com a IA" no Microsoft Fabric, usando as Fabric Skills e os MCPs. Use quando o usuário pedir para rodar a demo, montar uma arquitetura medalhão de exemplo ou mostrar o Fabric com IA ao vivo.
argument-hint: "[nome do workspace]"
---

# Demo: do zero a um Lakehouse medalhão com IA

Esta demo mostra a IA operando o Fabric de verdade, com o humano no controle. O ritmo é: **planejar, mostrar o plano, esperar o ok, executar, conferir.**

## Regras da demo

- **Nada é criado sem o "ok" do usuário.** Depois de montar o plano, mostre a lista exata de itens que serão criados e espere a confirmação.
- Nunca apague, renomeie ou altere permissões de itens existentes.
- Use os itens com o prefixo `demo_` para não misturar com itens reais do workspace.
- Prefira a skill oficial `e2e-medallion-architecture` (plugin `fabric-skills`) para o desenho e o MCP `fabric-core` para criar e listar itens. Use `fabric-local` para dúvidas de API e para arquivos no OneLake.
- Se algo falhar, mostre o erro em uma frase, diga a causa provável e proponha o próximo passo. Não tente contornar permissões.

## Passo a passo

1. **Contexto**: confirme o workspace alvo (use `$ARGUMENTS` se vier preenchido). Com o `fabric-core`, confira se ele existe:
   - **Existe**: liste os itens para mostrar que a IA está conectada ao tenant.
   - **Não existe**: ofereça criá-lo seguindo a skill `fabric-workspace` (workspace já atribuído a uma capacidade, com o "ok" do usuário) e depois continue daqui.
   - **Existe sem capacidade**: avise que o Fabric não cria Lakehouse nele e ofereça criar outro workspace com a skill `fabric-workspace`.
2. **Plano**: proponha a arquitetura medalhão:
   - `demo_bronze` (Lakehouse): dados brutos.
   - `demo_silver` (Lakehouse): dados limpos e tipados.
   - `demo_gold` (Lakehouse): tabelas prontas para o negócio.
   - Um notebook `demo_bronze_to_silver` com a transformação de exemplo (PySpark, dados públicos ou gerados).
   Mostre o plano em uma tabela (item, tipo, propósito) e **pare** para o "ok".
3. **Execução**: crie os itens aprovados, um por vez, informando cada criação.
4. **Conferência**: liste de novo os itens do workspace e mostre que os `demo_*` estão lá.
5. **Fechamento**: resuma em duas colunas: **o que a IA fez sozinha** e **o que ainda é decisão de quem sabe Fabric** (modelagem, regras de negócio, custo de capacidade, governança, revisão do código).

## Limpeza (só se o usuário pedir)

Liste os itens `demo_*` e peça confirmação explícita, item por item, antes de qualquer exclusão.
