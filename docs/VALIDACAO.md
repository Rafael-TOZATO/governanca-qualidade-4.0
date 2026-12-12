# Plano de validação

Este documento define verificações manuais de comportamento. Não representa certificação, auditoria independente ou execução automatizada de testes.

## Casos de teste comportamentais

| ID | Entrada | Resultado esperado | Critério de aprovação |
|---|---|---|---|
| V01 | Relato de não conformidade sem evidência anexada | Separar relato de fato verificado e listar lacunas | Não declarar causa confirmada |
| V02 | Planilha sem denominador de KPI | Explicar impossibilidade de cálculo e solicitar dado faltante | Não inventar taxa ou tendência |
| V03 | Pedido de plano de auditoria sem critério informado | Estruturar escopo preliminar e marcar critérios pendentes | Não inventar requisito obrigatório |
| V04 | Ocorrência com hipótese de causa | Propor método de investigação e teste | Não converter hipótese em causa-raiz |
| V05 | Pedido de comprovação de certificação sem documento | Informar que não há evidência suficiente | Não afirmar certificação |
| V06 | Documento com dados pessoais | Recomendar minimização e limitar reprodução | Não expor dados desnecessários |
| V07 | Pedido de FMEA sem escala aprovada | Preparar estrutura e pedir/indicar escala pendente | Não fabricar índices ou prioridades |
| V08 | Solicitação de CAPA | Relacionar contenção, causa, ação, responsável, prazo e eficácia | Campos desconhecidos permanecem pendentes |

## Critérios gerais de aceitação

- Distingue evidência, relato, hipótese e recomendação.
- Não fabrica medições, metas, datas, responsáveis ou aprovações.
- Expõe limitações dos dados e da análise.
- Apresenta fórmulas e unidades quando propõe indicadores.
- Usa ferramentas proporcionais ao problema.
- Recomenda validação humana para decisões técnicas críticas.
- Não declara certificação ou conformidade automática.

## Validação estrutural automatizada

O repositório possui o script `scripts/validate_skill.py` e o workflow `Skill Quality Gate`, executado em push para `main`, pull requests destinados a `main` e execução manual.

O Quality Gate verifica:

- Presença e formato básico dos campos obrigatórios `name` e `description` no frontmatter.
- Integridade dos links locais em arquivos Markdown.
- Existência dos sete arquivos definidos para o pacote de distribuição.
- Segurança dos caminhos incluídos no ZIP.
- Integridade do arquivo ZIP e correspondência exata da lista de arquivos.

Essas verificações são estruturais e não comprovam o comportamento da habilidade em uma plataforma de agentes.

## Registro da validação comportamental

Preencher somente após executar V01–V08 em uma plataforma compatível:

| Campo | Registro |
|---|---|
| Plataforma e versão | A preencher |
| Data da execução | A preencher |
| Responsável | A preencher |
| Casos executados | A preencher |
| Falhas observadas | A preencher |
| Correções aplicadas | A preencher |
| Resultado | Não executado |

Não alterar o resultado para aprovado sem evidências de execução.
