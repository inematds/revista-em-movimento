# Revista em Movimento

![Revista em Movimento](guia/assets/banner.jpg)

[English](README.en.md) · [Español](README.es.md) · [Guia e curtas](guia/index.html) · [Playbook](PLAYBOOK.md)

## O que é

Muita história boa se perde porque contar em vídeo parece difícil. Com este kit grátis do INEMA, você divide a história em partes, junta um desenho e uma fala para cada parte, e o programa monta um vídeo vertical com cara de revista em quadrinhos. Os desenhos podem ser seus ou pedidos à IA, como nos exemplos. Serve para guardar uma história da família, avisar alguém sobre um golpe ou contar um conto.

- [A história que a vó contava](guia/assets/historia-da-vo.mp4) — o neto grava a avó e a história vira um filme da família.
- [Mãe, troquei de número](guia/assets/mae-troquei-de-numero.mp4) — uma ligação evita um golpe pelo celular.
- [O pistoleiro mais lento do Oeste](guia/assets/eddie-devagar-v3.mp4) — Eddie Devagar e um duelo ao meio-dia.
- [O último trem de Santa Poeira](guia/assets/ultimo-trem-v2.mp4) — Rosa precisa chamar a atenção do maquinista antes que o trem passe direto.

O GPT‑6.2 Astra, no Codex, escreveu o motor de montagem. Os exemplos usam ilustrações do Codex ImageGen e narração local do inemavox. O render funciona com os arquivos incluídos no kit.

## O processo, do início ao fim

1. 🧠 Escreva em uma frase o que você quer que o público entenda. No [playbook](PLAYBOOK.md#5-teste-se-a-mensagem-chegou), defina o gancho, as pistas e o que liga a ação ao final.
2. 🧠 Escreva a narração corrida, divida em cenas e prepare um JPEG e uma gravação de voz por cena.
3. ⚙️ Valide o manifesto, gere uma folha de amostras e renderize um MP4 de revisão.
4. 🧠 Peça a alguém para assistir ao corte sem ver sua ficha e explicar com as próprias palavras o conflito, a mensagem e a causa do desfecho. Corrija o que a resposta revelou que ficou faltando.
5. ⚙️ Libere para publicação apenas o MP4 conferido, usando `conferir_mensagem.py`.

## Instalação técnica

Testado em Linux com Python 3.12, Pillow 10.2 e FFmpeg 6.1. Use Python 3.10 ou superior e FFmpeg com libx264 acessível pelo terminal.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
ffmpeg -version
```

Os comandos abaixo rodam a partir da raiz do repositório.

```bash
python motor.py episodios/eddie-devagar-v3/episodio.json --check
python motor.py episodios/eddie-devagar-v3/episodio.json --size 540 --sheet saida/eddie-folha.jpg
python motor.py episodios/eddie-devagar-v3/episodio.json --out saida/eddie-devagar.mp4
python motor.py episodios/ultimo-trem-v2/episodio.json --out saida/ultimo-trem.mp4
```

O padrão é 1080 × 1920, com 24 quadros por segundo. Use `--size 540` para uma prévia mais leve. O motor preserva falas que ultrapassam a duração pedida. A folha mostra o primeiro e o último quadro de cada cena.

## Adaptar um episódio

Copie uma pasta de `episodios/`. Troque as imagens e as falas e edite o `episodio.json`. `segundos` é a duração mínima. `camera` opcional recebe `[x,y]` de 0 a 1, a partir do canto superior esquerdo. `balao` é opcional e aceita `balao_lado` e `balao_y`. Omitir `voz` produz uma cena silenciosa.

Na edição revisada, a transcrição narrada está no arquivo `narracao.txt` de cada episódio. Use `balao_em` para marcar, em segundos a partir do início da cena, quando uma fala aparece no balão. O botão CC dos players abre a legenda integral.
