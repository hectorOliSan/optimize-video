import sys
import ffmpeg

from pathlib import Path

from decorators import handle_errors, print_styled

OUTPUT_DIR = Path("output")

@handle_errors("Error al optimizar el vídeo")
def optimize_video(video_file: str) -> None:
    """Optimiza el vídeo."""
    input_path = Path(video_file)
    output_filename = input_path.stem + ".mp4"
    output_path = OUTPUT_DIR / output_filename
    OUTPUT_DIR.mkdir(exist_ok=True)

    probe = ffmpeg.probe(video_file)
    video_stream = next(
        (s for s in probe["streams"] if s["codec_type"] == "video"), None
    )

    if video_stream is None:
        raise ValueError("No se encontró ningún flujo de vídeo en el archivo")

    width = int(video_stream["width"])
    height = int(video_stream["height"])

    input_stream = ffmpeg.input(video_file)
    video = input_stream.video
    audio = input_stream.audio

    if width > 1280 or height > 720:
        video = video.filter("scale", 1280, -2)

    stream = ffmpeg.output(
        video, audio, str(output_path),
        vcodec="libx264", crf=23, preset="medium",
        acodec="aac", movflags="+faststart",
        **{"b:a": "128k"},
    )
    ffmpeg.run(ffmpeg.overwrite_output(stream), quiet=True)

    print_styled(
        message=f"✓ Vídeo optimizado guardado en: {output_path}\n",
        color="green"
    )

def main():
    """Función principal que maneja la ejecución del script."""
    if len(sys.argv) != 2:
        print_styled(
            message="Número de argumentos inválido\n",
            error_type="ValueError",
            color="red"
        )
        print_styled(
            message="📖 Uso: python main.py <video_file>",
            color="cyan"
        )
        print_styled(
            message="📝 Ejemplo: python main.py video.mp4",
            color="cyan"
        )
        sys.exit(1)

    video_file: str = sys.argv[1]
    optimize_video(video_file=video_file)

if __name__ == "__main__":
    main()
