# CAN — Canvas e manipulação

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## CAN-01 — Mover qualquer elemento livremente

**Base:** Parcial · **Fase:** 1

**Aceite:** Arrastar imagem, título, forma ou texto para coordenadas negativas e além da página; seleção acompanha toda a geometria, inclusive fora do papel.

## CAN-02 — Oito alças de redimensionamento

**Base:** Parcial · **Fase:** 1

**Aceite:** Todas as oito alças funcionam, inclusive em objetos rotacionados e maiores que o papel; Shift mantém proporção; mínimo válido sem limitar ao papel.

## CAN-03 — Rotacionar livremente

**Base:** Parcial · **Fase:** 1

**Aceite:** Alça e campo numérico permitem giro contínuo; 360° equivalem a 0°; centro de rotação e caixa permanecem coerentes.

## CAN-04 — Seleção múltipla por Shift e marquee

**Base:** Não localizado · **Fase:** 1

**Aceite:** Shift alterna objetos; retângulo seleciona objetos intersectados conforme direção; objetos ocultos/bloqueados excluídos da seleção por área.

## CAN-05 — Agrupar e desagrupar

**Base:** Não localizado · **Fase:** 1

**Aceite:** Grupo possui ID e transformação própria; desagrupar preserva posição, ordem e aparência; suporta grupos aninhados.

## CAN-06 — Duplicar com Ctrl+D

**Base:** Não localizado · **Fase:** 1

**Aceite:** Gera IDs novos, mantém propriedades e vínculo válido, desloca cópia levemente; uma ação no histórico.

## CAN-07 — Copiar e colar entre páginas

**Base:** Não localizado · **Fase:** 1

**Aceite:** Copia subárvore e recursos, gera IDs, conserva aparência e vínculos válidos; alerta se referência não existir no destino.

## CAN-08 — Bloquear posição, tamanho ou conteúdo separadamente

**Base:** Parcial · **Fase:** 1

**Aceite:** Três bloqueios independentes são respeitados por mouse, teclado, painel, lote e histórico; desbloqueio explícito.

## CAN-09 — Arrastar acervo para a página

**Base:** Não localizado · **Fase:** 1

**Aceite:** Soltar cria objeto de imagem na posição do cursor ou substitui moldura indicada; desfazer remove só a operação.

## CAN-10 — Editar com duplo clique

**Base:** Não localizado · **Fase:** 1

**Aceite:** Texto entra em edição; foto entra em recorte; grupo permite seleção interna; Esc encerra sem seleção indevida.

### Refinamentos da homologação
CAN-01–04 e CAN-08: aplicar HOM-01 a HOM-05 de `12-homologacao-canvas.md`.
