# ADR — Arquitetura e regras transversais (proposta para aprovação)

## ADR-01 — Cena única em vez de HTML como fonte de geometria

Preservar React + TypeScript + Konva, Node 22+, SQLite, Sharp, Chromium e Ghostscript. Introduzir módulos `domain/scene`, `geometry`, `commands`, `bindings`, `templates`, `preflight`, `render`, `assets`. Konva é adaptador de interação, não o armazenamento do documento; HTML/CSS/SVG editorial é adaptador de renderização para PDF. Não usar retângulos transparentes sobre HTML como representação de seleção. Texto complexo requer editor DOM posicionado (rich text), com layout/fontes compartilhados; testar equivalência, não assumir equivalência automática Konva/DOM. Evitar rasterizar a página inteira. Cada folha visual tem ID e propriedades próprias; grupo é explícito, não inferido da árvore HTML. Elementos exigidos: título, faixa, rendimento, tempo, cabeçalho e corpo de ingredientes, cabeçalho e corpo de preparo, imagem/frame/atribuição, dica e seu fundo, ornamentos, rodapé/página; equivalentes em todos os demais tipos de página.

Modelo lógico (exemplo, não contrato já implementado):
```ts
type SceneNode = { id: string; kind: string; role?: string; parentId?: string;
  name: string; order: number; transform: { xMm: number; yMm: number; widthMm: number; heightMm: number; rotationDeg: number; flipX?: boolean; flipY?: boolean };
  visible: boolean; locks: { position: boolean; size: boolean; content: boolean };
  style: Record<string, unknown>; binding?: { recipeId: string; field: string };
  assetId?: string; crop?: { x: number; y: number; width: number; height: number }; };
type ScenePage = { id: string; schemaVersion: 2; mode: 'editorial'|'free'; nodes: SceneNode[]; masterId?: string; overrides?: Record<string, unknown> };
```
IDs estáveis, tipos discriminados na implementação, validação de schema, geometria finita, W/H positivos, limites defensivos contra números extremos (não limites do papel), transformação local→mundo e inversa; pivô explícito. Coordenadas em mm no documento; unidades de tela só para UI. Hierarquia de grupos sem ciclos, ordem z estável. Crop normalizado separado do frame. Cena e receita vinculadas por ID; formatação não é armazenada na receita. Fonte de verdade de conteúdo é o campo editorial; um objeto desvinculado pode ter texto independente. Alteração em texto vinculado atualiza receita via comando ou oferece desvincular, sem perda silenciosa.

## ADR-02 — Seleção, recorte e snap (P0)

- Espaço de trabalho (pasteboard) tem origem, pan e zoom independentes; página é um retângulo dentro dele, não limite do Stage. Objetos ultrapassando a página aparecem atenuados fora do papel, por padrão; botão de ocultar área externa e preview de impressão. Seleção e alças usam bounds reais transformados, mesmo que a foto esteja cortada na página. Mostrar indicação de sangria separada. Hit-testing por nó/shape, inclusive filho de grupo em modo isolamento; handles/overlay não interceptam objetos indevidamente. Seleção pela árvore e ciclo de objetos sobrepostos (ex.: Alt+clique, sem arraste; atalho proposto). Clique em foto não seleciona título ou fundo. Grupo explícito seleciona grupo por padrão, duplo clique entra nos filhos. Fundo da página não é hit target salvo seleção no painel. Oito alças + rotação; alças permanecem de tamanho constante na tela. Não usar AABB de objeto rotacionado como tamanho base.
- Snap em tempo real: default refere-se a centro X/Y e bordas da página; Alt mantido habilita objetos visíveis elegíveis (centros e bordas) **além** da página, com indicação visual distinta. Proposta: 6 CSS px de limiar e 10 px de liberação (histerese), independentes de zoom; escolher menor distância por eixo, desempate por prioridade de página e ID estável. Excluir selecionados, descendentes, ocultos e alvos sem geometria útil; bloqueados podem ser alvos, não movidos. Grade/guias manuais são opções. Alt não duplica durante arraste; Shift é seleção múltipla ou proporção durante resize; Ctrl+roda zoom, Espaço pan. Configuração permite desativar snap. Guias aparecem só durante gesto próximo de alvo, exibem distâncias e somem no final. Gestos usam draft local e commit único no fim. Esc cancela e restaura o snapshot. Definir comportamento de Alt/Shift por gesto para não conflitar com navegador/SO.
- Teste de referência: A4 210×297, imagem x=-25, y=15, w=260, h=120 mm. Seleção mede 260 mm, não 210. Centro X = 105 mm; snap ao centro sem alterar largura; crop no TrimBox na prévia; exportar imagem com overflow deliberado sem erro se conteúdo obrigatório intacto e sangria suficiente. Testar 25/75/100/200% e rotação 37°.

## ADR-03 — Regras aprovadas 9–16

| ID | Regra vinculante | Aceite |
|---|---|---|
| DEC-09 | Templates estruturados desbloqueáveis | Converter em cena sem salto visual; trocar modo não descarta alterações; reset explícito e reversível. |
| DEC-10 | Vínculo automático preserva formatação | Editar ingredientes no cadastro atualiza nó vinculado mantendo fonte, crop, posição; overflow gera preflight. |
| DEC-11 | Liberdade com avisos, bloqueio apenas crítico | Sobrepor ornamentos/fotos propositalmente e mover fora do papel permitido; conteúdo obrigatório cortado ou ausente bloqueia. |
| DEC-12 | Dois modos de lote | Correspondência por role/ID e substituição de estrutura; diff e confirmação, relatório de ignorados, uma transação. |
| DEC-13 | Mestre com exceções | Atualização em cascata nos vinculados; override individual persistente e reset ao mestre. |
| DEC-14 | Canva + Figma + InDesign | Interface escura, seleção intuitiva, precisão geométrica e regras editoriais; validar fluxos com usuário. |
| DEC-15 | Três perfis de performance | Desempenho usa miniaturas, equilibrado prévias, máxima resolução disponível; export sempre derivada do original conforme preset. |
| DEC-16 | Preflight por página | Código, severidade, página, nó, mensagem e ação de navegação; corrigir e revalidar sem exportar enquanto crítico. |

## ADR-04 — Persistência, compatibilidade e comandos

Migração versionada v1→v2, transacional e idempotente, backup original; preservar campos desconhecidos e ativos. Converter `%` legados usando dimensões originais; manter offsets/rotation, informar limites já perdidos (não reconstruíveis). Materializar templates com medição de fontes determinística; fixtures de seis layouts e todos tipos. Não mudar receita ao aplicar layout. Import/export JSON schema versionado e compatibilidade de entrada com backups v0.1/v0.2; oferecer export compatível v1 apenas quando representável, com relatório de perdas e consentimento. Fallback legacy: edição de livro v2 apenas se adaptação comprovadamente não destrutiva, senão somente leitura/cópia. SQLite: revisões e journal de comandos, transação por lote, controle de versão otimista, rollback e recuperação após falha. Ativos por hash e referências, não Base64 no estado do editor; original em disco. Undo/redo de grupos, mestres, lote e arraste atômicos; histórico isolado por projeto. Nenhuma edição privada versionada no Git.

## ADR-05 — Renderização e preflight

Snapshot imutável de revisão, mesmo layout e métricas de fonte para editor, preview e PDF; usar DOM/SVG vetorial para texto/formas quando possível, rasterização apenas nos efeitos que exigirem e com DPI explícito. A página nunca divide uma receita; se não couber, mostrar erro e opções de layout/edição/formato; índice pode ocupar páginas adicionais com números recalculados. Separar erro crítico (texto obrigatório cortado/oculto, ativo ausente, referência quebrada, fonte não carregada, página extra por overflow, perfil inválido) de warning (sobreposição intencional, resolução baixa, ornamento fora, possível sangria insuficiente; permitir aceitar aviso, não erro). Não usar bounding-box intersection como prova de texto ilegível. Validar conteúdo obrigatório com medidas de texto reais, clipping e oclusão quando detectável, e indicar revisão manual quando ambíguo. Preview sem guias, handles ou UI; exportar RGB web, CMYK ICC selecionável, com compressão, boxes de impressão, marcas externas e sangria fotográfica. PDF/X é objetivo condicionado à especificação e validador, não garantido.

## ADR-06 — Segurança e performance

Chaves das APIs apenas backend; limites de requests, cache conforme termos, atribuição/licenças, URL allowlist/SSRF, sanitização de SVG e rich text, validação de fontes/uploads por conteúdo, cotas e timeouts. Remoção de fundo local preferencialmente; eventual serviço externo opt-in e avaliação de licença/custo. Para VPS: autenticação, autorização por projeto/asset, TLS, proteção CSRF/SSRF, backups e isolamento de jobs antes de exposição pública. Não instalar workflows agendados. Virtualização de thumbnails/painéis, cache por revisão/hash e cancelamento de render antigo; worker para tarefas pesadas, export fora da thread UI. Pin de dependências via lockfile e build reproduzível.
