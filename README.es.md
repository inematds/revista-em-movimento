# Revista em Movimento

![Revista em Movimento](guia/assets/banner.jpg)

[Português](README.md) · [English](README.en.md) · [Español](README.es.md) · [Guía y cortos](guia/es/index.html) · [Manual práctico](PLAYBOOK.es.md)

## Qué es

Muchas buenas historias se pierden porque contarlas en video parece difícil. Con este kit gratis de INEMA, divides la historia en partes, pones un dibujo y una frase para cada una, y el programa arma un video vertical con estilo de cómic. Puedes usar tus propios dibujos o pedirle a la IA que los haga, como en los ejemplos. Sirve para guardar una historia familiar, alertar a alguien sobre una estafa o contar un cuento.

- [La historia que contaba la abuela](guia/assets/historia-da-vo.mp4) — el nieto graba a su abuela y la historia se convierte en una película familiar.
- [Mamá, cambié de número](guia/assets/mae-troquei-de-numero.mp4) — una llamada evita una estafa por celular.
- [El pistolero más lento del Oeste](guia/assets/eddie-devagar-v3.mp4) — Eddie Devagar se enfrenta a un duelo al mediodía.
- [El último tren de Santa Poeira](guia/assets/ultimo-trem-v2.mp4) — Rosa tiene que llamar la atención del maquinista antes de que el tren pase de largo.

GPT‑6.2 Astra escribió el motor de montaje en Codex. Los ejemplos usan ilustraciones de Codex ImageGen y narración generada localmente con inemavox. Puedes renderizarlos con los archivos incluidos en el kit.

## El proceso de principio a fin

1. 🧠 Escribe en una frase lo que quieres que el público entienda. Define el gancho, las pistas y lo que conecta la acción con el desenlace.
2. 🧠 Escribe la narración de corrido, divídela en escenas y prepara un JPEG y una grabación de voz por escena.
3. ⚙️ Valida el manifiesto, genera una hoja de contacto y renderiza un MP4 para revisión.
4. 🧠 Pídele a alguien que vea el montaje sin consultar tu ficha y que explique con sus propias palabras el conflicto, el mensaje y qué provoca el desenlace. Corrige lo que su respuesta haya revelado que faltaba.
5. ⚙️ Autoriza la publicación únicamente del MP4 verificado con `conferir_mensagem.py`.

## Instalación

Probado en Linux con Python 3.12, Pillow 10.2 y FFmpeg 6.1. Usa Python 3.10 o posterior y asegúrate de que FFmpeg con libx264 esté disponible desde la terminal.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
ffmpeg -version
```

Ejecuta los siguientes comandos desde la raíz del repositorio.

```bash
python motor.py episodios/eddie-devagar-v3/episodio.json --check
python motor.py episodios/eddie-devagar-v3/episodio.json --size 540 --sheet saida/eddie-folha.jpg
python motor.py episodios/eddie-devagar-v3/episodio.json --out saida/eddie-devagar.mp4
python motor.py episodios/ultimo-trem-v2/episodio.json --out saida/ultimo-trem.mp4
```

La configuración predeterminada es de 1080 × 1920 a 24 fotogramas por segundo. Usa `--size 540` para obtener una vista previa de menor resolución. El motor alarga la escena si la grabación de voz supera la duración indicada. La hoja de muestras muestra el primer y el último fotograma de cada escena.

## Adaptar un episodio

Copia una carpeta de `episodios/`. Sustituye las imágenes y las grabaciones de voz y edita `episodio.json`. `segundos` indica la duración mínima. El campo opcional `camera` recibe coordenadas `[x,y]` de 0 a 1, medidas desde la esquina superior izquierda. `balao` es opcional y puedes ajustar su posición con `balao_lado` y `balao_y`. Omite `voz` para crear una escena silenciosa.

Las ediciones revisadas incluyen la narración completa en el archivo `narracao.txt` de cada episodio. Usa `balao_em` para fijar cuándo aparece un bocadillo, en segundos desde el comienzo de la escena. El menú CC de la guía ofrece subtítulos completos en portugués.
