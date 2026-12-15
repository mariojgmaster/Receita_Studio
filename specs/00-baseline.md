# BASE — Contrato de continuidade e auditoria da versão existente

Fonte: pacote entregue `Receita_Studio_v0.2.0-alpha.1.zip`, código extraído localmente e `seed/book.json`. O estado se refere ao pacote, não a uma inspeção remota da branch. Reexecução em Node 22.16.0: 11 PASS, 0 FAIL, 0 SKIP (`npm test`). Não foram executados build React, testes de navegador, APIs externas ou exportação completa nesta revisão. Teste de string HTML não demonstra fidelidade visual.

Legenda: T = coberto em parte por teste reexecutado; C = código presente, sem homologação E2E; P = implementação parcial/limitação localizada. Cada requisito abaixo é obrigatório e deve permanecer funcional.

| ID | Requisito existente | Estado | Evidência / aceite de regressão |
|---|---|---|---|
| BASE-01 | Projetos múltiplos, CRUD, troca de livro | T/P | `server.mjs`, `tests/api.test.mjs`; CRUD API testado; garantir interface completa no Pro, inclusive exclusão com confirmação. |
| BASE-02 | Importar JSON de estrutura ou backup com Base64 | T | API importa ambos; arquivo de estrutura depende dos assets existentes; backup restaura imagens e IDs vinculados, sem sobrescrever livro. |
| BASE-03 | Livro Casa de Vó integral | T (inspeção) | seed: 60 páginas, 48 receitas, 22 imagens, 12 refeições, 4 capítulos; comparar conteúdo campo a campo antes/depois da migração. |
| BASE-04 | Capa, dedicatória, capítulos, contracapa, texto, cardápio, pratos feitos e índice | C | `public/render.mjs` tipos; todos editáveis por objeto, manter estilo, textos e ordem. |
| BASE-05 | Receita completa (título, ingredientes, passos, rendimento, tempo, dica) | T/P | seis layouts testados para presença de conteúdo; nenhuma receita cortada; distinguir título e metadados na cena. |
| BASE-06 | Seis layouts (classic, panorama, left, hero, magazine, minimal) | T/P | `render.test.mjs`; migrar para templates de nós editáveis, validar cada layout/formato. |
| BASE-07 | Temas Casa de Vó, Japandi, Clássico editorial; cores, fonte, textura | C/P | `render.mjs`, `main.tsx`; manter tema editorial separado do dark mode; ampliar fontes e overrides. |
| BASE-08 | A4, A5, original 190,5 × 254 mm, personalizado | T | `dimensions`; testar limites atuais (100–420 × 140–594 mm) e documentar novos limites antes de ampliar. |
| BASE-09 | Sumário, paginação e links internos | T/P | teste de referência e ordem; testar índice extenso: paginação automática em múltiplas folhas sem reduzir abaixo do mínimo. |
| BASE-10 | Pratos feitos por IDs e sugestões por categorias | T/P | renderer resolve links; Pro permite só um acompanhamento na criação e remete edição de existentes ao clássico; paridade total no Pro. |
| BASE-11 | Cardápio semanal, refeições completas, múltiplos acompanhamentos | C/P | `mealRows`, `Meals` e editor clássico; editar dias, pratos e sobremesas, manter vínculos. |
| BASE-12 | Acervo local, upload JPG/PNG/WebP e troca/remoção de imagem | T/P | API upload testado; validar mídia real, manter original, enquadramento, catálogo global. |
| BASE-13 | Pexels, Unsplash, Pixabay, Wikimedia; busca geral e filtros | C/P | `lib/providers.mjs`; teste lista provedores, não consulta real. Testar credenciais, quota, paginação, filtros disponíveis, licenças e regras específicas. |
| BASE-14 | Autoria, licença, fonte, credenciais no backend | C | assets e `.env.example`; não expor chave, não prometer licença irrestrita; atribuições no PDF/HTML quando exigidas. |
| BASE-15 | Compressão não destrutiva, miniaturas e derivados Sharp | C/P | `lib/images.mjs`; teste de opções, não de derivação real; validar hash original, tamanho, resolução efetiva por frame e seleção de qualidade. |
| BASE-16 | Preview página e livro inteiro, HTML editorial e PDF | C/P | `makeDocument`, iframe e `pdf`; validar igualdade de geometria e fontes, links e páginas físicas. Exportação HTML independente deve ser preservada como recurso de entrega. |
| BASE-17 | PDF RGB/CMYK, ICC, compressão e DPI alvo | C/P | `lib/print.mjs` teste de argumentos; conversão isolada relatada anteriormente, não reexecutada; validar arquivo integral, espaços de cor, fontes e perfil real. Sem alegar PDF/X. |
| BASE-18 | Sangria e marcas de corte | C/P | `printBoxes` e CSS; fundo estendido, fotos de borda não; validar MediaBox/TrimBox/BleedBox e cobertura real, marcas fora do corte. |
| BASE-19 | Preflight e prevenção de perda/sobreposição | C/P | `applyDesign`, script de overflow, marcador de referência ausente testado; migrar para severidades e relatório por página. |
| BASE-20 | SQLite, migração JSON idempotente, dados/ativos separados | T | `lib/store.mjs` guarda documento JSON em coluna SQLite; teste garante migração/reabertura/exclusão. Preservar arquivos de origem, transações, backups e versionamento de schema. |
| BASE-21 | Autosave, histórico, edição em lote | C/P | `main.tsx`, `applyBatch`; histórico 40 snapshots em memória, debounce 500 ms; lote remove `free` ao trocar layout. Tornar comandos duráveis e oferecer dois modos de lote. |
| BASE-22 | Dark mode, React/TS/Konva, editor clássico como fallback | C/P | código disponível; build e interação ainda não validados nesta revisão; preservar `/legacy` somente enquanto compatível, evitar escrita que destrua nós v2. |
| BASE-23 | Ambiente local Windows, Docker/VPS preparado | C/P | `INICIAR.cmd`, Dockerfile, compose, host loopback; validar instalação limpa, dependências, volumes e saúde. VPS pública exige autenticação/autorização, TLS, proteção de upload e quotas. |
| BASE-24 | Segurança de dados/versões | T/P | escaping e validação API testados em parte; sanitização, integridade de ativos, logs sem segredos, controle de concorrência e backups; nunca publicar seed pessoal/credenciais. |
| BASE-25 | Limites e performance | C/P | API limita 250 páginas e payload 45 MiB; não confundir com escala comprovada. Testar 60/250 páginas, propor aumento com estratégia de persistência e streaming. |
| BASE-26 | Navegação e gerenciamento anterior sem regressão | C/P | comparar `/legacy` e Pro, incluindo duplicar/reordenar/remover páginas e editar combinações. Não remover fallback até paridade validada. |

## Evidências das falhas prioritárias

- BUG-01 (CAN-01/02, ALG-08): `public/render.mjs`, `applyDesign.place`: x/y limitados a 0–100, w/h a 1–100. `lib/layout.mjs`, `normalizeBox` repete restrições. `src/main.tsx`, `Stage` tem dimensões do papel, `readBoxes` usa DOMRect. A caixa de seleção não é uma geometria independente; são causas compatíveis com recorte/limitação reportados. A reprodução visual ainda é necessária.
- BUG-02 (CAN-04/10, LYR-01/05/09): `applyDesign` usa `querySelector` por seletor e omite descendentes quando um ancestral já foi escolhido (`x.contains(e)`). A estrutura agrupa `recipe-name` com título/metadados; `ded-frame` inclui foto e texto. `readBoxes` usa uma chave por bloco; a UI seleciona somente `active` único e sobrepõe retângulos Konva a um iframe. Não há identidade de folha suficiente.
- BUG-03 (ALG-01/05/06): `src/main.tsx` possui `onDragEnd` e `onTransformEnd`, sem motor de snap/guia durante arraste. A regra default página, Alt outros objetos não existe. Implementar no kernel, não apenas desenhar linhas.
- RISCO-04: `applyDesign` compara AABB de blocos como se toda interseção fosse inválida e ignora parte dos objetos decorativos; isso conflita com composição livre. Separar warnings e erros críticos e usar geometria transformada.
- RISCO-05: troca de layout e modo editorial apagam `free`. Migração deve preservar customização ou exigir confirmação explícita, com undo.
