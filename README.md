# TinyASR Web

On-device multilingual speech recognition in the browser powered by [tinyasr](https://github.com/dkaraush/tinyasr) (quantized INT4 Zipformer + Silero VAD + `tinylid` language identification, running in multi-threaded WebAssembly).

- **100% private**: No audio leaves your device.
- **Auto-detect + 75+ languages**: Searchable language picker with every language (including Urdu, English, Arabic, Spanish, French, etc.) listed individually.
- **Live mic & file transcription**: Record from your microphone or drop audio/video files for timestamped transcription.
- **Works everywhere**: iPhone Safari, Android Chrome, macOS, and Windows.

## Local Development

```bash
python3 serve.py 8765
# Open http://localhost:8765
```
