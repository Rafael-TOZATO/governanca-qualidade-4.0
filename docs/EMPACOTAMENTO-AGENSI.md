# Empacotamento para Agensi

## Arquivo de distribuição

O pacote comercial é gerado a partir dos arquivos versionados neste repositório. A lista de inclusão é controlada pelo script `scripts/validate_skill.py`.

Conteúdo incluído:

- `SKILL.md`
- `docs/GUIA-DE-USO.md`
- `templates/registro-nao-conformidade.md`
- `templates/plano-auditoria.md`
- `templates/matriz-riscos-processo.md`
- `templates/catalogo-indicadores.md`
- `examples/caso-didatico-nao-conformidade.md`

O `README.md`, o guia comercial e o plano interno de validação não integram o ZIP do comprador.

## Gerar e validar

Requer Python 3, sem dependências externas.

Na raiz do repositório, execute:

```bash
python scripts/validate_skill.py
```

O comando verifica os campos obrigatórios do frontmatter, os links locais em Markdown, a existência dos arquivos selecionados, a segurança dos caminhos e a integridade do ZIP. O pacote é salvo em `dist/industrial-quality-governance-4.0-agensi.zip`.

Para escolher outro destino:

```bash
python scripts/validate_skill.py --output /caminho/industrial-quality-governance-4.0-agensi.zip
```

## Limites da validação

A validação automatizada é estrutural. Ela não substitui os testes comportamentais V01–V08 em um agente compatível, a revisão de conteúdo da Agensi, a análise humana da plataforma ou a aprovação do listing. Não registrar esses testes como aprovados sem execução e evidências.

## Conteúdo comercial

O cadastro na plataforma deve usar texto próprio do listing, sem links externos nos campos de descrição comercial quando as regras da plataforma assim determinarem. O caso didático incluído é explicitamente fictício e não deve ser apresentado como resultado de cliente.
