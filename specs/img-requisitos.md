# IMG — Fotografia e acervo

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## IMG-01 — Recortar imagens diretamente no canvas

**Base:** Não localizado · **Fase:** 2

**Aceite:** Modo de crop com alças independentes; confirmar/cancelar; original nunca modificado.

## IMG-02 — Mover foto dentro da moldura

**Base:** Parcial · **Fase:** 2

**Aceite:** Pan em X/Y e zoom dentro do frame sem mudar suas coordenadas; reset e preflight de pixels descobertos.

## IMG-03 — Substituir mantendo enquadramento

**Base:** Parcial · **Fase:** 2

**Aceite:** Substituir asset mantendo frame, rotação e crop normalizado; adaptar proporção sem distorcer.

## IMG-04 — Molduras circulares e outros formatos

**Base:** Não localizado · **Fase:** 2

**Aceite:** Máscaras reais círculo, retângulo e formatos previstos; imagem e moldura editáveis separadamente.

## IMG-05 — Brilho, contraste, saturação e temperatura

**Base:** Não localizado · **Fase:** 2

**Aceite:** Parâmetros não destrutivos, reset individual e render consistente no PDF.

## IMG-06 — Filtros fotográficos

**Base:** Não localizado · **Fase:** 2

**Aceite:** Presets editáveis não destrutivos, com miniaturas e resultado equivalente no PDF.

## IMG-07 — Bordas, sombras e cantos

**Base:** Não localizado · **Fase:** 2

**Aceite:** Editar contorno, raio, cor, blur e deslocamento; não alterar imagem original.

## IMG-08 — Inversão horizontal e vertical

**Base:** Não localizado · **Fase:** 2

**Aceite:** Flip da imagem sem inverter texto nem moldura; combinação com crop/rotação consistente.

## IMG-09 — Remoção automática de fundo

**Base:** Não localizado · **Fase:** 5

**Aceite:** Gerar máscara/derivada transparente revisável; manter original; falha ou falta de modelo explícita, sem enviar foto a terceiros sem autorização.

## IMG-10 — Transparência e mesclagem

**Base:** Parcial · **Fase:** 2

**Aceite:** Opacidade 0–100 e modos suportados testados no editor e PDF; avisar rasterização necessária.

## IMG-11 — Biblioteca global reutilizável

**Base:** Parcial · **Fase:** 3

**Aceite:** Pesquisar, favoritar e inserir recurso em qualquer livro por ID, sem duplicar bytes; exclusão protege referências.
