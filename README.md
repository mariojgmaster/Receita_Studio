# Receita Studio

Editor editorial de livros de receitas • Node.js 22+ • HTML/CSS/JavaScript sem dependências NPM.

## Executar (Windows/Linux/macOS)

Instale Node.js 22+ e Chrome/Chromium/Edge. Na raiz:

```bash
npm start
```

No Windows, também é possível executar `INICIAR.cmd`. Abra http://127.0.0.1:3000. `CHROME_PATH` permite indicar o executável do navegador. Exemplo PowerShell: `$env:CHROME_PATH='C:\Program Files\Google\Chrome\Application\chrome.exe'`.

A edição funciona localmente, com persistência JSON no diretório `data/`, criado automaticamente. A distribuição inicial com `seed/book.json` e `seed/assets/` importa as 48 receitas e as 12 combinações no primeiro start. O código público não precisa conter a dedicatória privada nem os arquivos de imagens. Sem seed, o Studio cria um livro vazio. Use Backup/Importar para transportar projetos com imagens entre instalações.

## Recursos
- Vários livros, criação, duplicação, exclusão e backup completo.
- Editor de receitas, dedicatória, capa, contracapa, capítulos, textos, índice, cardápios e pratos feitos; reordenação, duplicação e exclusão.
- Seis layouts, três temas, ajustes de cor, tipografia, textura e imagens.
- Acervo local, upload JPG/PNG/WebP até 12 MB; busca Wikimedia Commons sem API key, requer internet. São selecionadas licenças livres suportadas. Confira autoria/licença no site original; créditos ficam na página de impressão.
- Pratos vinculados às receitas, sugestões baseadas nos capítulos (não são sugestões nutricionais nem IA generativa).
- Formatos A4, A5, original e customizado; prévia HTML e PDF pelo mesmo renderer; exportação bloqueada em caso de overflow ou referências ausentes. Layouts mais compactos ou papel maior podem ser necessários para receitas extensas.

## Segurança e limites
Aplicação local, bind padrão 127.0.0.1, sem login. Não exponha publicamente sem autenticação, autorização, isolamento de armazenamento, quotas, HTTPS, backup e revisão de segurança. `HOST`, `PORT`, `STUDIO_DATA` e `CHROME_PATH` podem ser configurados. Exportação usa Chromium headless local, um job por processo. Imagens ilustrativas do projeto original não são fotos de receitas efetivamente preparadas. Receitas sem imagem correspondente são mantidas sem imagem em vez de reutilizar fotografia de outro prato.

## Testes
`npm test` — regras do renderer e integração HTTP (criação, persistência, upload, backup, importação, validação e exclusão). A homologação visual, a exportação real e a consulta externa ainda precisam ser executadas em um navegador e uma rede sem restrições. Para testes manuais: abra o Studio, troque layouts, edite conteúdo, salve/reabra, exporte PDF e confira as dimensões.
