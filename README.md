# Receita Studio Pro — 0.3.0-alpha.1

Evolução incremental do Studio editorial: React/TypeScript, Konva, backend Node.js 22, SQLite, processamento de imagens e impressão gráfica. **Alpha para homologação**, não substitui a versão estável até aprovação.

## Foundation — laboratório do novo núcleo gráfico

Acesse **http://localhost:3000/canvas-lab** após `npm start` (ou `node server.mjs`, sem instalar dependências NPM). O laboratório utiliza SVG/DOM como adaptador de diagnóstico temporário, não substitui React/Konva nem altera o editor de produção. Teste a foto de 260 mm em A4, seleção independente de texto/forma/foto, oito alças, rotação, guias da página e Alt para alvos relativos, zoom/pan e undo. Pode carregar as receitas do primeiro livro em modo somente leitura e baixar a cena de teste em JSON; nenhum ajuste é salvo no projeto. O modelo de cena trabalha em mm e a migração é somente uma prévia preservando a origem; materialização fiel dos seis templates e exportação de cenas ainda pendentes. Veja `specs/11-foundation-evidence.md`.

## Windows (local)

1. Instale Node.js 22+, Chrome/Chromium/Edge e, para conversão e compressão gráfica, Ghostscript.
2. Descompacte o pacote em uma pasta nova. Guarde um backup JSON do livro e uma cópia da pasta `data` da instalação anterior. Não execute versões diferentes sobre os mesmos dados simultaneamente.
3. Execute `INICIAR.cmd`, ou no terminal:

```powershell
npm install
npm run build
npm start
```

Abra http://localhost:3000. O editor anterior continua em http://localhost:3000/legacy, e pode ser usado sem dependências NPM (`node server.mjs`).

Se quiser migrar os dados existentes, copie **toda** a pasta `data` da v0.1.0 antes de iniciar a nova instalação. O SQLite importa os JSONs antigos uma única vez, mantendo os arquivos originais. O backup JSON v1 com imagens incorporadas também pode ser importado. JSON estrutural sem imagens só funciona se os arquivos referenciados já estiverem no acervo local. O ZIP completo traz o livro inicial; o repositório público não traz o livro pessoal.

## Configuração

Copie `.env.example` para `.env` e configure os valores necessários. Não publique `.env`.

- `PEXELS_API_KEY`, `UNSPLASH_ACCESS_KEY`, `PIXABAY_API_KEY`: chaves obtidas nos portais dos respectivos provedores. Wikimedia não necessita de chave. O backend consulta apenas provedores conhecidos; o arquivo importado mantém metadados de atribuição. Unsplash registra a seleção no endpoint de download e usa as URLs do provedor na pesquisa. Pixabay oferece a resolução disponibilizada por sua API, que pode ser inferior à foto original. Verifique as condições de uso e licenças antes de publicar o livro.
- `CHROME_PATH`: caminho do executável do navegador, se não detectado.
- `GS_PATH`: caminho de `gswin64c.exe` (Windows) ou `gs` (Linux/macOS).
- `ICC_DIR`: pasta local com perfis ICC; o sistema lista arquivos com cabeçalho CMYK válido. Use o perfil fornecido pela gráfica. Nenhum perfil comercial é distribuído neste projeto.
- `STUDIO_DATA`: diretório persistente, padrão `data`.

## Recursos desta alpha

- React/TypeScript com Konva para seleção, arraste, transformação e controle de posição dos blocos editoriais. Posições normalizadas em porcentagem da página; alterações preservam o conteúdo semântico. Modo editorial anterior e modo livre, camadas, bloqueio, rotação e opacidade; elementos de texto e retângulo.
- Edição em lote por seleção, capítulo, receitas ou livro inteiro, alterando modelo, tipografia, margem, proporção das colunas e enquadramento da fotografia. Desfazer/restaurar local em memória. Aplicar um modelo sobre uma receita remove seus ajustes de posição livre.
- Quatro provedores de busca; upload JPEG/PNG/WebP; miniaturas WebP sob demanda; derivados Sharp com qualidade e resolução, sem alterar o original. No PDF, pode-se escolher preservar originais ou gerar derivados. O DPI é um alvo de processamento e não garante resolução efetiva para cada objeto.
- Persistência SQLite, migração idempotente e compatibilidade com backups v1. Imagens armazenadas separadamente.
- PDF via Chromium + Ghostscript: RGB nativo ou conversão CMYK com perfil ICC, compressão opcional, sangria de fundo e marcas/caixas de corte via pdf-lib. A sangria atual estende a cor do papel, não extrapola automaticamente imagens de borda. Conferir o documento com a gráfica. Não há certificação PDF/X ou prova de cor.
- A prévia e o PDF compartilham o renderer HTML. O preflight verifica extravasamento, conteúdo ausente e parte das colisões; não substitui revisão visual. Agrupamento, guias inteligentes, templates salvos, biblioteca de formas avançadas, edição integral de todas as combinações no novo frontend e preflight gráfico completo ainda não estão homologados. O editor clássico continua acessível para as operações anteriores, incluindo edição de combinações existentes.

## Testes

```sh
npm test
npm run typecheck
npm run build
```

Na sessão de desenvolvimento, 11 testes Node passaram, incluindo migração, preservação de receitas e validação de configurações. A conversão de um PDF de teste para CMYK via Ghostscript foi confirmada por inspeção do conteúdo vetorial. O acesso ao registro npm estava indisponível (DNS); dependências React/Konva/Sharp/pdf-lib não puderam ser instaladas, logo compilação completa, interação real, busca online e exportação integral do Studio não foram homologadas. O Chromium local não concluiu o teste headless. A sintaxe TSX foi verificada por transpileModule (não equivale a typecheck). CI executa build e testes quando houver dependências disponíveis.

## Docker

Copie `.env.example` para `.env` e execute `docker compose up --build`. A porta fica ligada apenas ao loopback no host e os dados em volume. A imagem ainda precisa ser homologada. Não exponha o Studio diretamente à internet: não há autenticação, isolamento por usuário ou gestão de sessões; adicione esses controles antes de uso multiusuário ou VPS pública.

## Revisão de homologação Canvas Lab
Seleção direcional, destaque Shift/Alt, alças coletivas, rotação magnética de 45° e ajuste fino por setas. Consulte `specs/12-homologacao-canvas.md` para critérios e limites.

## v0.3.0-alpha.1 — Canvas Core (integração incremental)

A homologação manual da alpha.3 foi aprovada pelo usuário. O laboratório `/canvas-lab` permanece intacto. Agora, no Studio React, selecione uma receita e clique **Edição livre**; no editor clássico, clique **Canvas Core**. O mesmo adaptador SVG da alpha.3 foi reaproveitado numa rota de edição persistente, enquanto a integração nativa React/Konva permanece pendente. Sem build NPM, execute `node server.mjs` e abra `/legacy`.

- Conversão opt-in de uma receita: mede título, metadados, foto, colunas, dica e rodapé da prévia HTML. A aparência pode variar (tipografia, espaçamentos, texturas, sobreposições e formas); revise a prévia antes de salvar. Páginas com `free` ou `elements` antigos ainda não são convertidas automaticamente.
- Salvar página ativa o campo `scene` no SQLite sem substituir a receita nem o layout anterior; reset explícito restaura o motor editorial. Backups incluem as cenas. Alterações de texto no cadastro continuam vinculadas. A gravação por página compara uma revisão para detectar alterações concorrentes nessa rota.
- Prévia HTML e pipeline de PDF leem a cena salva; erros de geometria/conteúdo obrigatório, imagem ausente e divergência de formato bloqueiam o preflight. Sobreposição decorativa e extravasamento de fotos são permitidos; relatório completo de colisões, sangria de imagens e homologação PDF ainda pendentes.
- O editor inclui alinhamento, distribuição, inserção de texto/forma/imagem do acervo, duplicação de elementos não vinculados, exclusão protegida, visibilidade, ordem e bloqueios. Salvar é manual nesta rota, com aviso ao sair sem gravar. Alterações de layout legado em lote não substituem cenas salvas.
- Para páginas com cena, ajuste imagens pelo Canvas Core; novos arquivos podem ser adicionados ao acervo pelo Studio. A edição das demais páginas continua no editor anterior. Não execute versões diferentes sobre o mesmo diretório de dados.

Validação: 40 testes Node (30 anteriores + 10 novos), sintaxe JS e transpile TSX sem dependências. Não equivale a typecheck/build completo. NPM retornou EAI_AGAIN e Chromium headless não concluiu em tempo limite; não houve homologação do navegador nem PDF integral. Não considere o Canvas Core concluído. Consulte `specs/13-canvas-integration.md`.

## v0.3.0-alpha.2 — Canvas Refinement

Seleção inteira alinhada à página por padrão, modo de alinhamento entre objetos, guias relativas centrais/laterais com cotas em mm, edição de texto por duplo clique (inclusive conteúdo vinculado), e diagnóstico de preflight por objeto. Abra uma receita pelo Canvas Core, salve e confira a prévia. Para listas, edite um item por linha; Ctrl+Enter aplica, Esc cancela. Consulte `specs/14-canvas-refinement.md`.

## v0.3.0-alpha.3 — Canvas Refinement II

Homologação alpha.2: 9/12 aprovados; texto livre/vinculado por duplo clique e histórico de texto pendentes. O gesto agora reconhece o ID estável do objeto após dois cliques completos, independentemente da reconstrução do SVG. Enter ou **Editar texto** nas propriedades são alternativas. Ctrl+Enter aplica; Esc cancela; Ctrl+Z/Ctrl+Shift+Z após aplicar atuam no histórico de cena. Alt durante arraste ativa encaixe de bordas e centros de outros objetos; a referência sob o cursor tem prioridade dentro da tolerância (6 px de captura/9 px de liberação). O checkbox de snap desliga os encaixes; setas mantêm ajuste livre.

52 testes Node passaram e cinco cenários de interação Chromium isolado passaram usando módulos reais e API simulada (`tests/browser-canvas.py`, Playwright Python opcional). Não substitui teste local completo com servidor, React e PDF. Veja `specs/15-canvas-refinement-ii.md`.
