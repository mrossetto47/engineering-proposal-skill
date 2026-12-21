
# Engineering Proposal Skill

Agent Skill para elaboração e revisão de propostas técnicas de serviços de engenharia, desenvolvida com base em conceitos de engenharia de contexto e carregamento progressivo de informações (Progressive Disclosure).

**Versão:** 0.1.0  
**Revisão de referência validada:** `c787159`  
**Idioma:** Português brasileiro

## 1. Contexto e objetivo

Este projeto foi desenvolvido no âmbito da disciplina de Engenharia de Contexto e Projetos de GenAI da pós-graduação da Universidade Federal do Paraná (UFPR).

O objetivo é desenvolver e validar uma habilidade reutilizável para agentes de inteligência artificial, capaz de auxiliar na interpretação de demandas técnicas, na elaboração de propostas de serviços de engenharia e na revisão de sua consistência.

A solução adota o padrão Agent Skills, organizando instruções operacionais e recursos auxiliares de forma modular, com disponibilização progressiva do contexto conforme as necessidades de cada tarefa.

Todos os exemplos e experimentos utilizam dados sintéticos.

## 2. Funcionalidades e limites

A skill foi projetada para:

- Interpretar demandas técnicas;
- Identificar requisitos, lacunas e informações contraditórias;
- Formular solicitações de esclarecimento;
- Estruturar objetivos, escopos, metodologias e entregáveis;
- Elaborar minutas de propostas técnicas;
- Revisar propostas existentes, preservando seu escopo;
- Consultar referências, modelos e ferramentas auxiliares conforme a necessidade.

Não fazem parte de seu escopo a precificação de serviços, a gestão contratual, a emissão de propostas vinculantes ou a certificação de conformidade normativa.

Os documentos produzidos são minutas sujeitas à revisão e à aprovação humana.

## 3. Arquitetura

A solução utiliza três níveis de carregamento progressivo de contexto:

| Nível | Componente | Finalidade |
|---|---|---|
| 1 | Metadados | Permitir que o agente identifique a pertinência da skill para a demanda. |
| 2 | SKILL.md | Disponibilizar as instruções operacionais após a ativação da skill. |
| 3 | Recursos auxiliares | Complementar o contexto ou executar verificações específicas sob demanda. |

A seleção dos recursos auxiliares depende das características da tarefa, evitando a leitura indiscriminada de todos os arquivos disponíveis.

## 4. Estrutura da skill

```text
engineering-proposal-skill/
├── SKILL.md
├── assets/
│   └── modelo-proposta.md
├── references/
│   ├── analise-de-demandas.md
│   └── revisao-de-propostas.md
└── scripts/
    └── verificar_campos.py
```

| Arquivo | Finalidade |
|---|---|
| `SKILL.md` | Metadados, princípios, restrições e procedimento operacional. |
| `assets/modelo-proposta.md` | Estrutura de referência para elaboração de minutas. |
| `references/analise-de-demandas.md` | Orientações complementares para interpretação de demandas, lacunas e conflitos. |
| `references/revisao-de-propostas.md` | Critérios complementares de revisão e consistência. |
| `scripts/verificar_campos.py` | Verificação de campos não preenchidos provenientes do modelo de proposta. |

O script Python complementa a revisão documental, mas não substitui a avaliação técnica ou semântica da proposta.

## 5. Instalação e utilização

A skill pode ser utilizada em agentes compatíveis com a especificação Agent Skills. Sua execução foi demonstrada experimentalmente no OpenCode.

### Instalação no OpenCode

Clone este repositório:

```bash
git clone https://github.com/mrossetto47/engineering-proposal-skill.git
```

Copie o diretório interno `engineering-proposal-skill/`, contendo o arquivo `SKILL.md` e seus recursos auxiliares, para o diretório de skills do projeto em que deseja utilizá-lo.

A estrutura resultante deve ser:

```text
meu-projeto/
└── .opencode/
    └── skills/
        └── engineering-proposal-skill/
            ├── SKILL.md
            ├── assets/
            ├── references/
            └── scripts/
```

Inicie o OpenCode no diretório do projeto e utilize um modelo com suporte às ferramentas necessárias.

A execução do script auxiliar também requer Python disponível no ambiente e autorização para sua utilização. O script utiliza exclusivamente a biblioteca padrão do Python.

### Exemplo de solicitação

> Recebi uma solicitação para realizar ensaios de rigidez dielétrica em placas de material isolante. A quantidade de amostras é divergente entre os documentos recebidos, e não foram informadas as espessuras nem os critérios de aceitação. Analise a demanda e identifique os esclarecimentos necessários antes da elaboração da proposta técnica.

A solicitação não precisa mencionar explicitamente o identificador da skill. Sua pertinência pode ser reconhecida pelo agente a partir dos metadados disponíveis.

## 6. Validação

### 6.1. Validação estrutural

A implementação foi submetida à validação estrutural por meio do comando:

```bash
agentskills validate engineering-proposal-skill
```

Resultado observado:

```text
agentskills, version 0.1.1
Valid skill: engineering-proposal-skill
Exit code: 0
```

O executável `agentskills` utilizado corresponde à distribuição `skills-ref` versão 0.1.1 disponibilizada no PyPI por terceiros.

A evidência da execução está disponível em [Log de validação estrutural](docs/evidencias/validacao-cli.txt).

### 6.2. Validação funcional

A execução foi avaliada em três sessões independentes no seguinte ambiente:

- Agente: OpenCode v2.6.5;
- Modo: Build;
- Modelo: GPT-6.2 Sol;
- Versão da skill: 0.1.0;
- Commit de referência: `c787159`.

Os três cenários foram construídos para avaliar diferentes necessidades de carregamento de contexto.

| Experimento | Tarefa | Recursos auxiliares acionados |
|---|---|---:|
| A | Análise de demanda incompleta | 1 de 4 |
| B | Elaboração e revisão de minuta completa | 3 de 4 |
| C | Revisão textual localizada | 0 de 4 |

Nos três experimentos, foi observada a ativação da skill sem indicação explícita de seu identificador nos prompts.

O experimento B demonstrou também a leitura do modelo de proposta, a consulta à referência de revisão e a execução condicional do script Python.

Os resultados fornecem evidências de carregamento seletivo de recursos nos cenários avaliados.

A descrição do procedimento experimental, as entradas, as respostas e a análise dos resultados estão disponíveis no [Exemplo de execução](docs/exemplo_execucao.md).

## 7. Limitações

A validação estrutural verifica a conformidade da organização e dos metadados da skill, não a correção semântica das propostas produzidas.

Os experimentos funcionais demonstram comportamentos observados nas condições avaliadas. Não constituem uma avaliação estatística, uma garantia de comportamento determinístico ou uma comprovação de compatibilidade com todos os agentes e modelos.

Não foram realizadas medições controladas de economia de tokens, auditorias completas de segurança ou verificações exaustivas de todos os requisitos funcionais.

A utilização em situações reais requer revisão humana e avaliação da adequação ao contexto técnico específico.

## 8. Referências

- [Agent Skills — Visão geral](https://agentskills.io/home)
- [Agent Skills — Especificação](https://agentskills.io/specification)
- [OpenCode — Agent Skills](https://opencode.ai/docs/skills/)
- [skills-ref 0.1.1 — PyPI](https://pypi.org/project/skills-ref/0.1.1/)

## 9. Autoria

**Matheus Brati Rossetto**

Projeto acadêmico: Desenvolvimento e validação de uma Agent Skill para elaboração de propostas técnicas de engenharia.

Disciplina: Engenharia de Contexto e Projetos de GenAI — Pós-graduação UFPR.

