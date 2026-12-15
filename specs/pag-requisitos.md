# PAG — Gerenciamento editorial

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## PAG-01 — Miniaturas reais

**Base:** Parcial · **Fase:** 3

**Aceite:** Renderizar miniatura de cada página por revisão; atualização incremental, sem carregar 250 páginas inteiras.

## PAG-02 — Reordenar páginas por arraste

**Base:** Parcial · **Fase:** 3

**Aceite:** Drag lista/mosaico altera ordem, atualiza índice e links; undo único.

## PAG-03 — Selecionar páginas não consecutivas

**Base:** Parcial · **Fase:** 3

**Aceite:** Ctrl/Shift e caixas de seleção com indicação de alcance; seleção persistente ao filtrar.

## PAG-04 — Duplicar páginas e capítulos

**Base:** Parcial · **Fase:** 3

**Aceite:** Remapear IDs internos, receitas, categorias e combinações; não criar referências órfãs.

## PAG-05 — Copiar elementos para várias páginas

**Base:** Não localizado · **Fase:** 3

**Aceite:** Prévia de destinos, coordenadas e referências; ação atômica com IDs únicos.

## PAG-06 — Edição em lote por capítulo/tipo

**Base:** Parcial · **Fase:** 3

**Aceite:** Oferecer alteração de equivalentes ou substituição de estrutura; prévia de diff, locks e exceções, undo integral.

## PAG-07 — Páginas-mestre

**Base:** Não localizado · **Fase:** 3

**Aceite:** Vínculo com versão do mestre, atualização em cascata, override ou desvinculação por objeto.

## PAG-08 — Salvar página como template

**Base:** Não localizado · **Fase:** 3

**Aceite:** Salvar estrutura e slots sem incorporar conteúdo pessoal por padrão; instanciar preservando receita destino.

## PAG-09 — Importar páginas de outros livros

**Base:** Não localizado · **Fase:** 3

**Aceite:** Mapear ativos, fontes, capítulos, IDs e dependências; confirmar conflitos, preservar projeto origem.

## PAG-10 — Visualização dupla

**Base:** Não localizado · **Fase:** 3

**Aceite:** Exibir páginas esquerda/direita e capa isolada conforme ordem; edição inequívoca da página ativa.

## PAG-11 — Mosaico geral

**Base:** Não localizado · **Fase:** 3

**Aceite:** Miniaturas virtualizadas, seleção, arraste e zoom; sem perda de alterações.
