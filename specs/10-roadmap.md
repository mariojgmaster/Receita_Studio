# Roadmap técnico e gates de homologação

A sequência proposta prioriza núcleo gráfico e não reduz os 83 requisitos. Versões indicativas, sem estimativa de calendário. Nenhuma fase é homologada sem evidência.

| Fase | Versão sugerida | Entrega | Dependência / gate |
|---|---|---|---|
| 0 | 0.2.0-alpha.2 (fundação) | Congelar baseline, documentar specs, instalar e travar dependências, reproduzir bugs, fixtures de 60 páginas, schema e testes de migração, protótipo render/geometry | npm ci/typecheck/build, 11 testes de regressão + migração, baseline visual capturada, zero perda de conteúdo. |
| 1 | 0.3.0-alpha.1 (Canvas Core) | CAN, ALG, LYR; UX de gestos, zoom/pan, atalhos, painéis, undo/autosave; nós independentes, pasteboard, hit-testing e snap | F0; os 3 bugs relatados reproduzidos e resolvidos; cada nó selecionável; testes Playwright no Windows/Chromium e CI. Nenhum avanço de UI superficial. |
| 2 | 0.3.0-alpha.2 (Design Core) | TXT completo, IMG exceto global/remover fundo, GFX formas/ornamentos/SVG/gradiente; renderer compartilhado | F1; rich text, crop, transformações e efeitos iguais no preview/PDF; segurança SVG/fontes; todos layouts. |
| 3 | 0.4.0 (Editorial) | PAG completo, mestres, templates, importação entre livros, GFX reutilizáveis, IMG biblioteca global, histórico e recovery | F1–2; lote em 48 receitas reversível, atualização de mestre com overrides, índice correto, backup roundtrip. |
| 4 | 0.5.0 (Publishing) | Central RGB/CMYK, ICC, compressão, sangria/marcas, relatório de preflight, tabelas e tour; perfis de desempenho e homologação de acervos | F2–3; exportação integral de 60 páginas nos formatos, validar fontes, cores, boxes e links; credenciais reais e licenças. |
| 5 | 0.6.0 (Advanced / release candidate) | Remoção de fundo, hardening e regressão de todas as specs; qualidade de performance, Docker e preparação VPS | F4; todos requisitos aprovados, zero P0/P1 aberto, revisão de segurança e testes de instalação. |

## Casos de teste obrigatórios para a primeira implementação

| Caso | Requisito | Cenário e resultado |
|---|---|---|
| QA-01 | CAN-01/02 | Imagem 260 mm em A4 x=-25; bounding acompanha tamanho completo a vários zooms; papel recorta somente preview. |
| QA-02 | CAN-02/03 | Oito alças e rotação 37°, sem saltos, deriva de dimensão ou limite artificial. |
| QA-03 | CAN-04/LYR-05 | Header com texto, forma e imagem sobrepostos; clique em regiões visíveis, painel, isolamento e seleção múltipla selecionam o ID correto. |
| QA-04 | ALG-01/05 | Arrastar próximo aos eixos da página: guia e snap; Alt ativa alvos relativos, soltar Alt desativa-os; sem duplicação. |
| QA-05 | ALG-08/09 | mm↔cm↔px e zoom/pan não alteram documento; tolerância de posição proposta ≤0,1 mm. |
| QA-06 | CAN-05/07/08 | Grupo aninhado, copy/paste entre páginas, locks independentes, desagrupar mantendo aparência; undo/redo. |
| QA-07 | DEC-09/10 | Desbloquear template não muda layout; edição de receita atualiza vínculo mantendo estilo; reset requer confirmação. |
| QA-08 | UX-08/09 | Um gesto = um comando; autosave falha/retry; mudança de livro não perde estado. |
| QA-09 | BASE-02/03 | Importar backup fornecido e comparar 48 receitas, 22 ativos, 12 refeições, 60 páginas; IDs internos e dados pessoais preservados. |
| QA-10 | DEC-11/16 | Foto ornamental sangrando permitida; texto obrigatório truncado bloqueia; warning aponta nó e revalida após correção. |
| QA-11 | BASE-05/06/08 | Matriz de 6 layouts × 4 formatos com títulos longos, muitos ingredientes e passos, foto alta/larga; sem páginas extras silenciosas. |
| QA-12 | BASE-17/18 | RGB/CMYK com ICC válido, PDF em 4 formatos, caixas e marcas, links internos, fonte embutida, inspeção do PDF final. |
| QA-13 | PAG-06/DEC-12 | Lote equivalentes vs substituir, preview de diff e undo integral; locks respeitados, páginas não escolhidas byte-equivalentes no conteúdo. |
| QA-14 | PAG-07/DEC-13 | Mestre em 48 receitas, override em uma; atualização/refazer/reset preservam exceção. |
| QA-15 | BASE-15/DEC-15 | 3 perfis, original SHA-256 idêntico após compressão e export; DPI efetivo calculado por área/crop; relatório de tamanho. |
| QA-16 | BASE-13/14 | Credenciais válidas, sem chave e rate limit por provedor; busca em PT/EN de comida, arquitetura, pessoas e natureza; atribuição e regras do provedor. |

## Metas de desempenho propostas (a medir, não resultados)

Máquina de referência a registrar: Windows 11, Chromium estável, 16 GB RAM, GPU integrada, SSD. Livro Casa de Vó 60 páginas e fixture sintética de 250 páginas/até 100 objetos por página. Em modo equilibrado, meta de 60 FPS no drag/resize/pan típico, p95 de frame ≤ 20 ms e latência de início de interação p95 ≤ 100 ms; medir em sessão de 30 s, com zoom e alvos de snap. Troca de página aquecida p95 ≤ 300 ms; abertura a frio ≤ 5 s no livro 60 páginas; autosave confirmado p95 ≤ 2 s em disco local (exceto processamento de ativos); sem crescimento sustentado de memória após 100 trocas de página. Metas iniciais para calibrar na F0, não garantias. Export job assíncrono no servidor com progresso/cancelamento; sem travar UI. Testar erros de disco, perda de conexão, credenciais e timeout. Não confundir eficiência de miniaturas com qualidade de impressão.

## Governança

- Specs são fonte de verdade e IDs estáveis; PR referencia IDs, teste e evidência. Alterações em requisito exigem revisão explícita. Cada fase em branch própria, sem merge de fase não homologada; não publicar dados privados. Fluxos CI por PR/push (sem schedules); usar execução local como gate inicial.
- Definition of Done: critérios de aceite verificáveis, unit/integration/E2E conforme risco, build/typecheck, regressões e migração, captura visual antes/depois, documentação e relatório de limitações; não declarar implementado/homologado por existir botão ou mock. Status de cada spec atualizado por evidência, não por intenção.
- Ordem de primeira PR após aprovação: reproduzir BUG-01/02/03 e testar geometria, schema, scene renderer/pasteboard, seleção independente, transformer e snap. Não começar por filtros, acervos ou decoração. Revisão manual do Canvas Core com o usuário antes de ampliar.
