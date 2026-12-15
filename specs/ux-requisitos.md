# UX — Experiência e produtividade

Estado de referência: ZIP v0.2.0-alpha.1. Todos os itens são **obrigatórios**; fase indica ordem, não exclusão. P = parcial; N = não localizado na inspeção da base (não significa teste funcional negativo). Critérios abaixo são propostas de aceite.

## UX-01 — Menus de contexto

**Base:** Não localizado · **Fase:** 1

**Aceite:** Botão direito oferece ações válidas para objeto/página, incluindo camada e bloqueio; teclado acessível.

## UX-02 — Atalhos de teclado

**Base:** Não localizado · **Fase:** 1

**Aceite:** Ctrl+D/C/V/Z/Shift+Z, Delete, setas, Esc e Shift funcionam; não capturar enquanto digitando salvo ação contextual.

## UX-03 — Ctrl + roda para zoom

**Base:** Não localizado · **Fase:** 1

**Aceite:** Zoom ancorado no cursor, limites e fit page; posição do documento permanece estável.

## UX-04 — Espaço + arraste para pan

**Base:** Não localizado · **Fase:** 1

**Aceite:** Pan temporário não move elementos; soltar Espaço restaura ferramenta; não interfere na digitação.

## UX-05 — Painéis recolhíveis e redimensionáveis

**Base:** Não localizado · **Fase:** 1

**Aceite:** Layout responde ao espaço; largura e estado persistidos; canvas não distorce.

## UX-06 — Tela cheia

**Base:** Não localizado · **Fase:** 1

**Aceite:** Entrar/sair com controle e Esc; manter seleção, zoom e alterações.

## UX-07 — Histórico visual

**Base:** Parcial · **Fase:** 3

**Aceite:** Lista de comandos nomeados com revisão; navegar sem alterar livro incorreto; restauração cria estado conhecido.

## UX-08 — Undo/redo em lote

**Base:** Parcial · **Fase:** 1

**Aceite:** Toda ação de gesto ou lote é uma transação; Ctrl+Z desfaz de uma vez, refazer restaura mesmo resultado.

## UX-09 — Autosave com indicador

**Base:** Parcial · **Fase:** 1

**Aceite:** Estados pendente/salvando/salvo/erro, confirmação do servidor e retry; trocar livro não perde alterações.

## UX-10 — Recuperação após fechamento inesperado

**Base:** Não localizado · **Fase:** 3

**Aceite:** Journal local durável e checkpoint; reabrir oferece recuperar versão mais recente e evita sobrescrever versão salva.

## UX-11 — Tour interativo

**Base:** Não localizado · **Fase:** 4

**Aceite:** Tour opcional e retomável, apresenta seleção, snap, edição, acervo, preflight e exportação sem alterar livro real.
