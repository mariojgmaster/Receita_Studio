# ALG — Alinhamento e precisão

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## ALG-01 — Guias inteligentes durante movimento

**Base:** Não localizado · **Fase:** 1

**Aceite:** Guias de centro e bordas da página aparecem automaticamente em proximidade; Alt ativa referência a outros objetos; desaparecem ao terminar.

## ALG-02 — Réguas horizontais e verticais

**Base:** Não localizado · **Fase:** 1

**Aceite:** Réguas seguem origem, zoom, pan e unidade; marcação corresponde à posição real da página.

## ALG-03 — Guias personalizadas arrastáveis

**Base:** Não localizado · **Fase:** 1

**Aceite:** Arrastar da régua cria guia; mover/excluir/bloquear e salvar por página; nunca exportar guias.

## ALG-04 — Grade configurável

**Base:** Não localizado · **Fase:** 1

**Aceite:** Definir espaçamento, visibilidade e encaixe independentes; zoom não altera unidade real.

## ALG-05 — Encaixe magnético

**Base:** Não localizado · **Fase:** 1

**Aceite:** Encaixe em alvos válidos dentro de tolerância em pixels de tela; não altera geometria sem gesto; Alt não duplica objeto.

## ALG-06 — Alinhamento horizontal e vertical

**Base:** Não localizado · **Fase:** 1

**Aceite:** Ações esquerda/centro/direita/topo/meio/base com referência página, seleção ou objeto-chave; preserva dimensões.

## ALG-07 — Distribuição uniforme

**Base:** Não localizado · **Fase:** 1

**Aceite:** Três ou mais objetos mantêm extremos e intervalos iguais, nos dois eixos; bloqueados não são movidos.

## ALG-08 — Controle numérico de posição e dimensões

**Base:** Parcial · **Fase:** 1

**Aceite:** X/Y/W/H aceitam precisão decimal, negativos em X/Y e W/H acima da página; resultado idêntico ao gesto.

## ALG-09 — Milímetros, centímetros e pixels

**Base:** Não localizado · **Fase:** 1

**Aceite:** Conversão usa 96 CSS px/pol; alternar unidade não altera geometria persistida nem cria drift.

## ALG-10 — Margens, sangria e áreas de segurança visíveis

**Base:** Não localizado · **Fase:** 1

**Aceite:** Linhas distintas, configuráveis e alternáveis; recorte só na prévia/exportação; guias nunca impressas.

### Refinamentos da homologação
ALG-01/05/08: aplicar HOM-01, HOM-04 e HOM-05 de `12-homologacao-canvas.md`.

**Refinamento de ALG-01/ALG-05:** veja HOM-10 em `15-canvas-refinement-ii.md`: encaixe relativo com prioridade para referência sob o cursor, captura/liberação em pixels de tela e linha ativa sólida.
