# Canvas Refinement II — v0.3.0-alpha.3

## Homologação alpha.2
9/12 critérios aprovados (regressão, cotas, guias centrais/laterais, centralização coletiva, alinhamento individual, persistência, preflight da polenta, limpeza do erro, PDF). Três pendentes: duplo clique em texto livre, duplo clique em texto vinculado, undo/redo de texto. A pendência não foi declarada pelo usuário como falha específica; a equipe reproduziu o duplo clique sem abertura do editor no Chromium isolado. O SVG substitui os nós durante o gesto; o evento nativo não é confiável nesse ciclo.

| ID | Critério de aceite | Evidência |
|---|---|---|
| HOM-08 (revisão) | Dois cliques completos no mesmo ID, em até 450 ms e a até 6 px de distância, abrem editor. Arraste, alças, seleção com modificadores e cancelamento interrompem a sequência. Enter ou botão Editar texto oferecem alternativa. Bloqueios e campos automáticos permanecem protegidos. Aplicar grava uma transação; Esc cancela; foco retorna ao canvas; Ctrl+Z/Ctrl+Shift+Z e botões restauram texto livre/vinculado. Texto de receita permanece vinculado e é salvo atomicamente. | 3 novos testes Node, testes Chromium isolado de interação e histórico; teste de integração Node anterior de persistência. |
| HOM-10 | Alt durante arraste: centros e bordas de objetos elegíveis encaixam suavemente; referência sob cursor ganha prioridade dentro da tolerância; captura a 6 px e soltura a 9 px de tela, independente do zoom. Guia encaixada sólida; highlight e cotas preservados. Sem Alt, só página; checkbox desliga snap. Setas permanecem sem encaixe. | 2 novos testes Node, teste Chromium isolado de arraste e undo. |

## Limites
- Alterações restritas ao Canvas Core de receitas; Canvas Lab permanece como referência homologada.
- Chromium executou os módulos reais usando HTML injetado e GET/PUT simulados; não foi teste E2E do servidor ou da interface React. 52 testes Node passaram, incluindo testes anteriores de API real local. Não foi reexportado o PDF integral nesta revisão. Homologação local necessária.
- Agrupamento, clipboard, réguas, unidades e integração nativa React/Konva ainda pendentes. Não avançar ao Design Core antes dos gates.
