import ffmpeg
import tempfile
import os
import logging


def create_video(image_data: bytes, audio_data: bytes) -> bytes | None:
    temp_dir = "D:/parse_tags_temp"
    image_path = None
    audio_path = None
    output_path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg", dir=temp_dir) as image_file:
            image_file.write(image_data)
            image_path = image_file.name
            print(f"Image file created at: {image_path}")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav", dir=temp_dir) as audio_file:
            audio_file.write(audio_data)
            audio_path = audio_file.name
            print(f"Audio file created at: {audio_path}")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4", dir=temp_dir) as output_file:
            output_path = output_file.name

        image_input = ffmpeg.input(image_path, loop=1, framerate=30)
        audio_input = ffmpeg.input(audio_path)

        (
            ffmpeg
            .output(
                image_input,
                audio_input,
                output_path,
                vcodec="libx264",
                acodec="aac",
                pix_fmt="yuv420p",
                vf=(
                    "scale=1920:1080:force_original_aspect_ratio=decrease,"
                    "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black"
                ),
                shortest=None,
                format="mp4"
            )
            .overwrite_output()
            .run(capture_stdout=True, capture_stderr=True)
        )
        
        with open(output_path, "rb") as f:
            return f.read()

    except ffmpeg.Error as e:
        error_msg = e.stderr.decode("utf-8", errors="replace") if e.stderr else str(e)
        logging.error(f"Error creating video: {error_msg}")
        return None

    except Exception as e:
        logging.error(f"Unexpected error creating video: {e}")
        return None

    finally:
        for path in (image_path, audio_path, output_path):
            if path and os.path.exists(path):
                os.remove(path)