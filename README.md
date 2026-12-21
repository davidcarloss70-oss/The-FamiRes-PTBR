# The FamiRes em português brasileiro

Tradução em desenvolvimento para PlayStation, edição japonesa SuperLite 1500 Series SLPM-87253. Projeto de [davidcarloss70-oss](https://github.com/davidcarloss70-oss), com tradução, programação e testes assistidos pelo Codex.

![Título](Testes/titulo.png) ![Escolha do cenário](Testes/cenarios.png)

## Como jogar

1. Use uma cópia limpa do BIN japonês e mantenha o CUE na mesma pasta. Confira o SHA-256 do BIN original, `6b677b1950c9e4f3d4443ea0f6cd514ad3df031ccf96349dba54501fb7b6a39b`.
2. Aplique [o patch PPF3](Patches/The-FamiRes-PTBR.ppf) uma única vez à cópia do BIN. Mantenha o nome indicado no CUE.
3. Abra o CUE no emulador e inicie uma nova partida. A primeira página do teclado traz A–Z e números. As abas adicionais preservam caracteres japoneses. Para usar a planta padrão, selecione Modelo e confirme em OK à esquerda.

## Cobertura

A tabela principal tem 1.869 registros editados entre 2.079. Há também 198 entradas em Textos/interface.json e 24 mensagens em Textos/cartao.json. A contagem inclui repetições e não mede a porcentagem do jogo traduzida. Foram adaptados os nomes e descrições dos pratos, cenários, eventos, estabelecimentos, equipamentos, perfis, opções e mensagens de gestão. Algumas descrições foram resumidas.

A edição inclui fonte latina acentuada, letreiro inicial, chamada de início e tela de carregamento. As dicas têm fundo opaco e ficam acima da barra financeira.

![Interior](Testes/interior.png) ![Prato](Testes/prato.png)

## Testes e pendências

Na barra inferior, A, M e D indicam ano, mês e dia. Os saldos do painel, da compra de terrenos e da lista de partidas aparecem em ienes (¥ ou Y), sem conversão de moeda. Também foram adaptados gráficos de progresso, velocidade e atributos.

![Teclado](Testes/nome.png) ![Terreno](Testes/terreno.png)

No PCSX ReARMed, o teste do cenário 1 incluiu escolha do terreno, planta padrão, contratação, abertura do restaurante e gravação em cartão virtual isolado de 10 blocos usados. Em outra sessão, a leitura recuperou a loja A, 8% de progresso e 69.341.000 ienes. Durante a revisão a simulação avançou de abril a junho, com clientes, chuva e alterações de caixa. Veja as [capturas](Testes).

![Gravação](Testes/salvo.png) ![Leitura](Testes/partida.png)

Os sete vídeos foram conferidos acionando as rotinas e selecionando os filmes diretamente na memória do emulador. Essas alterações de teste não fazem parte do patch. Os textos dos vídeos ainda estão em japonês. Segue o sentido das mensagens finais.

- Cenário 1 — A sede do governo chegou à cidade!
- Cenário 2 — Você pagou 10 bilhões de ienes em impostos!
- Cenário 3 — Todas as lojas receberam cinco estrelas!
- Cenário 4 — Você vendeu 100 mil porções de lámen!
- Cenário 5 — A Academia Gastronômica foi concluída!
- Derrotas — Você faliu ou o rival vendeu 100 mil porções de guioza.

Ainda falta confirmar os requisitos de vitória em campanhas completas, eventos raros e o encaixe de todos os painéis. Há japonês no clima, em nomes próprios e em partes dos gráficos. A versão segue em revisão.

## Recompilar

Com Python 3.11, coloque apenas o BIN original e o CUE correspondente em ROM. Execute `python Ferramentas/compilar.py` na raiz. O compilador cria Edicoes e Patches, recalcula a correção de erros dos setores modificados e confere a reconstrução do BIN pelo patch. Feche o jogo antes de gerar. O BIN traduzido desta revisão tem SHA-256 `ee199f4b912a22288ddec79127952b77974260a2d941654967a4798b1991ce3c`.

Textos/ptbr.json usa índices da tabela STR_RES.DAT. Textos/interface.json usa posições no executável. Preserve os marcadores de formatação e teste as linhas editadas no emulador.
