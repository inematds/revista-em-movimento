# Falhas de produção

| Data | O que quebrou | Menor correção | Origem |
|---|---|---|---|
| 2026-12-12 | A imagem não mostrava o que a voz dizia no Eddie: o chapéu não inclinava, o rival caído ria e os desafiantes tinham o rosto do Eddie. | Conferir cena por cena se gesto, expressão, pessoa e objeto da fala aparecem no quadro. Refazer as artes. | Prompt |
| 2026-12-10 | Curtas passaram na revisão geral sem verificar se alguém recuperava a mensagem e a causa do final. | Exigir respostas livres de quem assiste e associar a revisão ao MP4 e à ficha. | Prompt |
| 2026-12-10 | A virada do duelo ficou ambígua na primeira revisão e o abraço do trem apareceu cedo. | Marcar a volta ao duelo e o instante perdido na voz. Separar a chegada do pai e o abraço. | Prompt |
| 2026-12-10 | A rota de conversão de voz chamou Edge TTS, que retornou HTTP 403. | Sintetizar as cenas com o Chatterbox local do inemavox. | Infra |
| 2026-12-10 | A voz repetiu palavras no fechamento do trem e trocou uma palavra no duelo. | Encurtar as duas falas, regravar e conferir pela transcrição local. | Prompt |
| 2026-12-10 | A instalação direta de Pillow no Python do sistema bloqueou pelo PEP 668. | Criar e ativar o ambiente virtual no playbook. | Infra |
