# Pokémon Pokopia em português brasileiro

## Versão 3.0.0-beta.7 para Windows

**[Baixar o pacote DigoTK em ZIP](https://github.com/DigoTK/pokemon-pokopia-pt-br/releases/download/v3.0.0-beta.7/Pokemon-Pokopia-PT-BR-DigoTK-v3.0.0-beta.7.zip)** · [Histórico de alterações](CHANGELOG.md) · [Histórico de alterações](CHANGELOG.md) · [Histórico de alterações](CHANGELOG.md) · [Histórico de alterações](CHANGELOG.md) · [Leia-me](LEIA-ME.txt) · [Golpes e fontes](docs/golpes-3.0.0.md)

Extraia o ZIP para acessar o instalador, o `LEIA-ME.txt` e o `GOLPES.txt`.

> **É necessário ter uma cópia própria e legítima do jogo 3.0.0.** O pacote não fornece nem baixa o jogo, atualizações, chaves ou arquivos originais do jogo. O instalador aplica os textos e as alterações gráficas da tradução no seu computador. Compartilhe o link desta página. A pasta do mod gerada localmente, os backups e a cópia traduzida contêm dados da sua instalação e não devem ser redistribuídos.

Projeto de fãs independente, sem vínculo oficial com Nintendo, The Pokémon Company, Game Freak ou Creatures. As marcas pertencem aos respectivos titulares.

Adaptação comunitária e não oficial da [tradução v2.6.1 de LucianoNeo](https://github.com/LucianoNeo/pokemon-pokopia-pt-br/releases/tag/v2.6.1). Para o jogo **2.0.1 ou 2.0.1a**, use aquela versão.

Esta beta inclui os textos do evento de Natal, trocas de presentes, acessórios, fotos, itens e menus da atualização. O catálogo usa a localização em inglês. A tradução das novas falas teve auxílio de tradução automática local e revisão parcial. Ainda pode haver trechos literais, concordância inadequada e quebras de linha fora de lugar. Os nomes dos Pokémon foram preservados. Os nomes dos golpes podem ser traduzidos opcionalmente.

## Créditos

- [LucianoNeo](https://github.com/LucianoNeo/pokemon-pokopia-pt-br) criou o projeto original, a tradução e o instalador usados como base.
- [Pedro Freitas (p-freitas)](https://github.com/p-freitas) contribuiu para o [catálogo textual 2.0.1](https://github.com/LucianoNeo/pokemon-pokopia-pt-br/commit/d536adc).
- [DigoTK](https://github.com/DigoTK) é colaborador deste fork para o jogo 3.0.0. A localização teve auxílio de IA.
- O modo de instalação separado usa o [formato de mod de dados do Modtopia](https://github.com/Dittobyte/modtopia/blob/main/docs/guides/assets.md).

## Instalar como mod do Recompia

**Já usa uma beta anterior?** Feche o jogo e o Recompia. O instalador identifica as versões deste fork pelo arquivo de identificação, valida o novo mod e substitui a pasta inteira em `mods/pokopia_ptbr`. A versão anterior fica em `backups-ptbr`, fora dos mods ativos. Se o instalador não reconhecer a pasta, ele interrompe a instalação para preservar o conteúdo.

[Baixar apenas o instalador para Windows](https://github.com/DigoTK/pokemon-pokopia-pt-br/releases/download/v3.0.0-beta.7/Pokemon-Pokopia-PT-BR-Installer-v3.0.0-beta.7.exe)

1. Abra o jogo 3.0.0 uma vez para que o Recompia extraia os arquivos. Feche o jogo e o launcher.
2. Execute **Pokemon-Pokopia-PT-BR-Installer-v3.0.0-beta.7.exe**. A tradução já está no executável e funciona offline.
3. Clique em **Instalar como mod do Recompia**. Selecione a pasta que contém `Recompia.exe`.
4. Para usar os nomes em português, marque **Traduzir também os nomes dos golpes**. A opção vem desmarcada. Confira o destino `mods/pokopia_ptbr`, clique em **Aplicar tradução** e confirme.
5. Abra a aba **Mods** do Recompia e confira se **Pokopia PT-BR** está ativo. Use o idioma **inglês** e reinicie o jogo. Se houver mais de um mod de tradução, deixe apenas um ativo.

O instalador lê o caminho configurado no `pkp.ini` e verifica os quatro arquivos pelo SHA-256. O mod é gerado localmente com os arquivos da sua cópia do jogo. Ele preserva o RomFS, o NUP, os saves, os outros mods e a lista de ativação do launcher. Se já houver uma instalação direta da tradução, restaure os originais antes de usar este modo.

Para desativar, desmarque **Pokopia PT-BR** na aba **Mods**. Para remover, feche o jogo e mova apenas `mods/pokopia_ptbr` para fora da pasta de mods.

## Nomes dos golpes

O [glossário com fontes](docs/golpes-3.0.0.md) cobre 38 nomes e 220 campos, incluindo falas e tutoriais. Por exemplo, Water Gun vira Revólver d’Água e Hydro Pump vira Jato d’Água. Para alternar no mod do Recompia, feche o jogo, escolha de novo o botão de mod e reaplique a tradução com a opção desejada. No modo de substituição direta ou NUP, use o backup ou arquivo original.

## Outros formatos

- **Pasta RomFS** — a instalação direta substitui quatro arquivos e cria backup em `%LOCALAPPDATA%\PokemonPokopiaPTBR\backups`. Para restaurar, feche o jogo, confira o destino em `backup-manifest.json` e copie de volta o par C0 e a subpasta `motor_asset_re` desse backup.

- **NUP** — escolha **Selecionar NSP/NUP** e salve a cópia traduzida em outro arquivo. Reserve espaço para uma cópia completa do jogo e para arquivos temporários. O NUP original é preservado.
- **NSP** — o arquivo não é alterado. Para gerar o mod LayeredFS, selecione também um RomFS original extraído da versão 3.0.0 e a pasta `load` do perfil do Eglantine. O instalador não consegue verificar o título de um NSP criptografado. Use o NSP correto e confira o perfil antes de confirmar.

## Conteúdo da distribuição

Desde a beta 3, o instalador reconstrói os bancos de texto usando sua cópia local. O pacote de tradução contém catálogos em português, alterações referentes a 40 imagens traduzidas e metadados para aplicação e verificação. Os quatro arquivos de RomFS da versão 2.0.1 herdados do projeto original saíram da árvore atual. O histórico Git e as versões anteriores permanecem disponíveis.

## Desenvolvimento

A [auditoria da versão 3.0.0](docs/auditoria-3.0.0.md) descreve a cobertura e os limites da revisão. Consulte as [instruções de compilação e teste](tools/installer/README.md) e o [editor de textos](tools/text-editor/README.md). O arquivo [pt-BR.json](3.0.0/pt-BR.json) contém as alterações por banco, linha e coluna. Para comparar a tradução no editor, use uma cópia instalada e o backup original da mesma versão.
