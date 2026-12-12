# Faça sua revista se mover

O kit usa o mesmo motor para os quatro episódios. Para criar outro, você muda o manifesto e os arquivos de arte e voz.

```text
Mensagem → história → cenas JPEG + voz → MP4 de revisão → teste de compreensão → MP4 aprovado
```

## Antes de começar

O exemplo foi montado em Linux com Python 3.12, Pillow 10.2 e FFmpeg 6.1. A montagem local usa software gratuito e pode rodar sem internet depois da instalação. A criação de novas ilustrações depende da ferramenta que você escolher.

## Arquivos

| Caminho | Uso |
|---|---|
| `motor.py` | Lê as cenas, anima o enquadramento, compõe as falas e exporta o vídeo |
| `conferir_mensagem.py` | Libera o corte associado a uma revisão de compreensão completa |
| `requirements.txt` | Dependência de composição |
| `episodios/eddie-devagar-v3/` | Primeiro episódio, com manifesto, arte e voz |
| `episodios/ultimo-trem-v2/` | Segundo episódio, com o mesmo formato |
| `guia/` | Guia em três idiomas e os curtas prontos para assistir |

## 1. Faça o exemplo rodar

⚙️ Comece numa pasta vazia com Git, Python e FFmpeg instalados.

```bash
git clone https://github.com/inematds/revista-em-movimento.git
cd revista-em-movimento
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p saida
python3 motor.py episodios/eddie-devagar-v3/episodio.json --check
```

A validação deve mostrar treze cenas e a mensagem `entradas válidas`.

## 2. Crie a sequência

🧠 Abra o Codex com o GPT‑6.2 Astra pela assinatura. Use este pedido como ponto de partida.

> Leia o README, este playbook e o manifesto de um episódio. Minha história é [sua ideia]. Escreva primeiro o que o público deve entender em uma frase. Diga o que o começo faz a pessoa querer descobrir, o que está em jogo, quais pistas precisam aparecer e por que o final acontece. Salve as quatro respostas iniciais em `mensagem.json` antes de escrever a narração. Escreva a narração corrida antes de dividi-la em quadros. Para cada quadro, indique o que a imagem prova, o que a voz acrescenta e onde a câmera deve olhar. Guarde os balões para diálogos curtos.

Crie `episodios/minha-historia/` e salve a arte, as gravações e o manifesto `episodio.json` nessa pasta. Um manifesto de uma cena fica assim.

```json
{
  "titulo": "A carta no deserto",
  "edicao": "03",
  "cor": "#B44730",
  "cenas": [
    {
      "arte": "01.jpg",
      "voz": "01.wav",
      "segundos": 4.2,
      "texto": "O vento trouxe uma carta sem remetente.",
      "camera": [0.48, 0.55]
    }
  ]
}
```

O motor só encontra arquivos cujos nomes batem com o manifesto. A câmera lê [x, y] em proporções da imagem e a voz pode estender a duração da cena.

No Codex, abra a raiz do kit, onde está o arquivo `motor.py`. Depois de salvar os três arquivos, valide seu episódio.

```bash
python3 motor.py episodios/minha-historia/episodio.json --check
```

## 3. Confira a página antes de exportar

⚙️ Veja as imagens no começo e no fim de cada cena.

```bash
python3 motor.py episodios/ultimo-trem-v2/episodio.json --size 540 --sheet saida/trem-folha.jpg
```

Para conferir seu próprio curta, troque `ultimo-trem-v2` por `minha-historia` no caminho do manifesto.

Se o balão cobrir um rosto, mude a posição no manifesto e gere outra folha. Se o texto couber só com letra pequena, corte palavras e gere novamente.

## 4. Exporte e confira

⚙️ Renderize e leia os dados do vídeo.

```bash
python3 motor.py episodios/ultimo-trem-v2/episodio.json --out saida/ultimo-trem.mp4
ffprobe -v error -show_entries stream=codec_name,width,height saida/ultimo-trem.mp4
```

Para exportar seu curta, troque `ultimo-trem-v2` por `minha-historia` nos caminhos do exemplo.

O arquivo tem vídeo H.264 de 1080 × 1920 e áudio AAC. Assista no celular e confira a ordem das ações, os balões e o fim de cada fala.

Com o episódio novo na pasta indicada, use estes comandos para conferir e fazer a montagem.

```bash
python3 motor.py episodios/minha-historia/episodio.json --size 540 --sheet saida/minha-historia.jpg
python3 motor.py episodios/minha-historia/episodio.json --out saida/minha-historia.mp4
```

## 5. Teste se a mensagem chegou

Antes de produzir, escreva `mensagem.json` com as quatro respostas abaixo. Guarde a ficha com quem prepara e confere o vídeo.

| O que definir | O que registrar |
|---|---|
| Gancho | Que conflito ou pergunta o público deve captar nos primeiros cinco segundos e por que importa. |
| Mensagem | Uma frase do que o público deve entender depois de assistir. |
| Causa | A sequência que liga a pista inicial, a ação decisiva e a consequência, com a cena que torna cada ligação visível ou audível. |
| Desfecho | A fala ou imagem que responde à pergunta aberta no início. |

```json
{
  "gancho": "O que prende a atenção no começo.",
  "mensagem": "A ideia que deve ficar.",
  "causa": "A pista, a ação e a consequência.",
  "desfecho": "A cena que responde ao começo."
}
```

No **Eddie**, a regra abre a pergunta de como ele vence. O olhar prepara a pista. O celular ajuda a entender o reflexo. O final precisa deixar claro que pensar antes de agir custa um instante ao rival. No **Último Trem**, o público precisa ver ou ouvir cedo que o maquinista só para se vir a luz do sinal. Assim o lampião de Rosa faz sentido antes de ouvirmos os freios. O relógio parado pode marcar o tempo, mas a parada depende da luz.

### Faça o teste com o MP4 final

1. ⚙️ Prepare o formulário para o corte que será assistido.

   ```bash
   python3 conferir_mensagem.py saida/minha-historia.mp4 mensagem.json --preparar > revisao.json
   ```

2. 🧠 Envie somente o MP4 e as quatro perguntas do formulário a alguém do público em contexto novo. Peça que veja os primeiros cinco segundos sem som e responda sobre o gancho. Depois, peça que reinicie e assista até o fim com som. Registre a resposta de cada pergunta nas palavras da pessoa e peça que aponte a cena, o instante ou a fala que sustenta a resposta. Ela pode dizer que algo ficou confuso. Faça a leitura sem mostrar a ficha, o roteiro ou as respostas esperadas.

3. 🧠 Quem confere compara as respostas registradas com `mensagem.json`. Registre o nome do revisor em `revisor`, o de quem compara em `responsavel_pela_conferencia` e se a revisão foi cega em `assistiu_sem_ver_a_ficha`. Preencha `corresponde_a_ficha` para cada item. Aceite outras palavras que mantenham o sentido e a mesma causa. Se o revisor disser que não entendeu, só repetir ações, atribuir o final a uma causa errada ou preencher uma lacuna com suposição, marque `false`. Corrija a fala ou a imagem onde a história deixou de mostrar o elo e repita com uma pessoa ou sessão nova. Uma nota alta ou uma transcrição fiel não substitui o teste.

4. ⚙️ Libere a cópia para publicação somente depois de registrar as quatro respostas.

   ```bash
   python3 conferir_mensagem.py saida/minha-historia.mp4 mensagem.json revisao.json \
     --liberar aprovados/minha-historia-v1.mp4
   ```

   A saída deve informar `Revisão de compreensão aprovada para este MP4`. Se a revisão estiver incompleta, alguma resposta não estiver marcada como correspondente à ficha ou o MP4 ou a ficha mudarem, o comando encerra com erro e não cria a cópia. Use a cópia aprovada para publicar. Para um novo corte aprovado, use outro destino, como `aprovados/minha-historia-v2.mp4`. Se o destino já existir, o comando preserva a versão que está lá e retorna erro. O programa confere o registro e os arquivos. Quem confirma a compreensão é a pessoa que assiste, com a comparação feita por outra pessoa.

## Rodar novamente

O render começa sob demanda. Cada execução imprime o resultado no terminal. Para diagnosticar uma falha, use `--check` e leia o número da cena no erro. Se a cena estiver silenciosa, confirme se tem `voz` no manifesto e se o arquivo tem sinal. Se a fala final for longa demais, meça o áudio antes de renderizar.
