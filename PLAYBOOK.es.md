# Dale movimiento a tu cómic

El kit usa el mismo motor para los cuatro episodios. Para crear otro, modifica el manifiesto y sustituye los archivos de ilustración y de voz.

```text
Mensaje → historia → escenas JPEG y voz → MP4 de revisión → prueba de comprensión → MP4 aprobado
```

## Antes de empezar

El ejemplo se montó en Linux con Python 3.12, Pillow 10.2 y FFmpeg 6.1. El montaje local usa software gratuito y puede funcionar sin internet después de la instalación. Puedes crear nuevas ilustraciones con la herramienta que elijas.

## Archivos

| Ruta | Uso |
|---|---|
| `motor.py` | Lee las escenas, anima el encuadre, monta las intervenciones de voz y exporta el vídeo |
| `conferir_mensagem.py` | Libera el corte asociado a una revisión de comprensión completa |
| `requirements.txt` | Dependencia para el montaje |
| `episodios/eddie-devagar-v3/` | Primer episodio, con su manifiesto, ilustraciones y grabaciones de voz |
| `episodios/ultimo-trem-v2/` | Segundo episodio, con el mismo formato |
| `guia/` | Guía en tres idiomas y cortos listos para ver |

## 1. Ejecuta el ejemplo

⚙️ Empieza en una carpeta vacía con Git, Python y FFmpeg instalados.

```bash
git clone https://github.com/inematds/revista-em-movimento.git
cd revista-em-movimento
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p saida
python3 motor.py episodios/eddie-devagar-v3/episodio.json --check
```

La validación debe indicar que hay trece escenas y mostrar el mensaje `entradas válidas`.

## 2. Crea la secuencia

🧠 Abre Codex y usa GPT‑6.2 Astra con tu suscripción. Usa esta solicitud como punto de partida.

> Usa GPT-6.2 Astra en Codex. Lee AGENTS.md y el PLAYBOOK. Mi idea: [tu historia]. Antes de dividirla en viñetas, propón en una frase lo que el público debe entender. Define qué conflicto abre el video, qué pistas deben aparecer y por qué ocurre el desenlace. Guarda la ficha en mensagem.json antes de escribir la narración. Escribe la narración de corrido, luego separa las intervenciones por escena y monta un MP4 para revisión con mis imágenes y grabaciones. Usa la prueba de comprensión del PLAYBOOK para aprobar la publicación de la versión final.

Crea `episodios/minha-historia/` y guarda allí las ilustraciones, las grabaciones y el manifiesto `episodio.json`. Un manifiesto de una sola escena tiene este aspecto.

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

Los nombres de los archivos deben coincidir con los del manifiesto. La cámara interpreta [x, y] como proporciones del ancho y el alto de la imagen, y la grabación de voz puede alargar la escena.

En Codex, abre la carpeta raíz del kit, donde está `motor.py`. Después de guardar los tres archivos, valida tu episodio.

```bash
python3 motor.py episodios/minha-historia/episodio.json --check
```

## 3. Revisa la hoja de muestras antes de exportar

⚙️ Revisa las imágenes del principio y del final de cada escena.

```bash
python3 motor.py episodios/ultimo-trem-v2/episodio.json --size 540 --sheet saida/trem-folha.jpg
```

Para revisar tu propio corto, sustituye `ultimo-trem-v2` por `minha-historia` en la ruta del manifiesto.

Si un bocadillo tapa una cara, cambia su posición en el manifiesto y genera otra hoja. Si el texto solo cabe con letra pequeña, recorta algunas palabras y vuelve a generar la hoja.

## 4. Exporta y comprueba el vídeo

⚙️ Renderiza el vídeo y consulta los datos del archivo.

```bash
python3 motor.py episodios/ultimo-trem-v2/episodio.json --out saida/ultimo-trem.mp4
ffprobe -v error -show_entries stream=codec_name,width,height saida/ultimo-trem.mp4
```

Para exportar tu corto, sustituye `ultimo-trem-v2` por `minha-historia` en las rutas del ejemplo.

El archivo contiene vídeo H.264 de 1080 × 1920 y audio AAC. Velo en el móvil y comprueba el orden de las acciones, los bocadillos y el final de cada intervención.

Con el episodio nuevo en la carpeta indicada, usa estos comandos para revisarlo y montarlo.

```bash
python3 motor.py episodios/minha-historia/episodio.json --size 540 --sheet saida/minha-historia.jpg
python3 motor.py episodios/minha-historia/episodio.json --out saida/minha-historia.mp4
```

## 5. Comprueba si el mensaje llegó

Antes de empezar la producción, escribe en `mensagem.json` las cuatro respuestas de abajo. Deja la ficha en manos de quienes preparan y revisan el video.

| Qué definir | Qué registrar |
|---|---|
| Gancho | Qué conflicto o pregunta debe captar el público en los primeros cinco segundos y por qué importa. |
| Mensaje | Una frase que exprese qué debe entender el público después de ver el video. |
| Causa | La secuencia que une la pista inicial, la acción decisiva y la consecuencia, con la escena que permite ver u oír cada conexión. |
| Desenlace | La frase o imagen que responde a la pregunta planteada al principio. |

```json
{
  "gancho": "Qué capta la atención al principio.",
  "mensagem": "La idea que debe quedar.",
  "causa": "La pista, la acción y la consecuencia.",
  "desfecho": "La escena que responde al inicio."
}
```

En **Eddie**, la regla plantea la pregunta de cómo gana. La mirada prepara la pista. El celular ayuda a entender el reflejo. El final debe dejar claro que pensar antes de actuar le cuesta un instante al rival. En **El último tren**, el público debe ver u oír desde el principio que el maquinista solo se detiene si ve la luz de la señal. Así, el farol de Rosa cobra sentido antes de que oigamos los frenos. El reloj detenido puede marcar la hora, pero el tren se detiene gracias a la luz.

### Haz la prueba con el MP4 final

1. ⚙️ Prepara el formulario para el montaje que se va a ver.

   ```bash
   python3 conferir_mensagem.py saida/minha-historia.mp4 mensagem.json --preparar > revisao.json
   ```

2. 🧠 Envía solo el MP4 y las cuatro preguntas del formulario a alguien del público objetivo que no tenga contexto previo. Pídele que vea los primeros cinco segundos sin sonido y responda sobre el gancho. Luego, que reinicie y vea el vídeo completo con sonido. Registra cada respuesta con las propias palabras de la persona y pídele que señale la escena, el instante o la frase que la sustenta. Puede decir si algo le resultó confuso. Haz la revisión sin mostrarle la ficha, el guion ni las respuestas esperadas.

3. 🧠 Quien verifica la revisión compara las respuestas registradas con `mensagem.json`. Registra el nombre de quien vio el vídeo en `revisor`, el de quien verifica en `responsavel_pela_conferencia` y si la revisión fue a ciegas en `assistiu_sem_ver_a_ficha`. Completa `corresponde_a_ficha` para cada punto. Acepta otras palabras que mantengan el sentido e identifiquen la misma causa. Si la persona que vio el video dice que no entendió, se limita a repetir las acciones, atribuye el final a una causa equivocada o llena un vacío con una suposición, marca `false`. Corrige la frase o la imagen donde la historia dejó de mostrar la conexión y repite la prueba con otra persona o en una sesión nueva. Una puntuación alta o una transcripción fiel no sustituye la prueba.

4. ⚙️ Autoriza la copia para su publicación solo después de registrar las cuatro respuestas.

   ```bash
   python3 conferir_mensagem.py saida/minha-historia.mp4 mensagem.json revisao.json \
     --liberar aprovados/minha-historia-v1.mp4
   ```

   La salida debe mostrar `Revisão de compreensão aprovada para este MP4`. Si la revisión está incompleta, alguna respuesta queda sin marcar como acorde con la ficha o el MP4 o la ficha cambian, el comando termina con un error y no crea la copia. Usa la copia aprobada para publicar. Para un nuevo corte aprobado, elige otro destino, como `aprovados/minha-historia-v2.mp4`. Si el destino ya existe, el comando conserva la versión anterior y devuelve un error. El programa comprueba el registro y los archivos. Quien ve el video demuestra lo que entendió y otra persona compara sus respuestas con la ficha.

## Volver a ejecutar el renderizado

El renderizado comienza cuando lo solicitas. Cada ejecución muestra el resultado en la terminal. Para diagnosticar un fallo, usa `--check` y busca el número de escena en el mensaje de error. Si una escena está en silencio, comprueba que el manifiesto incluya `voz` y que el archivo tenga señal de audio. Si la última intervención es demasiado larga, mide la duración de la grabación antes de renderizar.
