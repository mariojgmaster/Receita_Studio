# LYR — Camadas e grupos

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## LYR-01 — Painel hierárquico de camadas

**Base:** Parcial · **Fase:** 1

**Aceite:** Árvore ordenada por z, grupos e filhos expansíveis; seleção sincronizada com canvas.

## LYR-02 — Renomear elementos e grupos

**Base:** Não localizado · **Fase:** 1

**Aceite:** Nome independente do conteúdo e ID; persistir em JSON/SQLite e histórico.

## LYR-03 — Reordenar camadas por arraste

**Base:** Não localizado · **Fase:** 1

**Aceite:** Drag na árvore altera z/parent explicitamente; impedir ciclos; aparência atualiza na hora.

## LYR-04 — Ocultar e exibir

**Base:** Não localizado · **Fase:** 1

**Aceite:** Objeto oculto não aparece no canvas, hit-test nem PDF; objetos obrigatórios ocultos disparam erro crítico.

## LYR-05 — Selecionar pelo painel

**Base:** Parcial · **Fase:** 1

**Aceite:** Selecionar folha específica mesmo sob objeto/fora do papel; Shift permite seleção múltipla.

## LYR-06 — Frente e trás

**Base:** Parcial · **Fase:** 1

**Aceite:** Quatro comandos de z (subir/descer/topo/fundo) dentro do grupo; ordem determinística.

## LYR-07 — Bloquear grupos inteiros

**Base:** Não localizado · **Fase:** 1

**Aceite:** Bloqueio herdado pelos descendentes, reversível; não pode ser contornado por atalho.

## LYR-08 — Pastas

**Base:** Não localizado · **Fase:** 1

**Aceite:** Pastas organizacionais não alteram transformação nem visibilidade salvo ação explícita; persistem na árvore.

## LYR-09 — Isolar grupo

**Base:** Não localizado · **Fase:** 1

**Aceite:** Duplo clique/Enter entra no grupo, Esc sai; selecionar filhos sem mover grupo involuntariamente.
