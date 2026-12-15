# Canvas Lab — revisão de homologação 0.2.0-alpha.3

Base: alpha.2. Feedback de 15/12/2026. Escopo: laboratório isolado; não altera o editor React/Konva nem os livros. Acrescenta critérios às specs existentes, não substitui requisitos.

| ID | Specs | Critério de aceite |
|---|---|---|
| HOM-01 | ALG-01/05, CAN-04 | Durante snap relativo com Alt, cada objeto referenciado recebe contorno verde-água e preenchimento sutil. Ao manter Shift e passar sobre um objeto selecionável, há destaque lilás distinto da seleção azul. Destaques não alteram conteúdo nem histórico. |
| HOM-02 | CAN-04 | Marquee iniciado no espaço vazio: arrastar para esquerda, verde translúcido, seleciona qualquer objeto cujo retângulo rotacionado intercepte a área, inclusive por toque; para direita, azul translúcido, exige os quatro vértices dentro. Shift acrescenta à seleção prévia; Esc restaura a seleção anterior. Ocultos e bloqueados em posição/tamanho não entram pelo marquee. |
| HOM-03 | CAN-02, CAN-08 | Oito alças no contorno coletivo; cada objeto mantém ordem, rotação e posição relativa transformada. Âncora oposta fixa; sem clamp no papel. Shift preserva proporções. Se houver rotação não alinhada a 0/180°, escala uniforme evita cisalhamento. Bloqueio de tamanho/posição de qualquer membro desabilita as alças coletivas. Uma operação no histórico. |
| HOM-04 | CAN-03, ALG-05 | Exibir ângulo durante rotação e estado de snap. Múltiplos de 45° (incluindo 0/360) atraem dentro de 4°, liberam após 7°; fora da faixa ângulo livre. Checkbox de encaixe desativa o snap. Rotação coletiva também preserva distâncias. |
| HOM-05 | CAN-01, ALG-01/08 | Setas deslocam seleção em 1 px lógico (0,26458 mm), Shift+setas em 10 px lógicos; independentes do zoom, sem encaixe que impeça ajuste fino. Posição bloqueada não muda. Alt mostra centros do objeto não selecionado sob o cursor, com destaque; soltar Alt ou retirar cursor limpa as referências. Cada evento de teclado é uma operação no histórico. |

## Evidências
- `tests/homologation.test.mjs`: 8 testes novos (marquee direcional, geometria girada, exclusões, oito alças coletivas, escala uniforme, ângulos/snap, rotação coletiva e nudge/undo). 30 testes Node passaram, 0 falhas, 0 skips.
- `node --check` nos módulos alterados; HTTP da rota do laboratório verificado.
- Playwright/Chromium: navegação local bloqueada por `ERR_BLOCKED_BY_ADMINISTRATOR`. Destaques, eventos de ponteiro e interação visual precisam de homologação local. Não declarar os critérios visuais homologados.

## Roteiro manual
1. Shift sobre título/foto sem clicar: conferir destaque lilás; clicar para acrescentar/remover.
2. Arrastar do vazio nos dois sentidos sobre parte da foto e do título: verde deve aceitar toque, azul apenas contenção. Shift+marquee acrescenta; Esc cancela.
3. Selecionar dois objetos, usar oito alças coletivas; conferir deslocamento e proporções, inclusive objeto maior que o papel. Shift e objeto girado preservam proporções. Undo restaura ambos.
4. Girar um objeto e observar indicador angular; passar por 0°, 45°, 90° e verificar atração/liberação. Desativar encaixe para ângulo arbitrário.
5. Selecionar dois objetos e usar setas, Shift+setas, vários níveis de zoom. Manter cursor sobre um terceiro objeto, pressionar Alt e usar setas. Conferir guias e destaque; soltar Alt limpa.
6. Repetir os oito critérios anteriores de `11-foundation-evidence.md` e carregar receita real. Nenhuma alteração deve persistir no livro.

## Decisões e limites
Marquee usa o retângulo geométrico de cada objeto, não transparência pixel a pixel; grupos hierárquicos reais ainda não implementados. Transformação coletiva é temporária, não cria grupo persistente. Nudge não encaixa automaticamente; guias de referência são visuais para permitir controle fino. O passo é em pixels lógicos de 96 DPI, não pixels da tela. O laboratório permanece sem persistência/exportação de cena e a migração do editor principal continua pendente. Não foram adicionados workflows.
