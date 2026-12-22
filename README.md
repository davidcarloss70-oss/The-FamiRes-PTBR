# The FamiRes em português brasileiro

Tradução em desenvolvimento para PlayStation, edição japonesa SuperLite 1500 Series SLPM-87253. Projeto de [davidcarloss70-oss](https://github.com/davidcarloss70-oss), com tradução, programação e testes assistidos pelo Codex.

![Título](Testes/titulo.png) ![Escolha do cenário](Testes/cenarios.png)

## Como jogar

1. Use uma cópia limpa do BIN japonês e mantenha o CUE na mesma pasta. Confira o SHA-256 do BIN original, `6b677b1950c9e4f3d4443ea0f6cd514ad3df031ccf96349dba54501fb7b6a39b`.
2. Aplique [o patch PPF3](Patches/The-FamiRes-PTBR.ppf) uma única vez à cópia do BIN. Mantenha o nome indicado no CUE.
3. Abra o CUE no emulador e inicie uma nova partida. A primeira página do teclado traz A–Z e números. As abas adicionais preservam caracteres japoneses. Para usar a planta padrão, selecione Modelo e confirme em OK à esquerda.

## Cobertura

A tabela principal tem 2.017 registros editados entre 2.079. Há também 258 entradas em Textos/interface.json e 24 mensagens em Textos/cartao.json. A contagem inclui repetições e não mede a porcentagem do jogo traduzida. Foram adaptados os nomes e descrições dos pratos, cenários, eventos, estabelecimentos, equipamentos, perfis, opções e mensagens de gestão. Algumas descrições foram resumidas. Cabeçalhos de relatórios, valores em dinheiro, avisos e o título da partida no cartão também estão em português.

A edição inclui fonte latina acentuada, letreiro inicial, chamada de início e tela de carregamento. As dicas têm fundo opaco e ficam acima da barra financeira.

![Interior](Testes/interior.png) ![Prato](Testes/prato.png)

## Testes e pendências

Na barra inferior, A, M e D indicam ano, mês e dia. Os saldos do painel, da compra de terrenos e da lista de partidas aparecem em ienes (¥ ou Y), sem conversão de moeda. Também foram adaptados gráficos de progresso, velocidade e atributos.

![Teclado](Testes/nome.png) ![Terreno](Testes/terreno.png)

No PCSX ReARMed, o teste do cenário 1 incluiu escolha do terreno, planta padrão, contratação, abertura do restaurante e gravação em cartão virtual isolado de 10 blocos usados. Em outra sessão, a leitura recuperou a loja A, 8% de progresso e 69.341.000 ienes. Durante a revisão a simulação avançou de abril a junho, com clientes, chuva e alterações de caixa. Veja as [capturas](Testes).

![Gravação](Testes/salvo.png) ![Leitura](Testes/partida.png)

Os sete vídeos foram conferidos acionando as rotinas e selecionando os filmes diretamente na memória do emulador. Essas alterações de teste não fazem parte do patch. A mensagem final de cada vídeo recebeu uma faixa em português durante 106 quadros, num total de 742 quadros. A faixa mantém o áudio original. A animação anterior, a marca e trechos de transição podem conter japonês.

![Vitória](Testes/vitoria3.png) ![Derrota](Testes/derrota2.png)

As mensagens finais correspondem aos seguintes resultados.

- Cenário 1 — A sede do governo chegou à cidade!
- Cenário 2 — Você pagou 10 bilhões de ienes em impostos!
- Cenário 3 — Todas as lojas receberam cinco estrelas!
- Cenário 4 — Você vendeu 100 mil porções de lámen!
- Cenário 5 — A Academia Gastronômica foi concluída!
- Derrotas — Você faliu ou o rival vendeu 100 mil porções de guioza.

Ainda falta confirmar os requisitos de vitória em campanhas completas, eventos raros e o encaixe de todos os painéis. Os oito indicadores de clima foram adaptados para o espaço de quatro letras. Há japonês nas abas adicionais do teclado e em partes dos gráficos. A versão segue em revisão.

## Editor de tradução

Mantenha [TheFamiResTradutor.exe](TheFamiResTradutor.exe) na raiz do projeto junto às pastas Ferramentas e Textos. No Windows, abra o programa, selecione a categoria e busque um número ou uma palavra. A busca ignora acentos. O painel superior mostra a versão salva e o inferior permite editá-la.

O editor reúne 2.339 entradas em cinco categorias, incluindo 33 rótulos gráficos e as sete mensagens finais. A edição de gráficos é textual. Preserve os marcadores de formatação. Use Ctrl+S para salvar. O arquivo anterior fica em Edicoes/Backups. Para restaurá-lo, feche o programa e copie a versão desejada para Textos com o nome original.

Feche o emulador e use **Gerar ROM e patch** com o BIN original e o CUE em ROM. A geração atualiza Edicoes e Patches. Consulte Edicoes/resultado.txt em caso de erro. O limite em caracteres não garante o encaixe visual.

## Recompilar

Para usar os fontes no Windows, instale Python 3.11, Pillow 13 e a fonte Arial Bold. Abra o editor com `python Ferramentas/editor.py`. Para compilar pela linha de comando, coloque apenas o BIN original e o CUE correspondente em ROM. Execute `python Ferramentas/compilar.py` na raiz. O compilador cria Edicoes e Patches, recalcula a correção de erros dos setores modificados e confere a reconstrução do BIN pelo patch. Feche o jogo antes de gerar. O BIN traduzido desta revisão tem SHA-256 `36d04ffc52fba7a906cb724cca414d8aecf20807fce731c2fb139816ba1c4854`.

Textos/ptbr.json usa índices da tabela STR_RES.DAT. Textos/interface.json usa posições no executável. Preserve os marcadores de formatação e teste as linhas editadas no emulador.

Os [anúncios](Testes/anuncios.png) exibem custos mensais em ienes. A letra k indica mil e mi indica milhão. A [lista de funcionários](Testes/idades.png) exibe a idade em anos.

Os 148 funcionários foram romanizados com A a Z. Leituras sem indicação fonética são estimativas. O jogo mostrou instabilidade com nomes completos longos. Nos registros 300 a 447, preserve o espaço final e use até 12 posições no total. O prenome pode aparecer abreviado.
