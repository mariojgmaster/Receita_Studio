# TXT — Tipografia

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## TXT-01 — Editar textos diretamente no canvas

**Base:** Não localizado · **Fase:** 2

**Aceite:** Duplo clique abre editor sobre o objeto no mesmo zoom/posição; confirma edição sem perder estilo e suporta IME/acentos.

## TXT-02 — Formatação parcial

**Base:** Não localizado · **Fase:** 2

**Aceite:** Selecionar trecho aplica fonte, tamanho, cor, peso e itálico só ao intervalo; exportação mantém runs.

## TXT-03 — Importar fontes próprias

**Base:** Não localizado · **Fase:** 2

**Aceite:** Validar formatos, tamanho e licença de embedding; preservar arquivo e usar mesma fonte na prévia/PDF.

## TXT-04 — Biblioteca de fontes online

**Base:** Não localizado · **Fase:** 2

**Aceite:** Catálogo pesquisável com licença; armazenar fontes permitidas localmente; funcionar offline após instalação.

## TXT-05 — Espaçamento de letras e linhas

**Base:** Não localizado · **Fase:** 2

**Aceite:** Controles precisos alteram layout e quebra de linhas; visualização e PDF coincidem.

## TXT-06 — Alinhamento e justificação

**Base:** Não localizado · **Fase:** 2

**Aceite:** Esquerda, centro, direita, justificado por parágrafo; última linha e espaçamento previsíveis.

## TXT-07 — Listas numeradas e marcadores personalizados

**Base:** Parcial · **Fase:** 2

**Aceite:** Alterar estilo de marcador/número, recuo e continuidade; conteúdo e numeração preservados.

## TXT-08 — Estilos tipográficos reutilizáveis

**Base:** Não localizado · **Fase:** 2

**Aceite:** Criar, aplicar e atualizar estilo vinculado com overrides locais; alterações em lote reversíveis.

## TXT-09 — Redimensionamento automático de caixas

**Base:** Não localizado · **Fase:** 2

**Aceite:** Modos largura fixa/altura automática, tamanho fixo com overflow e ajuste explícito; sem cortar texto silenciosamente.

## TXT-10 — Texto em múltiplas colunas

**Base:** Parcial · **Fase:** 2

**Aceite:** Objeto textual com quantidade, gap e ordem de fluxo; sem confundir com colunas fixas de receitas.

## TXT-11 — Texto curvado ou circular

**Base:** Não localizado · **Fase:** 2

**Aceite:** Editar texto, arco/raio, orientação e espaçamento; exportar texto ou vetor fiel, avisando eventual conversão.

**Refinamento de TXT-01:** HOM-08 em `15-canvas-refinement-ii.md` especifica reconhecimento por ID de objeto, edição via Enter e histórico transacional. Formatação parcial permanece pendente.
