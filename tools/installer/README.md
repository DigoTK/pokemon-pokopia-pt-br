# Instalador offline para Windows

Use Python 3.12 de 64 bits com Tk e uma pasta RomFS original do jogo 3.0.0. O script cria um ambiente de compilação em uma pasta temporária e instala as dependências. Execute na raiz do repositório.

```powershell
.\tools\installer\build.ps1 -Python "C:\Python312\python.exe" -RomFS "D:\Recompia\nup_dump\base\romfs" -OutputDirectory "D:\saida"
```

O arquivo `3.0.0/pt-BR.json` associa cada chave `banco:linha:coluna` ao texto traduzido. O gerador confere os hashes de entrada, recompõe as tabelas, valida cada banco compactado e valida as 40 imagens traduzidas do projeto anterior. O arquivo intermediário local `ptbr.zip` contém os dois catálogos, as alterações gráficas de `3.0.0/imagens-pt-BR.zip` e dois manifestos de integridade. O instalador executa a mesma função de reconstrução na cópia local do usuário. Não publique o RomFS, o NUP, nem a pasta de mod gerada.

A compilação usa o número de versão do instalador para gerar a linha de crédito da tela inicial. O script title_credit.ps1 usa as fontes do Windows. O codificador ispc_texcomp recompila somente os blocos do crédito. Rode também o teste de regressão com python tools/installer/check_translation.py para verificar ambos os catálogos sem abrir o jogo.

## Verificação sem instalação

Use `--verify` seguido do caminho de um RomFS ou NUP. O executável retorna 0 se o pacote for compatível, 2 se a pasta não for reconhecida e 1 em caso de erro. A operação usa arquivos temporários e não grava na pasta do jogo.

## Testes de integração

Com o pacote intermediário gerado e a dependência `zstandard` instalada no ambiente de teste, execute sem a opção de otimização do Python.

```powershell
python tools/installer/test_300.py "D:\Recompia\nup_dump\base\romfs" "D:\Recompia\Rom\Pokopia.nup"
```

O segundo argumento é opcional. O teste de NUP requer espaço temporário para uma cópia integral do contêiner. Os testes verificam rejeição de índice incompatível, backup, reversão após falha simulada, instalação em pasta, saída LayeredFS, leituras do catálogo e integridade da cópia NUP. Não abrem o jogo nem o emulador.

O modo de linha de comando `--recompia-mod` recebe a pasta que contém `Recompia.exe`. Ele grava o mod localmente em `mods/pokopia_ptbr` sem abrir a interface. Uma pasta de destino conflitante interrompe a instalação. O teste de integração verifica esse modo, a reinstalação e a preservação dos originais.

Acrescente `--golpes` depois do caminho do Recompia para ativar os nomes localizados. A compilação incorpora os dois catálogos. O teste troca de variante e confere os campos contra os JSONs.

## Pacote para distribuição

Execute `python tools/installer/package_release.py "D:\saida\Pokemon-Pokopia-PT-BR-Installer-v3.0.0-beta.6.exe"`. O script inclui apenas o instalador, o leia-me e a lista de golpes gerada a partir da documentação. Ele confere o glossário e verifica a integridade do ZIP antes da publicação.
