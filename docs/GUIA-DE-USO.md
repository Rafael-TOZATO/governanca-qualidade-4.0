# Guia de uso

## Requisitos

- Plataforma ou agente compatível com instruções no padrão `SKILL.md`.
- Acesso aos documentos que o usuário deseja analisar.
- Permissão explícita de leitura e, quando aplicável, gravação no ambiente de trabalho.
- Não é necessária API externa para as funções descritas.

## Ativação

Carregue `SKILL.md` como instrução da habilidade e mantenha os diretórios `templates/` e `examples/` disponíveis para consulta. Em plataformas de upload, confirme se o formato aceito permite incluir arquivos auxiliares. Se aceitar apenas um arquivo, envie o `SKILL.md` e informe que os modelos são recursos separados, sem alegar que foram incorporados.

## Primeiro uso recomendado

Solicite uma tarefa delimitada e forneça os registros relevantes. Exemplo:

> Analise esta não conformidade. Separe fatos, hipóteses e lacunas; proponha contenção, investigação, ações corretivas e critério de verificação de eficácia. Não invente responsáveis, prazos ou resultados.

## Boas práticas de entrada

- Informe processo, produto ou serviço, período e objetivo.
- Identifique a origem dos dados e o significado dos campos.
- Remova dados pessoais e informações comerciais desnecessárias.
- Anexe documentos vigentes e indique sua revisão quando conhecida.
- Informe requisitos internos, contratuais e normativos efetivamente aplicáveis.

## Revisão humana

Revise cálculos, critérios de risco, interpretação normativa, conclusões causais e ações com impacto em segurança, produto ou meio ambiente. A habilidade não substitui aprovação formal nem autoridade técnica.

## Solução de problemas

**A análise ficou genérica:** delimite processo, período, problema e decisão pretendida; forneça evidências.

**O indicador não foi calculado:** verifique se numerador, denominador, unidade, período e regra de contagem estão disponíveis.

**A causa foi apresentada como hipótese:** forneça evidências de teste ou investigação antes de solicitar uma conclusão confirmada.

**O agente não acessa os modelos:** confira se a plataforma disponibiliza os arquivos auxiliares no contexto da habilidade.
