# v0.3.0-alpha.1 — Canvas Core: integração incremental

## Baseline
Alpha.3 aprovada pelo usuário em 15/12/2026, sem regressão percebida. HOM-01–05 homologados no Canvas Lab; checklist anterior com 12/12 marcados. Não estender essa aprovação automaticamente à nova rota. A base anterior permanece disponível e o laboratório não foi alterado.

## Critérios de aceite incrementais
| ID | Relacionamento | Aceite | Evidência atual |
|---|---|---|---|
| INT-01 | CAN-01–04, HOM-01–05 | Mesmos gestos do Lab numa receita existente, objetos independentes | Adaptador reaproveitado; teste visual pendente |
| INT-02 | DEC-09, DEC-10 | Medir layout editorial e ativar scene somente após salvar; reset mantém receita original; sem conversão destrutiva de `free/elements` | Testes de persistência e reset; medição real pendente |
| INT-03 | DEC-10 | Título, ingredientes, preparo, tempo, rendimento e dica vinculados; edição de cadastro refletida na prévia | Testes de renderer; UI pendente |
| INT-04 | PAG, UX | Salvar cena por página, reabrir, backup/restauração, detectar revisão desatualizada; duplicar página rebind IDs | Testes API e unitários |
| INT-05 | DEC-11, DEC-16 | HTML/PDF consomem cena; texto obrigatório ausente ou fora do papel, imagem ausente e formato divergente sinalizados; foto fora do papel permitida | Teste renderer e preflight geométrico; PDF final pendente |
| INT-06 | ALG-06/07 | Alinhamento por bordas/centros, página para objeto único e frame para seleção; distribuição por gaps | Teste unitário; interação pendente |
| INT-07 | CAN-06/08, LYR, GFX | Texto/forma/imagem; duplicar não vinculados; proteção de exclusão de campos vinculados; visibilidade, ordem e bloqueios | Código; interação pendente |
| INT-08 | Continuidade, DEC-12 | Layouts e dados antigos mantidos; lote legado ignora cenas ativas | Testes de regressão e batch |

## Homologação local
1. Faça backup da instalação anterior; use o ZIP em nova pasta. Instale dependências/build ou inicie `node server.mjs` e `/legacy`.
2. Importe o livro anterior. Abra uma receita sem posições antigas, entre em Canvas Core; confira título/foto/metadados/colunas/dica separados. Não salve se a conversão não preservar o conteúdo.
3. Repita 12 itens da alpha.3; alinhe um objeto ao papel e vários ao frame; distribua três objetos. Teste bloqueios, visibilidade e ordem.
4. Salve, volte ao Studio, reabra a mesma receita. Verifique persistência, alteração do texto da receita, duplicação e reimportação de backup. Reset deve restaurar o modelo anterior.
5. Mova foto fora da página: prévia recorta, sem alterar geometria. Mova ingredientes para fora: deve sinalizar erro crítico. Exporte RGB, confira página e conteúdo; revalide CMYK com perfil da gráfica. Não considere aprovado sem inspecionar o PDF.
6. Repita nos seis layouts, A4/A5/original/personalizado. Trocar formato com cena de dimensão antiga sinaliza erro: nesta fase restaure e reconverta se necessário.

## Limites e próximos gates
- Adaptador SVG/DOM persistente, acessado por rota dedicada ligada ao React e ao legado. A integração nativa Konva, edição de todos os tipos de página, grupos persistentes, clipboard entre páginas, guias arrastáveis, réguas e grade avançada continuam pendentes.
- Conversão por medição DOM é experimental e não promete paridade pixel a pixel. Fontes e listas podem quebrar de forma diferente; revisar prévia. Cenas não são redimensionadas automaticamente ao trocar papel; lote legado não afeta cenas. Tema e estilos da cena são capturados na conversão.
- Salvamento manual com aviso de saída, sem recuperação automática nessa rota. Proteção de revisão cobre esta gravação por página, não todas as operações concorrentes da API legada.
- 40 testes Node passaram; 0 falhas/0 skips. Testes de sintaxe/transpile TSX passaram. NPM inacessível por DNS; Chromium headless não concluiu. Não há teste real de medição/gestos, build React, nem exportação integral de cena em PDF nesta sessão. A aprovação da próxima versão exige homologação local.
- Todos os 117 requisitos/decisões anteriores e HOM-01–05 permanecem no backlog. Não iniciar Design Core até validar estes gates e fechar os requisitos restantes do Canvas Core.
