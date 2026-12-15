# Canvas Core — revisão de homologação v0.3.0-alpha.2

Origem: homologação do usuário da alpha.1, 13 de 13 itens aprovados, com três sugestões e dois bugs. Escopo: ajuste do editor de receitas; preservar o Canvas Lab alpha.3 como referência.

| ID | Requisito / critério de aceite | Evidência |
|---|---|---|
| HOM-06 | Alinhar a seleção inteira à página como padrão. A translação mantém os deslocamentos relativos, dimensões e rotações. Oferecer modo separado para alinhar entre objetos. Distribuição permanece distinta. Se algum objeto tiver posição bloqueada, não mover o conjunto parcialmente. | Testes de geometria; interface a homologar |
| HOM-07 | Alt: guias centrais e laterais da referência, highlight e cotas em mm das separações positivas entre caixas delimitadoras, inclusive giradas. Não mostrar distância negativa para objetos sobrepostos. Durante arraste, mostrar referências de snap ou sob o cursor. Manter unidade interna em mm; seletor mm/cm/in/px fica para próxima etapa. | Testes de distâncias e âncoras; interface a homologar |
| HOM-08 | Duplo clique em texto abre editor sobre o objeto. Aplicar por botão ou Ctrl+Enter; Esc cancela. Texto vinculado modifica o campo da receita no mesmo histórico; listas editadas um item por linha. Salvar cena e campos alterados atomicamente, com controle de revisão. Não desligar vínculo. Respeitar bloqueio de conteúdo e rótulos automáticos (categoria, rodapé, número). | Testes de conteúdo, histórico e persistência; gesto a homologar |
| HOM-09 | Corrigir falsa falha de preflight da polenta: a categoria medida quebrava por arredondamento subpixel. Rótulo de categoria não quebra; largura medida recebe pequena folga dentro do padding existente. Não ignorar overflow real. Recalcular diagnóstico a cada preflight; relatar página, objeto e dimensões; diferenciar falha de execução do navegador. | Reprodução Chromium DOM isolado; regressão automatizada; PDF completo a homologar |

## Evidência e limites
- A alpha.1 foi homologada pelo usuário, inclusive exportação PDF e restauração editorial.
- Na cena da polenta convertida a partir do seed, o bloco Categoria passava de 16 para 32 px de altura; após correção 16/16 px e preflight pass. A cena anterior também é corrigida sem migração destrutiva. A causa no arquivo específico do usuário não pode ser confirmada sem o seu backup.
- Os 40 testes anteriores e sete novos casos Node passaram. A execução local da aplicação no Chromium continua bloqueada por política administrativa; HTML estático foi validado com Chromium via set_content. Compilação React e teste de gestos de ponta a ponta não realizados.
- A fase Design Core do roadmap ainda não foi concluída. O número alpha.2 é revisão do Canvas Core, não aprovação da próxima fase.
