import stable_whisper

model = stable_whisper.load_model('large-v2')
result = model.transcribe(
    'lifetimemm.mp3',
    language='en',
    only_voice_freq=True
)

result.to_srt_vtt('song.srt', segment_level=False, word_level=True)