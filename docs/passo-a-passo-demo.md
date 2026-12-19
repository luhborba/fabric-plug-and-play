# Passo a passo: do zero à demo funcionando

Em 8 minutos, a IA conectada ao seu Fabric cria um Lakehouse medalhão e você aprova cada passo antes de ela agir.

- **Tempo de preparação:** 20 a 30 minutos, uma vez
- **Tempo da demo:** 8 minutos
- **Precisa:** conta de trabalho ou escola com acesso ao Fabric e um workspace em capacidade trial ou F

---

## Parte 1: preparar a máquina (uma vez)

### 1. Instalar as ferramentas

| Ferramenta | Para quê | Como instalar | Conferir |
| --- | --- | --- | --- |
| Claude Code | O agente | https://code.claude.com | `claude --version` |
| Azure CLI | Login no Fabric | https://learn.microsoft.com/cli/azure/install-azure-cli | `az version` |
| Node.js LTS | Fabric MCP local | https://nodejs.org | `node --version` |

Feche e abra o terminal depois de instalar, para o PATH atualizar.

### 2. Fazer login no Azure

```bash
az login --allow-no-subscriptions
```

Use a conta de trabalho ou escola que acessa o Fabric. Conta pessoal (Outlook, Hotmail) não funciona.

Se você tem mais de um tenant:

```bash
az login --tenant <tenant-id> --allow-no-subscriptions
```

Teste se o token do Fabric sai (mostra só a validade, não o token):

```bash
az account get-access-token --resource https://api.fabric.microsoft.com --query expiresOn -o tsv
```

Saiu uma data: está pronto. Deu erro: o login não funcionou, repita o passo.

### 3. Instalar o kit

```bash
claude plugin marketplace add microsoft/skills-for-fabric
claude plugin marketplace add luhborba/fabric-plug-and-play
claude plugin install fabric-kit@fabric-plug-and-play
```

O `fabric-kit` instala junto as Fabric Skills oficiais e os MCPs essenciais.

### 4. Criar o workspace da demo

1. No Fabric (https://app.fabric.microsoft.com), crie um workspace chamado `RDS Demo`.
2. Em **Workspace settings > License info**, confirme que ele está em capacidade **Trial** ou **Fabric (F)**. Sem capacidade, o Fabric não cria Lakehouse.

### 5. Conferir se está tudo funcionando

Abra o Claude Code numa pasta qualquer:

```bash
claude
```

Dentro dele, rode:

```text
/mcp
```

Os servidores `fabric-core`, `fabric-local` e `fabric-eventhouse` precisam aparecer como conectados. Depois:

```text
/fabric-kit:fabric-check
```

Todos os itens precisam aparecer OK, menos uv e .NET, que só servem para os plugins opcionais.

### 6. Ensaiar e gravar o plano B

1. Faça a Parte 2 inteira uma vez, com cronômetro.
2. Grave a tela desse ensaio. Esse vídeo é o seu plano B.
3. Apague no portal do Fabric os itens `demo_*` criados no ensaio, para a demo começar com o workspace limpo.

---

## Parte 2: a demo ao vivo (8 minutos)

### 30 minutos antes

- [ ] `az login` de novo (o token expira) e o teste de token do passo 2
- [ ] Internet do evento testada e roteador do celular pronto
- [ ] Terminal com fonte grande (20 ou mais) e notificações desligadas
- [ ] Abertos: Claude Code, uma aba do Fabric no workspace `RDS Demo` e o vídeo do plano B
- [ ] `/mcp` mostrando `fabric-core` conectado
- [ ] Os prompts abaixo num bloco de notas, prontos para colar

### Passo 1: a IA está conectada (1 min)

```text
Liste os itens do workspace RDS Demo no Fabric.
```

> **Fala:** "A IA está conectada ao meu Fabric, com o meu login. Ela só vê e faz o que eu tenho permissão para fazer."

### Passo 2: a IA sabe Fabric (1,5 min)

```text
Sem criar nada ainda: qual arquitetura você recomenda para levar vendas de um CSV até um relatório no Power BI, dentro do Fabric? Responda em até 6 linhas.
```

> **Fala:** "Ela não está chutando. As Fabric Skills da Microsoft ensinam as boas práticas."

### Passo 3: a IA planeja e pede o ok (3 min)

```text
/fabric-kit:fabric-demo RDS Demo
```

Ela mostra uma tabela com os itens que vai criar e para.

> **Fala:** "Reparem: ela parou e pediu a minha aprovação. Quem decide é quem sabe Fabric."

Depois digite:

```text
ok, pode criar
```

### Passo 4: o resultado é real (1 min)

Vá para a aba do Fabric, atualize a página (F5) e mostre `demo_bronze`, `demo_silver`, `demo_gold` e o notebook.

> **Fala:** "Não é slide nem simulação. Isso está no meu tenant agora, criado conversando."

### Passo 5: quem continua no comando (1 min)

Volte ao terminal. A demo termina com duas colunas: o que a IA fez sozinha e o que ainda é decisão humana.

> **Fala:** "A IA criou a estrutura em minutos. Modelagem, regra de negócio, custo e governança continuam com quem sabe o que faz."

Volte para os slides.

---

## Plano B: se algo falhar ao vivo

Regra: no máximo **2 tentativas** de 30 segundos. Não resolveu, rode o vídeo do ensaio.

| O que aparece | Causa provável | O que fazer |
| --- | --- | --- |
| Erro de autenticação ou "dynamic client registration" | Login expirou | No Claude Code, `! az login`, depois `/mcp` e reconectar o `fabric-core` |
| `fabric-core` não aparece em `/mcp` | Plugin não carregou | Sair (`/exit`), abrir `claude` de novo |
| Erro ao criar Lakehouse | Workspace sem capacidade | Mostrar só o plano do passo 3 e explicar; seguir para o vídeo |
| Itens `demo_*` já existem | Sobrou do ensaio | Pedir: `use o prefixo demo2_ em vez de demo_` |
| Resposta longa ou lenta | Prompt aberto demais | `Esc` para interromper e colar o prompt de novo |
| A IA tenta algo fora do plano | Desvio | `Esc` e digitar: `pare, siga só o plano aprovado` |
| Internet caiu | Rede do evento | Roteador do celular; se não voltar, vídeo |

---

## Depois da palestra

1. Apague os itens `demo_*` pelo portal do Fabric (mais rápido e sem risco), ou peça ao Claude:

```text
Liste os itens demo_ do workspace RDS Demo e apague, pedindo minha confirmação item por item.
```

2. Se usou uma máquina emprestada, saia da conta:

```bash
az logout
```
