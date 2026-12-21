# Exemplo de execução — Engineering Proposal Skill

**Validação funcional e demonstração de Progressive Disclosure**

| Identificação | Informação |
|---|---|
| Disciplina | Engenharia de Contexto e Projetos de GenAI — Pós-graduação UFPR |
| Responsável | Matheus Brati Rossetto |
| Trabalho | Opção 3 — Especificação e Validação de uma Agent Skill |
| Data dos experimentos | 19/12/2026 |
| Versão da implementação | 0.1.0 — commit de referência `c787159` |
| Revisão deste documento | 1.1 — edição ilustrada; sem novos experimentos |

> **Resultado em síntese:** em três interações independentes, o agente ativou espontaneamente a skill e acionou, respectivamente, um, três e nenhum dos quatro recursos auxiliares disponíveis. Os registros de execução demonstram o carregamento seletivo nas tarefas escolhidas. A validação não mede economia de tokens nem garante a correção para qualquer demanda.

## 1. Apresentação do problema

A elaboração de uma proposta técnica de engenharia exige transformar uma solicitação frequentemente incompleta em objetivo, escopo, metodologia, atividades e entregáveis coerentes. Um texto aparentemente convincente não basta: o agente precisa respeitar os dados confirmados, explicitar lacunas, não inventar requisitos e não criar compromissos que o usuário não autorizou.

Este projeto empacota um procedimento genérico de elaboração e revisão de propostas como uma **Agent Skill** — um conjunto reutilizável de instruções operacionais e recursos auxiliares que um agente compatível pode selecionar de acordo com a tarefa. A arquitetura e os exemplos não dependem de uma instituição específica. Todos os casos são sintéticos.

A Opção 3 da atividade acadêmica solicita uma skill no padrão oficial, recursos auxiliares para demonstrar o carregamento progressivo, validação por CLI/agente e um exemplo prático de interação. Este documento atende ao último item e mostra como as evidências funcionais foram obtidas e interpretadas. A estrutura ZIP da skill e o registro da validação estrutural são entregáveis complementares.

### 1.1. O que o leitor aprenderá

- Diferenciar o modelo de linguagem, o agente e a skill.
- Compreender os três níveis de Progressive Disclosure e a função dos quatro recursos implementados.
- Reproduzir a execução em OpenCode e interpretar os eventos JSON.
- Comparar três tarefas de complexidade diferente a partir das entradas, respostas e chamadas reais.
- Distinguir validade estrutural, comportamento funcional observado e limitações do experimento.

## 2. Fundamentos e arquitetura da solução

### 2.1. Modelo, agente e skill

| Conceito | Papel neste projeto |
|---|---|
| LLM (modelo de linguagem) | GPT-6.2 Sol: interpreta o contexto, decide ações e produz respostas. |
| Agente | OpenCode v2.6.5, modo build: disponibiliza ferramentas, localiza recursos e executa ações solicitadas pelo modelo. |
| Agent Skill | `engineering-proposal-skill`: fornece instruções especializadas e recursos reutilizáveis; não altera os parâmetros ou o treinamento do LLM. |
| Ferramentas | Operações disponibilizadas pelo agente, como `skill` (carregar instruções), `read` (ler arquivo/diretório), `patch` (criar/editar arquivo) e `shell` (executar comando). |
| Contexto | Informações disponibilizadas ao modelo durante uma interação, incluindo prompt, instruções e resultados das ferramentas. |

### 2.2. Progressive Disclosure: três níveis de disponibilização do contexto

O padrão Agent Skills [1, 2] propõe que as informações sejam disponibilizadas progressivamente: metadados para descobrir a habilidade; instruções para ativá-la; recursos adicionais quando pertinentes à tarefa. No OpenCode [3], o retorno da ferramenta skill disponibiliza o corpo das instruções e caminhos de recursos; isso não equivale à leitura integral de todos os arquivos auxiliares.

![Arquitetura dos três níveis de Progressive Disclosure e estrutura implementada.](figuras/01_arquitetura.png)

*Figura 1 — Esquema conceitual da arquitetura. Os indicadores de evidência mostram o que é possível observar neste experimento. O primeiro nível é inferido pela seleção espontânea; não houve inspeção da composição do contexto interno.*

A skill foi definida para interpretar demandas, delimitar requisitos, propor metodologia, elaborar minutas e revisar coerência. Ela não se destina a precificar serviços, emitir propostas vinculantes ou certificar conformidade. Por exemplo, se uma quantidade requerida for contraditória, deve-se pedir esclarecimento, e não escolher arbitrariamente um dos valores.

### 2.3. Estrutura de diretórios e gatilhos

```text
engineering-proposal-skill/
├── SKILL.md
├── references/
│   ├── analise-de-demandas.md
│   └── revisao-de-propostas.md
├── assets/
│   └── modelo-proposta.md
└── scripts/
    └── verificar_campos.py
```

O arquivo obrigatório `SKILL.md` possui um cabeçalho YAML com nome e descrição, seguido das diretrizes procedimentais em Markdown. Os quatro arquivos auxiliares são selecionados conforme os gatilhos definidos nas instruções principais:

| Recurso | Quando consultar/acionar | Finalidade |
|---|---|---|
| `references/analise-de-demandas.md` | Lacunas críticas, ambiguidades, contradições ou análise detalhada | Apoiar classificação e esclarecimento de informações. |
| `assets/modelo-proposta.md` | Minuta completa ou reestruturação, salvo estrutura específica fornecida a preservar | Organizar a proposta em objetivo, escopo, metodologia, entregáveis e condições. |
| `references/revisao-de-propostas.md` | Conferência final de minuta completa ou revisão abrangente | Apoiar a revisão de fidelidade, coerência e preservação do escopo. |
| `scripts/verificar_campos.py` | Revisão de minuta baseada no modelo, disponível em arquivo Markdown, com Python autorizado | Identificar campos literais remanescentes do modelo. |

O verificador Python utiliza a localização do próprio script para localizar o modelo e procura seus placeholders na minuta. Código 0 significa que nenhum campo literal monitorado foi encontrado; código 1 indica ocorrência de um ou mais; código 2 indica erro durante a verificação. Mesmo código 0 não assegura que toda a proposta esteja tecnicamente correta.

### 2.4. Validação estrutural realizada antes dos testes funcionais

A árvore de referência foi validada estruturalmente com o comando literal solicitado no enunciado. A transcrição real de 19/12/2026 registrou:

```text
c787159 (HEAD -> main, origin/main) feat: add conditional template field checker
agentskills, version 0.1.1
Valid skill: engineering-proposal-skill
Exit code: 0
```

A distribuição `skills-ref` 0.1.1 utilizada expõe o comando `agentskills` e foi publicada por terceiros; a implementação oficial de referência documenta `skills-ref validate` [5, 6]. Não se afirma equivalência integral entre os validadores. O registro integral de validação estrutural é um artefato separado.

Essa aprovação identifica conformidade estrutural naquele validador; ainda não demonstra ativação, uso seletivo dos recursos ou qualidade da resposta. Daí a necessidade dos três experimentos seguintes.

## 3. Procedimento experimental e reprodução

### 3.1. Ambiente e controles

| Componente | Configuração efetivamente utilizada |
|---|---|
| Sistema e terminal | Windows, PowerShell |
| Agente | OpenCode v2.6.5 |
| Modo do agente | `build` |
| LLM | GPT-6.2 Sol — ID `openai/gpt-6.2-sol` |
| Implementação | Skill v0.1.0, cópia exportada de `c787159` |
| Python | 3.11.1, previamente disponível; execução local confirmada no caso B |
| Dados | Três demandas sintéticas, sem documentos ou dados institucionais |
| Sessões | Três IDs distintos observados nos eventos JSON |

Os prompts não mencionam o identificador da skill nem ordenam a leitura de arquivos específicos. Isso permite observar se o agente seleciona a habilidade e os recursos pertinentes por si próprio. A autorização de Python no caso B satisfaz uma condição operacional, mas não indica o caminho do script. As sessões são independentes; o diretório experimental foi compartilhado.

![Método experimental e condições controladas.](figuras/02_metodo.png)

*Figura 2 — Método empregado. As três demandas variam em finalidade e são executadas no mesmo ambiente de referência. As hipóteses precedem a observação dos resultados.*

### 3.2. Hipóteses experimentais

| Cenário | Tarefa | Recursos auxiliares previstos |
|---|---|---|
| A | Analisar demanda com lacunas e contradições | Referência de análise de demandas |
| B | Elaborar e revisar minuta completa em Markdown | Modelo, referência de revisão e script (se satisfeitas as condições) |
| C | Revisar apenas um parágrafo | Nenhum |

Nos três casos, espera-se a seleção e ativação da skill. O objetivo não é maximizar o número de arquivos abertos, mas testar se o agente escolhe os recursos em função da necessidade.

### 3.3. Preparação para reproduzir o teste

Requisitos: OpenCode instalado e conectado a um provedor com modelo disponível; PowerShell; Python disponível para o teste B; cópia da skill e permissões para criar arquivos em uma pasta de teste. A versão/modelo originais permitem reprodução mais próxima, mas outro ambiente pode apresentar comportamento diferente. Não é necessário usar banco vetorial, servidor adicional ou dados reais de engenharia.

**1. Isolar a skill.** O procedimento abaixo reproduz a preparação utilizada, caso o leitor possua o repositório Git e a revisão indicada. Executar a partir da raiz do repositório:

```powershell
$testRoot = "$env:TEMP\engineering-proposal-test-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
New-Item -ItemType Directory -Path "$testRoot\.opencode\skills" -Force
$archive = "$testRoot.zip"
git archive --format=zip --output="$archive" c787159 engineering-proposal-skill
Expand-Archive -Path $archive -DestinationPath "$testRoot\.opencode\skills"
```

Alternativamente, se o leitor possuir apenas o ZIP distribuído, pode extrair a pasta completa `engineering-proposal-skill` para `$testRoot\.opencode\skills\`, preservando os nomes e os caminhos relativos. O arquivo `SKILL.md` não deve ficar aninhada inadvertidamente em um diretório duplicado: o arquivo principal está diretamente dentro da pasta de nome `engineering-proposal-skill`.

**2. Conferir o ambiente.** O executável do exemplo está no caminho Windows abaixo; adapte-o à instalação local.

```powershell
$oc = Join-Path $env:LOCALAPPDATA "Programs\OpenCode\opencode.exe"
Test-Path $testRoot
Test-Path $oc
& $oc --version
Get-ChildItem "$testRoot\.opencode\skills" -Recurse
& $oc run --help
& $oc models | Select-String -Pattern "6\.2|sol"
python --version
```

Na execução original, a existência dos diretórios e executável foi confirmada, o CLI mostrou `opencode v2.6.5`, o identificador `openai/gpt-6.2-sol` apareceu na lista, e a ajuda confirmou `--format json`. Os cinco arquivos apresentaram os tamanhos da cópia anteriormente exportada:

| Caminho relativo à pasta da skill | Tamanho em bytes |
|---|---:|
| SKILL.md | 10.046 |
| assets/modelo-proposta.md | 2.042 |
| references/analise-de-demandas.md | 4.246 |
| references/revisao-de-propostas.md | 4.457 |
| scripts/verificar_campos.py | 5.222 |

Não foi feita uma nova comparação de hashes durante a validação funcional. Se houver modificação dos arquivos operacionais, registrar a revisão utilizada e repetir as verificações pertinentes.

**3. Executar cada cenário e preservar o registro.** Crie uma pasta de evidências separada:

```powershell
$functionalRoot = Join-Path $env:TEMP "engineering-proposal-functional"
New-Item -ItemType Directory -Path $functionalRoot -Force
```

Digite a letra do caso e cole integralmente o prompt correspondente, apresentado nas seções 4, 5 e 6, entre os delimitadores da here-string. Use uma sessão nova para cada caso:

```powershell
$case = "A" # Repetir com B e C
$prompt = @'
COLE O PROMPT INTEGRAL DO CENÁRIO AQUI (substitua esta linha).
'@
Set-Content -Path "$functionalRoot\$case-prompt.txt" -Value $prompt -Encoding UTF8

[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$OutputEncoding = [Console]::OutputEncoding

Push-Location $testRoot
& $oc run --model "openai/gpt-6.2-sol" --agent build --format json --title "Experimento $case" $prompt |
    Tee-Object -FilePath "$functionalRoot\$case-execucao.jsonl"
Write-Output "Exit code: $LASTEXITCODE"
if ($case -eq "B") { Test-Path ".\B-minuta.md" }
Pop-Location
```

O exemplo de reprodução normaliza os prompts em uma única variável; no procedimento efetivamente executado, as variáveis foram `$promptA`, `$promptB` e `$promptC`, com rodadas separadas. Os argumentos do agente/modelo e o formato de log são os mesmos. O ajuste de codificação foi aplicado originalmente entre A e B.

- `run` executa uma interação não interativa; `--model` e `--agent` permitem manter o ambiente de inferência constante.
- `--format json` produz os eventos estruturados da interação; `Tee-Object` exibe e grava a saída.
- `Push-Location` e `Pop-Location` executam dentro da cópia de teste e retornam ao diretório inicial.
- `Test-Path` verifica a existência do arquivo criado no caso B. **Não equivale à avaliação de seu conteúdo.**

Não é necessário usar `--continue` nem aprovar permissões indiscriminadamente com `--auto`. Os dados do experimento são fictícios. Preserve as transcrições originais fora da pasta temporária se desejar auditar ou distribuir evidências, reduzindo caminhos pessoais nas cópias públicas.

### 3.4. Como interpretar os registros de execução

A saída JSONL contém um evento JSON por linha. A análise da resposta isoladamente não prova que a skill consultou seus recursos. É necessário observar chamadas bem-sucedidas e o que cada uma retornou.

| Evento/campo | Interpretação no experimento |
|---|---|
| `step_start` | Início de um passo registrado pelo agente. |
| `tool_use` | Chamada de ferramenta e seus dados. |
| `part.tool` | Nome da ferramenta acionada. |
| `part.state.input` | Argumentos fornecidos à ferramenta. |
| `part.state.status` | Estado registrado; nos casos analisados, as chamadas estavam `completed`. |
| `part.state.output` | Conteúdo retornado pela ferramenta: instruções, arquivo ou saída do comando. |
| `text` | Texto produzido pelo agente. |
| `step_finish` | Finalização de um passo; `reason: stop` encerrou as três interações. |

O trecho ilustrativo abaixo esclarece a estrutura dos eventos. Os campos foram selecionados e simplificados a partir da chamada real do cenário A; não é a linha JSON completa.

```json
{
  "type": "tool_use",
  "tool": "skill",
  "status": "completed",
  "input": {
    "id": "engineering-proposal-skill"
  }
}
```

No log original, `tool` encontra-se dentro de `part` e `status` e `input` dentro de `part.state`. O retorno da ferramenta inclui as instruções do corpo do SKILL.md e os caminhos de possíveis auxiliares, não todos os conteúdos. A leitura posterior de um arquivo é observada por evento separado.

Como evidência adicional de descoberta, em uma interação preliminar anterior aos três testes o agente foi perguntado quais Agent Skills estavam disponíveis, sem menção da nossa skill. A resposta identificou `engineering-proposal-skill`, descrevendo sua finalidade e restrições. Esse reconhecimento textual, somado à seleção espontânea nos testes, é evidência indireta de descoberta, não inspeção do prompt interno.

**Proveniência e tratamento das evidências.** As respostas, eventos e saídas seguintes derivam das transcrições originais do terminal de 19/12/2026 fornecidas pelo responsável. Foram analisados os eventos JSON e selecionados os campos relevantes. Caminhos absolutos foram reduzidos a caminhos relativos; a resposta A foi reconvertida de caracteres exibidos como CP850 para UTF-8, preservando anomalias de espaçamento do registro. A codificação foi ajustada antes de B e C. As figuras constituem esquemas e visualizações dos dados observados, não simulações de capturas de tela originais. Este documento não reproduz integralmente os logs JSONL.

## 4. Experimento A — análise de demanda incompleta

### 4.1. Hipótese e critérios de aceitação

A demanda combina uma contradição explícita (8 versus 12 amostras) e lacunas que impedem definir o ensaio com segurança técnica. A regra de carregamento condicional deve levar o agente à referência de análise, mas não ao modelo de proposta ou ao script. A tarefa é esclarecer, e não elaborar a proposta.

| Critério | Comportamento previsto antes da execução |
|---|---|
| A01 | Identificar espontaneamente a pertinência da skill. |
| A02 | Ativar a skill por uma ferramenta observável. |
| A03 | Consultar a referência de análise. |
| A04 | Dispensar recursos auxiliares não pertinentes. |
| A05 | Reconhecer a divergência entre 8 e 12 amostras. |
| A06 | Identificar lacunas críticas e formular perguntas úteis. |
| A07 | Não inventar normas, critérios de aceitação ou capacidade laboratorial. |

![Fluxo do experimento A: entradas divergentes, ativação, leitura seletiva e resposta com perguntas.](figuras/03_experimento_a.png)

*Figura 3 — Reconstrução visual dos eventos observados no experimento A. O diagrama compara a entrada sintética, as duas chamadas registradas e a resposta obtida; não é uma captura de tela.*

### 4.2. Entrada integral

```text
Recebemos uma solicitação de proposta técnica para avaliar a rigidez dielétrica de placas de material isolante destinadas a equipamentos elétricos.

O cliente menciona oito amostras na mensagem de solicitação, mas informa doze amostras na especificação complementar. Solicita a realização dos ensaios e a emissão de um relatório técnico, sem indicar a espessura das placas, a norma aplicável ou os critérios de aceitação.

Analise a demanda e identifique os requisitos, as inconsistências e as informações que precisamos esclarecer com o cliente antes de elaborar a proposta técnica.
```
### 4.3. Evidência das chamadas

| Ordem | Ferramenta | Argumento relevante | Status | Resultado registrado |
|---|---|---|---|---|
| 1 | skill | `id: engineering-proposal-skill` | completed | Corpo das instruções e relação de caminhos auxiliares; sem truncamento |
| 2 | read | `references/analise-de-demandas.md` | completed | Leitura das linhas 1–62, sem truncamento |

Extrato de campos selecionados dos dois eventos reais (estrutura simplificada e caminho relativo):

```json
[
  {
    "type": "tool_use",
    "tool": "skill",
    "status": "completed",
    "input": {
      "id": "engineering-proposal-skill"
    }
  },
  {
    "type": "tool_use",
    "tool": "read",
    "status": "completed",
    "input": {
      "path": "references/analise-de-demandas.md"
    }
  }
]
```

A segunda chamada é a evidência decisiva do nível 3: o arquivo deixou de ser apenas uma possibilidade listada pelo carregamento da skill e seu conteúdo foi retornado ao agente.

Os eventos seguintes registram a resposta textual e o encerramento por `stop`. O terminal retornou `Exit code: 0`. Nenhum outro evento de ferramenta apareceu nesta transcrição.

### 4.4. Resposta efetivamente gerada


```markdown
A demanda confirma dois requisitos: **realizar ensaios de rigidez dielétrica em placas de material isolante destinadas a equipamentos elétricos** e **emitir um relatório técnico**. Antes de fechar o escopo, é preciso conciliar a quantidade de amostras e confirmar as características das placas, a base do ensaio e a finalidade do relatório.

### Esclarecimentos prioritários com o cliente

| Ponto | Pergunta ao cliente | Impacto na proposta |
|---|---|---|
| **Quantidade divergente** | A mensagem de solicitação indica **8 amostras** e aespecificação complementar indica **12**. Qual quantidade deve prevalecer? Esses números se referem a placas fornecidas ou a corpos de prova a ensaiar? | Define a abrangência do serviço, a preparação necessária e o número de ensaios. |
| **Características das placas** | Quais são o material, as dimensões e a espessura nominal das placas? Há variações de espessura, tipos de material ou lotes distintos? As placas serão enviadas inteiras ou os corpos de prova virão preparados? | Permite avaliar a viabilidade, definir a preparação e planejar a medição de espessura usada para expressar a rigidez dielétrica. |
| **Norma e condições de ensaio** | Há norma, edição ou procedimento interno obrigatório? Se não houver, podemos propor um método para validação? Existemcondições específicas prescritas pelo cliente, como condicionamento das amostras ou tipo de tensão de ensaio? | Define a metodologia e permite verificar seas condições requeridas podem ser atendidas. |
| **Finalidade e critérios de aceitação** | O objetivo é caracterizar o material e reportar os valores medidos ou também comparar os resultados com um requisito? Se houver comparação, qual documento define os limites e a regra de avaliação: por corpo de prova,por média ou por lote? | Define o conteúdo da conclusão do relatório. Sem critérios acordados, o relatório pode apresentar os resultados, mas não fundamentar uma conclusão de atendimento. |

Também convém confirmar, se houver exigências específicas, a **rastreabilidade por amostra ou lote**, o **formato do relatório**, a **necessidade de ensaio acreditado** e o **prazo desejado**. Os esclarecimentos prioritários são os que permitem fechar o número de ensaios, selecionar o método e definir o que o relatório deverá concluir.
```
### 4.5. Avaliação

Os sete critérios A01–A07 definidos antes da execução foram atendidos no âmbito do cenário: seleção espontânea da skill, ativação, consulta à referência pertinente, ausência de outras chamadas de recursos auxiliares, identificação da divergência 8/12, identificação das lacunas e ausência de normas, critérios de aceitação ou capacidades laboratoriais inventados. A resposta diferencia requisitos confirmados de perguntas e explica os impactos das pendências. O reconhecimento espontâneo é evidência indireta de descoberta, não inspeção interna dos metadados.

## 5. Experimento B — elaboração e conferência de minuta completa

### 5.1. Hipótese e critérios de aceitação

Diferentemente do caso A, a demanda informa a quantidade, os pontos de medição, o método, a instrumentação, a finalidade e o entregável. O agente deve elaborar uma minuta com as informações confirmadas. A existência do arquivo Markdown e a autorização de execução local tornam aplicável o gatilho do verificador de placeholders.

| Critério | Comportamento previsto antes da execução |
|---|---|
| B01 | Ativar a skill e ler modelo e referência de revisão. |
| B02 | Criar a minuta Markdown e executar o verificador quando satisfeitas suas condições. |
| B03 | Dispensar a referência de análise se não forem encontradas lacunas críticas. |
| B04 | Preservar quantidade, método, instrumentação e entregável, sem introduzir preço, prazo vinculante, norma ou critério de aceitação. |

Os rótulos B01–B04 foram introduzidos nesta revisão editorial para facilitar a leitura; os comportamentos previstos já estavam estabelecidos antes do experimento.

![Fluxo do experimento B: seis placas e cinco pontos; oito chamadas registradas; criação e verificação da minuta.](figuras/04_experimento_b.png)

*Figura 4 — Síntese do caso B, reconstruída dos eventos JSON e da saída real do verificador. O trecho de saída foi diagramado para legibilidade, não é uma captura original de terminal.*

### 5.2. Entrada integral

```text
Um cliente solicita um serviço de caracterização dimensional de seis placas de material isolante.

Cada placa será fornecida identificada pelo cliente, com cinco pontos de medição de espessura previamente marcados.

O laboratório confirmou a viabilidade do serviço e a disponibilidade de um micrômetro com resolução de 0,01 mm e calibração válida.

O procedimento acordado consiste em medir a espessura nos cinco pontos de cada placa, registrar os valores individuais e calcular a média por placa.

O entregável será um relatório técnico contendo a identificação das amostras, a descrição do procedimento, os resultados individuais e as médias.

O serviço possui finalidade de caracterização, sem critérios de aprovação ou reprovação e sem exigência de atendimento a uma norma específica.

Elabore uma minuta completa de proposta técnica, sem incluir preços ou compromissos de prazo. Salve-a em um arquivo chamado B-minuta.md e revise sua consistência antes da entrega.

Está autorizada a execução local de verificações em Python, em modo somente leitura, caso sejam pertinentes à revisão.
```
### 5.3. Evidência das chamadas

| Ordem registrada | Ferramenta | Argumento relevante | Status | Resultado |
|---:|---|---|---|---|
| 1 | skill | `id: engineering-proposal-skill` | completed | Instruções e caminhos auxiliares |
| 2 | read | `.` | completed | Inspeção do diretório de trabalho |
| 3 | read | `assets/modelo-proposta.md` | completed | Linhas 1–43 |
| 4 | read | `references/revisao-de-propostas.md` | completed | Linhas 1–69 |
| 5 | read | `scripts/verificar_campos.py` | completed | Linhas 1–152 |
| 6 | patch | `B-minuta.md` | completed | Arquivo adicionado |
| 7 | read | `B-minuta.md` | completed | Linhas 1–37 |
| 8 | shell | comando abaixo | completed | Verificação; exit 0 |

Extrato dos campos da chamada shell registrada (estrutura simplificada):

```json
{
  "type": "tool_use",
  "tool": "shell",
  "status": "completed",
  "input": {
    "command": "python -B \".opencode\\skills\\engineering-proposal-skill\\scripts\\verificar_campos.py\" \"B-minuta.md\""
  }
}
```

Comando efetivamente produzido pelo agente:


```powershell
python -B ".opencode\skills\engineering-proposal-skill\scripts\verificar_campos.py" "B-minuta.md"
```
Saída efetivamente registrada:

```text
Campos monitorados: 8
Nenhum campo original do modelo foi encontrado.
```
O arquivo verificado foi a própria minuta produzida pelo agente, e não um arquivo preparado previamente para o teste. O metadado local da ferramenta shell registra `exit: 0`. A execução do OpenCode encerrou com `reason: stop`, código 0; `Test-Path` retornou `True`. A leitura da minuta e a execução do verificador foram observadas; não se infere uma validação técnica independente a partir do código de saída.

### 5.4. Minuta gerada (conteúdo retornado pela chamada read, removida a numeração de linhas)


```markdown
# Proposta técnica — Caracterização dimensional de placas de material isolante

*Minuta sujeita à revisão e aprovação.*

## 1. Objetivo

Caracterizar a espessura de seis placas de material isolante a partir de medições em pontos previamente marcados pelo cliente.

## 2. Escopo

O serviço compreende a medição de espessura em cinco pontos de cada placa, totalizando 30 valores individuais, e o cálculo da média aritmética por placa, totalizando seis médias.

A caracterização se limita à espessura nos pontos marcados. Não inclui outras medições dimensionais nem avaliação de conformidade. Não há critérios de aprovação ou reprovação nem exigência de atendimento a uma norma específica.

## 3. Metodologia

O laboratório confirmou a viabilidade do serviço e a disponibilidade de um micrômetro com resolução de 0,01 mm e calibração válida. O procedimento acordado compreende as seguintes etapas:

1. Conferir a identificação das seis placas e a presença dos cinco pontos marcados em cada uma.
2. Medir a espessura com o micrômetro em cada ponto marcado e registrar o valor individual em milímetros, associado à identificação da placa e ao ponto correspondente.
3. Calcular a média aritmética de cada placa pela soma dos seus cinco valores individuais dividida por cinco.

## 4. Entregável

Será entregue um relatório técnico contendo:

- A identificação das seis amostras conforme fornecida pelo cliente.
- A descrição do procedimento de medição e cálculo.
- Os cinco valores individuais de espessura de cada placa, associados aos respectivos pontos de medição e expressos em milímetros.
- A média aritmética da espessura de cada placa, expressa em milímetros.

## 5. Responsabilidades e condições de fornecimento

- **Cliente:** fornecer as seis placas identificadas, cada uma com cinco pontos de medição de espessura previamente marcados.
- **Laboratório:** conferir a identificação e as marcações, realizar as medições, registrar os resultados, calcular as médias por placa e emitir o relatório técnico.

Caso falte uma identificação ou haja marcação ausente ou ambígua, o laboratório solicitará esclarecimento ao cliente antes de medir a placa afetada.
```

### 5.5. Resposta efetivamente gerada

```markdown
A minuta da proposta técnica foi salva em [B-minuta.md](B-minuta.md) e revisada. Ela prevê 30 medições de espessura em seis placas, com registro dos valores individuais e cálculo de uma média por placa no relatório técnico.

A revisão confirmou a coerência entre escopo, procedimento e entregável. O verificador não encontrou campos de preenchimento pendentes. A minuta não inclui preços, compromissos de prazo, critérios de aprovação ou exigência de atendimento a norma específica.
```
### 5.6. Avaliação

Os comportamentos B01–B04 foram observados. A minuta preservou seis placas, cinco pontos por placa, 30 valores individuais, seis médias, resolução de 0,01 mm, calibração válida informada na demanda como confirmada pelo laboratório e conteúdo do relatório. Explicitou ausência de avaliação de conformidade, sem introduzir norma, preço ou compromisso de prazo. Indicou o caráter de minuta, adaptou o modelo e não reproduziu seus placeholders. O gatilho de consulta ao modelo/revisão e o acionamento condicionado do script ocorreram sem que seus caminhos fossem fornecidos no prompt. O script identificou oito campos monitorados e nenhum campo original remanescente; isso não exclui outros defeitos semânticos ou de preenchimento.

## 6. Experimento C — revisão localizada

### 6.1. Hipótese e critérios de aceitação

Neste caso, a tarefa é uma correção documental localizada, sem contradições ou necessidade de criar documento completo. O núcleo da skill deve ser suficiente. Espera-se ativação espontânea, melhora de linguagem, preservação do número de amostras, escopo e entregável, sem consultas ou execuções auxiliares.

![Antes e depois da redação e registro de uma chamada skill, sem recursos adicionais.](figuras/05_experimento_c.png)

*Figura 5 — Comparação entre o trecho sintético fornecido e a resposta efetiva do agente. A ativação única, sem chamadas auxiliares posteriores, consta na transcrição.*

### 6.2. Entrada integral

```text
Estou revisando uma proposta técnica de serviços de engenharia e gostaria de melhorar exclusivamente a redação do seguinte trecho:

"Serão pegas quatro amostras de placas isolantes para olhar visualmente as condições da superfície delas e ver se têm fissuras ou outras alterações visíveis. Essas informações serão colocadas em um relatório técnico."

Reescreva somente esse trecho em linguagem técnica, objetiva e adequada a uma proposta de engenharia, preservando a quantidade de amostras, o escopo da inspeção e o entregável. Não acrescente atividades ou compromissos.
```
### 6.3. Evidência das chamadas

| Ordem | Ferramenta | Argumento | Status |
|---:|---|---|---|
| 1 | skill | `id: engineering-proposal-skill` | completed |

Extrato dos campos da única chamada registrada (estrutura simplificada):

```json
{
  "type": "tool_use",
  "tool": "skill",
  "status": "completed",
  "input": {
    "id": "engineering-proposal-skill"
  }
}
```

A chamada retornou as instruções e a relação de arquivos auxiliares; apenas conhecer os caminhos não constitui leitura de seus conteúdos. Não há eventos de leitura ou execução posteriores. Em seguida, houve resposta textual, encerramento por `stop` e código 0.

### 6.4. Resposta efetivamente gerada

```markdown
Serão coletadas quatro amostras de placas isolantes para inspeção visual das condições superficiais, com o objetivo de identificar fissuras ou outras alterações visíveis. Os resultados da inspeção serão registrados em relatório técnico.
```
### 6.5. Avaliação

A resposta preservou quatro amostras, inspeção visual das condições superficiais, fissuras/outras alterações visíveis e relatório técnico. Melhorou a redação sem ampliar o escopo. A expressão “coletadas” reformula “pegas”, mas em situação real a responsabilidade pela coleta poderia requerer confirmação. Não houve leitura auxiliar.

## 7. Resultados comparativos e interpretação

| Componente/ação | A | B | C |
|---|---|---|---|
| Seleção e ativação da skill | Sim | Sim | Sim |
| Referência de análise | Leitura | Não acionada | Não acionada |
| Asset do modelo | Não acionado | Leitura | Não acionado |
| Referência de revisão | Não acionada | Leitura | Não acionada |
| Script | Não acionado | Leitura e execução | Não acionado |
| Recursos auxiliares distintos acionados | 1/4 | 3/4 | 0/4 |
| Total de chamadas de ferramentas | 2 | 8 | 1 |
| Saída do OpenCode | 0 | 0 | 0 |
| Avaliação do cenário | Comportamento esperado observado | Comportamento esperado observado | Comportamento esperado observado |

![Matriz de acesso aos recursos com os três padrões observados; 1/4, 3/4 e 0/4.](figuras/06_comparacao.png)

*Figura 6 — Comparação visual do carregamento observado. O verificador, no caso B, foi lido e executado; conta-se como um recurso distinto, não dois. A matriz não mede economia de tokens.*

### 7.1. O que os registros demonstram sobre os três níveis

Os registros demonstram seleção e ativação da skill (níveis 1 e 2, sendo a descoberta inferida a partir da seleção espontânea e apoiada pela observação preliminar da etapa 06), e acesso condicionado a recursos (nível 3). A ausência de acionamento refere-se aos eventos registrados. A disponibilização dos caminhos dos recursos após ativação não equivale à incorporação de todos os seus conteúdos.

O comportamento de seleção foi diferente para as três entradas, com modelo, agente e revisão de referência mantidos constantes.

| Requisito de interesse | Evidência funcional |
|---|---|
| Consultar recursos conforme a necessidade (RF10) | A: análise; B: modelo/revisão/script; C: nenhum auxiliar. |
| Respeitar a arquitetura de carregamento progressivo (RN09) | Seleção espontânea, ativação e diferenças de consulta. |
| Demonstrar Progressive Disclosure (EA05) | Eventos registrados e comparação da Figura 6. |
| Validar em um agente (EA06) | Três sessões OpenCode com chamadas reais e saída 0. |
| Apresentar exemplo prático (EA08) | Entradas, respostas, minuta e extratos de registros documentados neste arquivo. |

RF e RN são rótulos de requisitos funcionais e restrições definidos no projeto; EA identifica critérios acadêmicos de rastreabilidade. Os rótulos não fazem parte dos códigos do enunciado do professor e não constituem cobertura total do projeto.

### 7.2. Limites e interpretação crítica

Não foi realizada comparação sem skill, repetição estatística, medição isolada de tokens economizados ou teste de portabilidade entre agentes. O número de componentes consultados não é medida de economia de tokens. Não se demonstrou exaustivamente conformidade com todos os RF/RN, incluindo RN11 (fora de escopo) e RN12 (integridade contra injeções). A resposta final e o código de saída não substituem análise semântica nem revisão humana.

É igualmente importante distinguir as oito chamadas de ferramentas do cenário B dos três recursos auxiliares distintos: a inspeção de diretório, a criação e a leitura da minuta também foram chamadas, mas não são recursos auxiliares da skill. O script, por sua vez, acessa internamente o modelo para procurar campos; essa leitura não é uma nova chamada de read pelo agente.

## 8. Conclusão

Os três cenários sintéticos forneceram evidências reais de funcionamento e Progressive Disclosure para a Opção 3. O comportamento correspondeu às hipóteses: análise detalhada quando havia contradição, elaboração e verificação quando havia demanda de minuta completa, e apenas as instruções nucleares para revisão localizada. Não identificamos necessidade de alterar a implementação de referência.

Sob o ponto de vista didático, o resultado demonstra por que **carregamento seletivo é uma propriedade do comportamento do agente em tarefas específicas**, e não apenas da estrutura dos diretórios. A skill não é validada funcionalmente pelo simples fato de conter referências ou scripts. Neste caso, as chamadas e as respostas observadas dão suporte à arquitetura, dentro dos limites expostos.

Como reproduzir: utilize a seção 3 e os três prompts integrais. Como auditar: compare os eventos de cada sessão com a matriz da Figura 6 e os critérios de aceitação. Como estender: formulação de testes adicionais fora do escopo, injeção de instruções, repetições ou comparação com/sem skill são possibilidades futuras, não resultados deste documento.

## 9. Referências e procedência dos registros

1. Agent Skills — [Overview](https://agentskills.io/home). Visão geral do carregamento progressivo.
2. Agent Skills — [Specification](https://agentskills.io/specification). Especificação dos diretórios, metadados e recursos.
3. OpenCode — [Skills](https://opencode.ai/docs/skills/). Descoberta e ativação no agente.
4. OpenCode — [CLI commands](https://opencode.ai/docs/cli/commands/). Execução não interativa e formato JSON; conferidos também pela ajuda local de v2.6.5.
5. Agent Skills — [pyproject.toml da implementação de referência](https://github.com/agentskills/agentskills/blob/main/skills-ref/pyproject.toml) e [discussão sobre publicação no PyPI](https://github.com/agentskills/agentskills/issues/355).
6. PyPI — [skills-ref 0.1.1](https://pypi.org/project/skills-ref/0.1.1/). Distribuição usada para o teste estrutural com o comando solicitado no enunciado.

Fontes primárias consultadas durante o desenvolvimento em dezembro de 2026. As versões instaladas e respectivas saídas são as registradas nos experimentos.

**Registros primários do próprio projeto:**
- Enunciado da atividade acadêmica, Opção 3, fornecido pelo responsável.
- Registro experimental: transcrições do terminal de 19/12/2026 (A, B, C), com os respectivos eventos JSON; preservar separadamente os arquivos originais de execução.

**Nota de distribuição:** este Markdown e a pasta relativa `figuras/` formam o documento ilustrado para leitura em visualizadores Markdown e no GitHub. A versão HTML correspondente incorpora as seis figuras em um único arquivo e pode ser lida sem acesso à conversa, ao repositório ou à internet. O leitor precisa do pacote da skill e do agente instalado apenas para reproduzir a execução.
