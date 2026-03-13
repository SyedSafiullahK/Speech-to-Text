from faster_whisper import WhisperModel

model = WhisperModel("base", device="cpu")

def transcribe_audio(audio_path):

    segments, info = model.transcribe(audio_path)

    transcript = ""

    for segment in segments:
        transcript += segment.text + " "

    return transcript.strip()


def transcribe_with_timestamps(audio_path):

    segments, info = model.transcribe(audio_path)

    results = []

    for segment in segments:
        results.append({
            "start": segment.start,
            "end": segment.end,
            "text": segment.text
        })

    return results
