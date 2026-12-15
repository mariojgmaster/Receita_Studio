# Foundation — evidências da alpha.2

Base: `c1a229db849f17cd5a5783bc66e7e7c1cbb7a449`. Escopo: início da F0, protótipo isolado de parte da F1. Specs aprovadas preservadas; nenhum requisito eliminado.

| Item | Evidência | Estado |
|---|---|---|
| CAN-01/02, ALG-08 | `geometry.mjs`, QA-01/02/05: x negativo, largura 260 mm, oito alças, pivô oposto e rotação | Núcleo testado; interação no navegador pendente |
| CAN-03/04, LYR-05 | `scene.mjs`, IDs separados, hit-test por retângulo rotacionado, QA-03 | Protótipo; seleção de grupos/isolamento ainda pendentes |
| ALG-01/05 | `snap`, 6 px captura / 10 px liberação, Alt inclui outros alvos; QA-04 | Núcleo testado, drag real pendente |
| DEC-10 | `resolveText` lê dados de receita sem alterar geometria/estilo | Testado em memória; integração editorial pendente |
| UX-08, CAN-08 | `history` e `updateNode`, validação e undo/redo | Protótipo; histórico persistente e lock UI ainda pendentes |
| BASE-02/03, QA-09 | `migrationPreview` retém origem integral e converte geometria antiga sem clamp | Prévia, não migração produtiva; seed 60 páginas verificado |
| F0 | 22 testes Node (11 regressão + 11 novos) | PASS |
| F0 | npm registry: EAI_AGAIN; Chromium headless não concluiu | build, typecheck, captura visual e E2E pendentes |

## Teste manual do laboratório
1. Abrir `/canvas-lab`. No cenário QA, a foto mede 260 mm com x=-25 em uma página A4. Selecionar pela lista ou clicar na parte visível. Confirmar alças além do papel.
2. Selecionar título, fotografia, faixa e fundo da dica separadamente. Shift+clique acrescenta/remove da seleção. O hit-test seleciona a camada superior; painel permite escolher as inferiores.
3. Arrastar foto junto ao centro da página, com/sem Alt. Rosa = guia da página; verde-água = outro objeto. Testar em vários zooms; soltar botão deve retirar guias. Alt é lido em cada evento de movimento, não duplica objetos. Esc cancela o gesto.
4. Testar oito alças e rotação, Shift preserva proporções. Verificar zoom Ctrl+roda ancorado no cursor e pan Espaço+arraste. Undo restaura o gesto inteiro; redo reaplica.
5. Carregar uma receita real (primeiro livro) e inspecionar os objetos. Baixar a cena JSON, se desejado. Não é um backup importável no editor atual.

## Limitações explícitas
O laboratório usa SVG/DOM de diagnóstico, não substitui a arquitetura React/Konva aprovada. Não grava livros, não oferece exportação de cena para PDF, não representa fielmente os seis templates antigos, não implementa todos os tipos de página, grupos hierárquicos interativos, texto rico, área de seleção ou preflight gráfico. O renderer/SQLite e o editor anterior não foram migrados. O modelo de geometria legado pode já ter perdido valores que não são recuperáveis; a prévia não tenta inferi-los. O snap do protótipo opera em bounds de objetos e exclui seleção/filhos diretos; hierarquia aninhada exige integração posterior. Nenhum bug de produção é declarado resolvido ou homologado. O gate da F0 continua aberto: lockfile, build/typecheck, medição fiel dos templates e E2E; só então promover a F1. Não foram adicionados workflows agendados.
