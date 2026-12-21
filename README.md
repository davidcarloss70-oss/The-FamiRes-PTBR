# The FamiRes em português brasileiro

Tradução em desenvolvimento para PlayStation, edição japonesa SuperLite 1500 Series SLPM-87253. Projeto de [davidcarloss70-oss](https://github.com/davidcarloss70-oss), com tradução, programação e testes assistidos pelo Codex.

![Título](Testes/titulo.png) ![Escolha do cenário](Testes/cenarios.png)

## Como jogar

1. Use uma cópia limpa do BIN japonês e mantenha o CUE na mesma pasta. Confira o SHA-256 do BIN original, `6b677b1950c9e4f3d4443ea0f6cd514ad3df031ccf96349dba54501fb7b6a39b`.
2. Aplique [o patch PPF3](Patches/The-FamiRes-PTBR.ppf) uma única vez à cópia do BIN. Mantenha o nome indicado no CUE.
3. Abra o CUE no emulador e inicie uma nova partida. Para digitar letras latinas, procure ABC/123. Para usar a planta padrão, selecione Modelo e confirme em OK à esquerda.

## Cobertura

A tabela principal tem 1.869 registros editados entre 2.079. Há também 194 entradas em Textos/interface.json e ajustes no módulo de salvamento. A contagem inclui repetições e não mede a porcentagem do jogo traduzida. Foram adaptados os nomes e descrições dos pratos, cenários, eventos, estabelecimentos, equipamentos, perfis, opções e mensagens de gestão. Algumas descrições foram resumidas.

A edição inclui fonte latina acentuada, letreiro inicial, chamada de início e tela de carregamento. As dicas têm fundo opaco e ficam acima da barra financeira.

![Interior](Testes/interior.png) ![Prato](Testes/prato.png)

## Testes e pendências

No PCSX ReARMed, o teste passou pelo primeiro cenário até a escolha do terreno, a planta padrão, a ficha de candidato e a consulta ao cardápio. Veja as [capturas](Testes). Ainda há japonês no teclado, em nomes próprios, em partes do calendário, nas unidades monetárias, nos indicadores de cozinha e em alguns gráficos. A fonte reutiliza símbolos pouco usados. Confira números, acentuação e encaixe nas demais telas. A gravação, a leitura de partidas, os eventos raros e os finais ainda precisam de testes.

## Recompilar

Com Python 3.11, coloque apenas o BIN original e o CUE correspondente em ROM. Execute `python Ferramentas/compilar.py` na raiz. O compilador cria Edicoes e Patches, recalcula a correção de erros dos setores modificados e confere a reconstrução do BIN pelo patch. Feche o jogo antes de gerar. O BIN traduzido desta revisão tem SHA-256 `0b1582f9977587277f604ef41328b4bb40be52e708c4ee298878a9263850d729`.

Textos/ptbr.json usa índices da tabela STR_RES.DAT. Textos/interface.json usa posições no executável. Preserve os marcadores de formatação e teste as linhas editadas no emulador.
