import whisper

_model = None

def speech_to_text(audio_path: str) -> str:
    global _model
    if _model is None:
        _model = whisper.load_model("base")
    
    # fp16=False is the fix for the CPU warning you saw
    result = _model.transcribe(audio_path, fp16=False)
    return result["text"]