# Receita Studio Pro — Especificação funcional e roadmap

**Revisão 1.0 — 15/12/2026 | Aprovada para execução | Baseline histórico da alpha.1**

Escopo: 83 funcionalidades explicitamente escolhidas (todas obrigatórias), 8 decisões comportamentais (DEC-09–16), 26 requisitos de continuidade da base. Total: 117 itens rastreáveis, sem contar bugs e testes. Estados de inspeção não equivalem a homologação. Fases são sequência, não corte de escopo.

## Arquivos

- `specs/00-baseline.md`: auditoria do ZIP v0.2.0-alpha.1, requisitos existentes e regressões.
- `specs/can-requisitos.md`: Canvas e manipulação.
- `specs/alg-requisitos.md`: Alinhamento e precisão.
- `specs/txt-requisitos.md`: Tipografia.
- `specs/img-requisitos.md`: Fotografia e acervo.
- `specs/gfx-requisitos.md`: Elementos gráficos.
- `specs/lyr-requisitos.md`: Camadas e grupos.
- `specs/pag-requisitos.md`: Gerenciamento editorial.
- `specs/ux-requisitos.md`: Experiência e produtividade.
- `specs/09-arquitetura.md`: ADRs, modelo gráfico, regras e resolução dos bugs.
- `specs/10-roadmap.md`: fases, QA, gates, performance e governança.

## Cobertura

| Área | IDs | Total | Parcial | Não localizado |
|---|---|---:|---:|---:|
| Canvas e manipulação | CAN-01–CAN-10 | 10 | 4 | 6 |
| Alinhamento e precisão | ALG-01–ALG-10 | 10 | 1 | 9 |
| Tipografia | TXT-01–TXT-11 | 11 | 2 | 9 |
| Fotografia e acervo | IMG-01–IMG-11 | 11 | 4 | 7 |
| Elementos gráficos | GFX-01–GFX-10 | 10 | 2 | 8 |
| Camadas e grupos | LYR-01–LYR-09 | 9 | 3 | 6 |
| Gerenciamento editorial | PAG-01–PAG-11 | 11 | 5 | 6 |
| Experiência e produtividade | UX-01–UX-11 | 11 | 3 | 8 |
| Total | | 83 | 24 | 59 |

Classificação preliminar conservadora por inspeção, não medição de progresso. Os itens marcados parciais incluem funcionalidades equivalentes disponíveis apenas no legado, ou com restrição de comportamento. Todos exigem validação funcional.

## Fonte e limites

Foram inspecionados os arquivos do pacote entregue, inclusive código, testes e seed. Reexecutados 11 testes (11 PASS). Não houve compilação React, reprodução em navegador, teste externo ou homologação de PDF integral nesta etapa. O roadmap propõe novos gates. Não houve publicação ou alteração no GitHub nesta revisão.

## Evolução

Veja `11-foundation-evidence.md` para evidências da alpha.2. Os estados acima continuam representando a auditoria da alpha.1.

- [Revisão de homologação Canvas Lab](12-homologacao-canvas.md) — HOM-01 a HOM-05.

- [Integração incremental Canvas Core](13-canvas-integration.md) — INT-01 a INT-08.

- [14 — Revisão de homologação do Canvas Core (HOM-06–09)](14-canvas-refinement.md)

- [15 — Revisão de homologação alpha.3 (HOM-08, HOM-10)](15-canvas-refinement-ii.md)
