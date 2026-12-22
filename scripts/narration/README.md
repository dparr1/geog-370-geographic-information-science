# Synthetic narration for V370-009 to V370-054

V370-001 to V370-008 carry Dr. Parr's own narration. The other 46 videos had
music only, so they were given a computer-generated voice (Kokoro TTS, voice
`af_heart`, Apache 2.0) reading each video's transcript, timed to the captions
burned into the video, with the music ducked under the voice.

The scripts are kept as run, with a scratch folder at `/tmp/nar/`:

1. `transcripts.py` pulls each video's transcript from the chapter `.qmd` files.
2. `captions.py V370-NNN.mp4 segNNN.json` finds when each burned-in caption
   appears and OCRs it (tesseract), so sentences can be timed to the captions.
3. `narrate.py V370-NNN <duration>` aligns transcript words to the caption
   timings and synthesizes one sentence at a time with Kokoro
   (`kokoro-onnx`; model files from the kokoro-onnx GitHub release
   `model-files-v1.0`). `speak()` fixes acronym pronunciations (EPSG, UTM, IDW...).
4. `mix.sh in.mp4 voice.wav out.mp4` normalizes the voice to -16 LUFS, ducks
   the original music/effects about 14 dB under it (sidechain compressor), and
   copies the video stream unchanged.

`run_one.sh NNN` runs steps 3 and 4 for one video. Run these on the original
music-only videos (git history before the narration commit), not on the
narrated ones.
