# Audio Transcription Service

## Overview

This project implements a simple audio transcription service that accepts an audio file, converts spoken language into text, and returns the transcript with timestamps for each spoken segment. The goal of the project is to demonstrate a basic speech-to-text pipeline using Python and a modern speech recognition model.

The implementation focuses on three core components:

1. Accepting audio uploads
2. Transcribing speech from audio files
3. Returning timestamped transcription segments

---

# Design Decisions

## 1. API-Based Audio Upload

The system uses an API endpoint to accept audio files from clients. This approach allows the transcription service to be accessed by different applications such as web apps, mobile apps, or other backend services.

When a file is uploaded, it is saved on the server with a unique identifier. Assigning a unique ID prevents filename conflicts and allows the system to track individual transcription requests.

This design separates **file ingestion** from **audio processing**, which keeps the API simple and flexible.

---

## 2. Dedicated Transcription Module

The transcription logic is implemented in a separate module instead of embedding it directly in the API layer. This separation improves code organization and maintainability.

The transcription module is responsible for:

- loading the speech recognition model
- processing the audio file
- generating the transcript

This modular structure makes it easier to update or replace the transcription model in the future without changing the API implementation.

---

## 3. Using a Whisper-Based Speech Recognition Model

The project uses a Whisper-based speech recognition model for transcription. This model was selected because it provides:

- strong speech recognition accuracy
- built-in timestamp support
- support for multiple languages
- easy integration with Python

Using a pre-trained model avoids the need for training custom speech recognition models while still producing high-quality transcripts.

---

## 4. Segment-Level Transcription with Timestamps

Instead of returning a single block of text, the system returns transcription results in **segments with timestamps**. Each segment contains:

- start time
- end time
- spoken text

Example structure:
[
{ "start": 0.0, "end": 2.4, "text": "Hello everyone" },
{ "start": 2.4, "end": 5.1, "text": "Welcome to the meeting" }
]


Segment-level timestamps make the transcript easier to use in applications such as:

- subtitles
- audio navigation
- video captioning
- searchable transcripts

---

## Conclusion

This project demonstrates a basic yet functional transcription pipeline consisting of an upload API, a transcription module, and timestamped output generation. The design emphasizes modularity and simplicity while leveraging modern speech recognition models to produce structured transcripts.
