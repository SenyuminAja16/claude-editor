# Voice & Audio Tools for Bilingual (Bahasa Indonesia + English) Faceless Animated Shorts — Commercial Use, Local on RTX 3050 Ti 4 GB

Research date: 2026-11-06. Star counts are as fetched on this date. "NC" = non-commercial. The weights license is reported separately from the code license wherever the source allowed it. Target hardware: RTX 3050 Ti Laptop (4 GB VRAM), 14 GB RAM, 16 CPU threads, Linux.

## Q1. Which TTS / voice-cloning models are commercially usable, support Indonesian, and fit the hardware? Which actually sound natural in Bahasa Indonesia?

### Takeaway
Only a few open models have both a commercial-use weights license and real Indonesian support. **VoxCPM2** (OpenBMB, Apache-2.0 code+weights, Indonesian officially supported, strong published Indonesian WER/SIM, LoRA cloning from 5–10 min of audio) is the clear quality leader. Its catch is that it needs about 8 GB of VRAM, double the user's GPU. **grandhigh/Chatterbox-TTS-Indonesian** (Apache-2.0 fine-tune of MIT Chatterbox, 0.5B, zero-shot cloning) is the most practical 4 GB-class option. Its catches: no published quality metrics, a small training set, an upstream that is now retired, and an embedded watermark. **Piper id_ID-news_tts** is a CPU-only fallback with no cloning. Most other well-known models either lack Indonesian (Qwen3-TTS, CosyVoice 3, Chatterbox Multilingual, Kokoro, Dia, Zonos, MeloTTS, Orpheus) or ship NC weights (F5-TTS and all its Indonesian fine-tunes, OmniVoice, XTTS-v2, MMS-TTS, Spark-TTS, Fish Audio S2 Pro, IndexTTS, ChatTTS).

### Cited Findings

**Ranked shortlist (commercial use + Indonesian)**

1. **VoxCPM2 (OpenBMB)**
   - About 41.1k GitHub stars and 4.7k forks. "VoxCPM model weights and code are open-sourced under the Apache-2.0 license"; the highlights say it is free for commercial use — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
   - 2B parameters on a MiniCPM-4 backbone. It supports 30 languages, **including Indonesian** (also Malay, Thai, Vietnamese, Tagalog, Khmer, Lao, Burmese and others) — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
   - Indonesian benchmarks, all self-reported by the authors:
     - Minimax-MLS-test WER: VoxCPM2 1.084%, ElevenLabs 1.059%, Minimax 1.237%, FishAudio S2 1.460%.
     - Speaker similarity: VoxCPM2 80.0, FishAudio S2 76.3, Minimax 72.9, ElevenLabs 66.0.
     - Internal 30-language test (Gemini-transcribed): Indonesian WER 1.36% vs 1.68% for Fish S2-Pro.
     - Qwen3-TTS has no Indonesian result.

     — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
   - Requirements: about 8 GB VRAM; RTF about 0.30 on an RTX 4090 (PyTorch) and about 0.13 with Nano-vLLM; a llama.cpp-omni Q8_0 build runs at RTF about 1.76 on an Apple M4 Pro. Needs Python 3.10–3.12, PyTorch ≥2.5, CUDA ≥12 — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
   - Cloning modes:
     - Controllable cloning from a short reference clip.
     - "Ultimate cloning": reference audio plus its transcript, with the model continuing from the reference.
     - Voice Design: a voice built from a text description.
     - Full SFT and LoRA fine-tuning; "as little as 5–10 minutes" of audio can be enough.

     — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
   - Release history: VoxCPM-0.5B in September 2025, VoxCPM1.5 (0.6–0.8B) in December 2025, VoxCPM2 in April 2026 per the news section (its arXiv ID suggests June 2026). The README forbids impersonation and fraud, recommends labelling AI content, and notes that 1–3 attempts per line may be needed — [GitHub OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)

2. **grandhigh/Chatterbox-TTS-Indonesian (Hugging Face fine-tune)**
   - License: Apache-2.0. It is a fine-tune of ResembleAI/chatterbox, 0.5B parameters, F32 safetensors — [HF grandhigh/Chatterbox-TTS-Indonesian](https://huggingface.co/grandhigh/Chatterbox-TTS-Indonesian)
   - Training data: the "SuaraGabungan-ID" compilation of Espeak-ID-5K (MIT), FLEURS (CC BY 4.0) and ind_famal (Apache 2.0); the card shows about 8.03k items. **No WER/CER/MOS published.** Zero-shot cloning works through `audio_prompt_path`. Popularity: 395 downloads last month, 24 likes, 7 Spaces — [HF grandhigh/Chatterbox-TTS-Indonesian](https://huggingface.co/grandhigh/Chatterbox-TTS-Indonesian)
   - A community desktop app wraps it ("TTS Generate & Clone Bahasa Indonesia"). Its README says it is fully AI/vibe-coded — [GitHub Muzhaka/Chatterbox-TTS-Indonesian](https://github.com/Muzhaka/Chatterbox-TTS-Indonesian)
   - Upstream Chatterbox:
     - About 27.6k stars, MIT.
     - "As of August 2026, Chatterbox is retired research and is no longer maintained."
     - Every output carries Resemble's **Perth watermark**, which is imperceptible and survives MP3 compression.
     - Models: Turbo 350M (English), Nano 110M (English, about 3x realtime on 8 CPU cores), Multilingual V3 500M.

     — [GitHub resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox)

3. **Piper `id_ID-news_tts-medium`**
   - An official Indonesian Piper voice exists: a 63 MB ONNX file in rhasspy/piper-voices, a repo tagged MIT. The per-voice MODEL_CARD (dataset/license) contents were not readable — [HF rhasspy/piper-voices id_ID](https://huggingface.co/rhasspy/piper-voices/tree/main/id/id_ID/news_tts/medium); a sample is linked in [piper-voices discussion #40](https://huggingface.co/rhasspy/piper-voices/discussions/40)
   - Licensing is murky. The Piper engine is now GPL-3.0 (the original repo was MIT). Voice licenses vary per voice, and one roundup calls commercial use "unclear; described as for personal use and research." Piper has no voice cloning — [Yaps, Best Local TTS Models 2026 (Oct 10, 2026)](https://www.yaps.ai/blog/best-local-tts-models)

**Commercial license but NO Indonesian (fine for English tracks only)**
- **Qwen3-TTS:** Apache-2.0 per NVIDIA's packaging of the upstream repos — [NVIDIA Qwen3 TTS model card](https://docs.nvidia.com/ace-for-games/qwen-tts/1.0/nvigi-qwen3-model-card.html). Its 10 languages are zh, en, ja, ko, de, fr, ru, pt, es, it; the Base models do 3-second cloning — [Yaps](https://www.yaps.ai/blog/best-local-tts-models); [DEV guide](https://dev.to/gary_yan_86eb77d35e0070f5/qwen3-tts-complete-guide-to-open-source-text-to-speech-model-9oe). VRAM figures from third parties conflict: about 4 GB for 0.6B, and 4–16 GB for 1.7B — [Clore guide](https://docs.clore.ai/guides/audio-and-voice/qwen3-tts); [insiderllm](https://insiderllm.com/guides/crane-qwen3-tts-local-voice-cloning/)
- **Chatterbox Multilingual V3:** MIT. Its 23 languages include **Malay but not Indonesian** — [GitHub resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox); [Resemble model page](https://resemble.ai/learn/models/chatterbox-multilingual)
- **CosyVoice 3:** code Apache-2.0. It covers 9 languages (zh, en, ja, ko, de, es, fr, it, ru per third parties) plus 18 Chinese dialects; no source confirms Indonesian — [CosyVoice 3 paper](https://arxiv.org/html/2505.17589v2); [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
- **Kokoro-82M (Apache-2.0, no cloning)**, **Dia/Dia2 (Apache-2.0, English, about 4.4 GB bf16)**, **Zonos v0.1 (Apache-2.0, 5 languages, ≥6 GB)**, **Sesame CSM-1B (Apache-2.0)**, **NeuTTS Air (Apache-2.0, 3-second cloning)**, **MeloTTS (MIT; 5 English accents plus 5 languages, no Indonesian)**, **Orpheus (Apache-2.0 card, Llama base terms apply; English plus a multilingual preview)**, **Supertonic 3 (OpenRAIL-M, 31 languages, no cloning in the open release)**, **Pocket TTS (CC BY 4.0, 6 languages)** — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)

**NON-COMMERCIAL weights or license (do NOT use for monetized content)**
- **F5-TTS:** code MIT, **weights CC BY-NC** — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
- **F5-TTS Indonesian fine-tunes**:
  - **Eempostor/F5-TTS-IND-FINETUNE (V1/V2):** about 43 h of Indonesian news data; CC-BY-NC inherited from Emilia; the author reports weak speaker/emotion matching and hallucination on long inputs — [HF Eempostor](https://huggingface.co/Eempostor/F5-TTS-IND-FINETUNE)
  - **fdrm/masbro-tts-f5:** 131.79 h of YouTube audio; **CC BY-NC 4.0** — [HF fdrm/masbro-tts-f5](https://huggingface.co/fdrm/masbro-tts-f5)
  - **dev-rexpro/masbro-f5-tts:** 152.79 h — [HF dev-rexpro](https://huggingface.co/dev-rexpro/masbro-f5-tts)
- **OmniVoice (k2-fsa):** code Apache-2.0, but "The pre-trained model is licensed under the CC-BY-NC due to constraints from its training data (e.g., Emilia)". It is 0.6B, covers 600+ languages, does zero-shot cloning, and had about 3.3M downloads last month — [HF k2-fsa/OmniVoice](https://huggingface.co/k2-fsa/OmniVoice). The DEV article calling it "Apache 2.0" is misleading about the weights — [DEV](https://dev.to/_46ea277e677b888e0cd13/omnivoice-open-source-tts-with-600-languages-and-zero-shot-voice-cloning-1mpn)
- **XTTS-v2:** weights under the Coqui Public Model License (non-commercial); code MPL-2.0. Coqui shut down in January 2024, so no commercial license can be bought any more ("there is no one to sell a commercial license anymore") — [coqui-ai/TTS discussion #4304](https://github.com/coqui-ai/TTS/discussions/4304); [idiap/coqui-ai-TTS #216](https://github.com/idiap/coqui-ai-TTS/discussions/216). It supports 17 languages, which per the XTTS paper do not include Indonesian — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
- **Meta MMS-TTS Indonesian (facebook/mms-tts-ind):** "licensed as **CC-BY-NC 4.0**". It is a 36.3M-parameter VITS model — [HF facebook/mms-tts-ind](https://huggingface.co/facebook/mms-tts-ind)
- **Spark-TTS (CC BY-NC-SA, zh/en)**, **ChatTTS (CC BY-NC 4.0)**, **Fish Audio S2 Pro (Fish Audio Research License; commercial only with a separate license; 80+ languages)**, **IndexTTS-2.5 (bilibili Model Use License Agreement; contact bilibili for commercial use; 5 languages)** — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
- **drat/TTS-Indonesia-Gratis** (Indonesian/Javanese/Sundanese VITS, 2022): not for commercial use per its listing — [GitHub drat/TTS-Indonesia-Gratis](https://github.com/drat/TTS-Indonesia-Gratis)

**Indonesian quality evidence**
- An academic Indonesian VALL-E-based cloning system scored MOS 3.34, rising to 3.95 after VoiceFixer speech enhancement. This suggests post-enhancement materially improves perceived naturalness in Indonesian — [ResearchGate paper](https://www.researchgate.net/publication/387206356_Indonesian_Voice_Cloning_Text-to-Speech_System_with_Vall-E_Based_Model_and_Speech_Enhancement)
- LEMAS-TTS reports particularly large gains in low-resource languages such as Indonesian relative to OpenAudio-S1-mini, implying S1-mini is weak in Indonesian — [emergentmind LEMAS-TTS summary](https://www.emergentmind.com/topics/lemas-tts)

### Inferences
- **Best quality path is VoxCPM2, but 4 GB VRAM is the blocker.** 2B parameters in bf16 is about 4+ GB of weights alone, so it will not fit fully on a 4 GB card. Realistic options:
  - Run on CPU (14 GB RAM; it will be slow, but offline batch narration for 30–60 s shorts may be tolerable).
  - Try a quantized llama.cpp-omni build (Q8/Q4).
  - Rent a GPU briefly for a LoRA fine-tune on the user's own voice (5–10 min of recordings), then run inference on CPU or quantized.
  - Must be benchmarked locally before committing.
- **Chatterbox-TTS-Indonesian is the most plausible on-GPU local option** (a 0.5B model should fit in 4 GB, and the base Chatterbox Nano runs on CPU). Three caveats:
  - Its training mix includes "Espeak-ID-5K", likely espeak-synthesized audio, which risks robotic prosody.
  - It has no metrics.
  - Every output carries the Perth watermark, which is not a license problem but means the audio is detectably AI. That is fine as long as AI narration is disclosed, which YouTube requires for realistic synthetic content anyway.
- **Malay is not Indonesian.** Chatterbox Multilingual's Malay mode may sound "close" but will carry Malaysian pronunciation and lexicon, so it is not recommended for Indonesian audiences.
- **Cloning the user's own voice is the cleanest legal position:** they own the voice, and Apache/MIT weights allow commercial output. Ranking for own-voice cloning in Indonesian:
  1. VoxCPM2 LoRA
  2. VoxCPM2 "ultimate cloning" zero-shot
  3. Chatterbox-ID zero-shot
- **For English narration**, VoxCPM2, Qwen3-TTS (Apache, 3-second clone) and Chatterbox Turbo/Original (MIT) are all commercially fine. Qwen3-TTS 0.6B is the most likely to fit 4 GB.
- **An honest alternative:** record the narration yourself in Indonesian and clean it (see Q4). With 4 GB VRAM, this may beat any TTS for naturalness.

### Gaps
- No independent listening tests or MOS for Indonesian on VoxCPM2 or Chatterbox-ID; all VoxCPM2 numbers are self-reported. No Indonesian entries were found on TTS Arena or the Artificial Analysis arena (not checked in depth).
- Actual VRAM use of VoxCPM2 quantized (GGUF) or with CPU offload, and CPU RTF on a 16-thread laptop, are not documented.
- Whether VoxCPM1.5 or 0.5B (which fit 4 GB) support Indonesian was not verified. The 30-language list is stated for VoxCPM2.
- Not verified this session (from prior knowledge only; must check before use):
  - OpenVoice v2 (believed MIT; tone-color converter could re-voice Piper/Edge Indonesian output into the user's timbre).
  - GPT-SoVITS (believed MIT code; zh/en/ja/ko/yue; trainable).
  - Higgs Audio v2 (Boson community license, Llama-derived, with a user-count threshold).
  - VibeVoice (MIT code; Microsoft restricted it to research and pulled parts of the repo).
  - StyleTTS2 (MIT code; LibriTTS weights require disclosure).
  - CosyVoice 3 weights license.
  - Fish Speech/OpenAudio S1-mini (believed CC-BY-NC-SA).
  - RVC voice conversion as an own-voice layer.
- Dataset and license of the Piper id_ID news_tts voice (the MODEL_CARD content was not readable).

## Q2. Forced alignment / word-level timestamps for Indonesian and English

### Takeaway
WhisperX has a built-in default Indonesian alignment model (`cahya/wav2vec2-large-xlsr-indonesian`), so word timestamps for Indonesian work out of the box. Since the script text is known in advance, the user can also align the TTS output against the exact script. Avoid MMS-based aligners (including `ctc-forced-aligner`'s default MMS model) for commercial work, because the MMS weights are CC-BY-NC. The existing faster-whisper word timestamps remain a valid fallback.

### Cited Findings
- WhisperX `DEFAULT_ALIGN_MODELS_HF` includes `"id": "cahya/wav2vec2-large-xlsr-indonesian"`. There is no Malay ("ms") entry, and `load_align_model("ms")` raises a ValueError without an explicit model_name. English uses torchaudio `WAV2VEC2_ASR_BASE_960H` — [whisperX alignment.py](https://raw.githubusercontent.com/m-bain/whisperX/main/whisperx/alignment.py)
- WhisperX alignment uses a character-based wav2vec 2.0 CTC model — [arXiv 2406.19363](https://arxiv.org/pdf/2406.19363)
- The MMS-FA multilingual forced aligner (1000+ languages via uroman romanization) is **CC-BY-NC-4.0** — [HF chordai/mms-fa-aligner-coreml](https://huggingface.co/chordai/mms-fa-aligner-coreml). CTC forced alignment with MMS returns word-level timestamps from a known transcript — [Replicate ctc-forced-aligner](https://replicate.com/omega19t/ctc-forced-aligner/readme)
- An Indonesian-capable MMS lyrics aligner fine-tune is "Personal, non-commercial use only" — [HF echora MMS aligner](https://huggingface.co/hcX02/echora-mms-300m-multilingual-lyrics-forced-aligner)
- Research shows Whisper has an internal word aligner usable for word timing — [arXiv 2509.09987](https://arxiv.org/pdf/2509.09987)

### Inferences
- **Recommended pipeline:** generate TTS, then run WhisperX (faster-whisper backend) with `language="id"`, which auto-loads the cahya wav2vec2 aligner. For script-exact captions, feed the known script segments to `whisperx.align()` rather than ASR text, so captions never contain transcription errors. The aligner model is 300M-class wav2vec2 and should run on 4 GB VRAM or on CPU.
- The output of an NC aligner (timestamps) arguably isn't redistributing the model, but the conservative choice for a monetized channel is WhisperX plus cahya, or faster-whisper alone.

### Gaps
- License of `cahya/wav2vec2-large-xlsr-indonesian` was not fetched (needs checking on HF; likely Apache-2.0 but unverified).
- Not verified this session: stable-ts (believed MIT; can align known text using Whisper weights, which are MIT), Montreal Forced Aligner (MIT; no confirmed pretrained Indonesian acoustic model), and the ctc-forced-aligner GitHub repo's own code license and default model. No Indonesian alignment accuracy benchmarks were found.

## Q3. Background music and SFX: generation models and libraries with clear commercial licenses

### Takeaway
**ACE-Step 1.5** is the standout local music generator. Its code and model card are MIT, the card explicitly says "You can strictly use the generated music for commercial purposes," it runs on under 4 GB of VRAM (≤6 GB tier with INT8 plus CPU offload), and it has 14.4k stars. MusicGen weights and AudioLDM2-large are NC. Stable Audio Open uses Stability's Community License, which allows commercial use only below a revenue threshold. For libraries:
- **Pixabay Music:** commercial and monetized YouTube use is allowed, but some tracks are registered in Content ID, so keep the license certificate.
- **BBC Sound Effects:** non-commercial only, so avoid it.
- **Sonniss GDC bundles:** royalty-free for commercial use, but not for AI training.

### Cited Findings
**ACE-Step 1.5**
- 14.4k stars, MIT code. VRAM tiers:
  - ≤6 GB: 2B turbo DiT with LM disabled, INT8 and full CPU offload.
  - 6–8 GB: adds the 0.6B LM.
  - XL (4B, released 2026-04-02) needs ≥12 GB with offload.
- It supports CUDA/MPS/ROCm/XPU/CPU, 50+ lyric languages, Vocal2BGM, stem separation and LoRA. The authors warn of "unintentional copyright infringement due to stylistic similarity" and encourage disclosing AI involvement.

— [GitHub ace-step/ACE-Step-1.5](https://github.com/ace-step/ACE-Step-1.5)
- HF model card: License MIT. Training data is "Professionally licensed music tracks", public domain/royalty-free music, and synthetic MIDI-to-audio. "You can strictly use the generated music for commercial purposes." "Runs locally with less than 4GB of VRAM." — [HF ACE-Step/Ace-Step1.5](https://huggingface.co/ACE-Step/Ace-Step1.5)
- Conflicting claim: one blog says the XL weights are under a StepFun proprietary license — [la-studio blog](https://la-studio.cc/en/blog/ace-step-free-ai-music-generation); StepFun's own post says ACE-Step 1.5 XL is "MIT license, commercial-safe training data" — [StepFun on X](https://x.com/StepFun_ai/status/2041918654439141652)

**Other generators**
- **Stable Audio Open 1.0:** Stability AI Community License; for commercial use, "please refer to stability.ai/license". It was trained only on CC audio: 486,492 recordings (7,300 h) from Freesound and FMA under CC0, CC-BY or CC-Sampling+ — [HF stabilityai/stable-audio-open-1.0](https://huggingface.co/stabilityai/stable-audio-open-1.0); [arXiv 2407.14358](https://ar5iv.labs.arxiv.org/html/2407.14358). A third party says commercial use is allowed only below a revenue threshold — [Spheron guide](https://www.spheron.network/blog/deploy-open-source-ai-music-generation-gpu-cloud-2026/)
- **MusicGen:** code MIT, **weights CC-BY-NC 4.0**. **AudioLDM2-large:** **CC BY-NC-SA 4.0**. Both are third-party claims — [aifilms foley guide](https://studio.aifilms.ai/blog/audioldm2-stable-audio-open-musicgen-local-foley-sound-design)
- **YuE:** one guide says Apache-2.0; another article says YuE2 weights are non-commercial. Unresolved — [Spheron guide](https://www.spheron.network/blog/deploy-open-source-ai-music-generation-gpu-cloud-2026/)

**Libraries**
- **Pixabay:** the license permits commercial use including monetized YouTube, with no attribution and no royalty (third-party restatements). Pixabay's FAQ says some contributors register tracks with Content ID, so claims can happen. They are cleared by disputing with the Pixabay License Certificate. Standalone redistribution is not allowed — [Pixabay FAQ](https://pixabay.com/service/faq/); [Pixabay blog: clearing Content ID claims](https://pixabay.com/blog/posts/how-to-clear-a-youtube-content-id-claim-with-a-pix-190/); [Wave Video Marketing](https://thewavevideomarketing.com/blog/pixabay-content-license-music-youtube-monetization)
- **BBC Sound Effects:** free downloads are for non-commercial (personal, educational, research) use. Monetized or ad-funded use requires a per-track license via Pro Sound Effects. The license also reportedly says "no uploading to social media sites" — [diyphotography](https://www.diyphotography.net/the-bbc-sound-effects-archive-is-now-free-to-download-with-over-33000-files/); [cdm.link](https://cdm.link/bbc-gives-away-16k-wav-sound-effects-disallows-using/); [haolingsheng guide](https://haolingsheng.com/music-production/bbc-sound-effects-library-guide.html)
- **Sonniss GDC bundles (a 2026 bundle exists):** royalty-free for commercial use, no attribution. The recent license prohibits using them to train AI models, and you may not claim them as your own — [cinevva guide](https://app.cinevva.com/guides/free-sound-effects-music); [Bedroom Producers Blog GDC 2026](https://bedroomproducersblog.com/2026/03/16/sonniss-gdc-2026-bundle/)

### Inferences
- **ACE-Step 1.5** (2B turbo, INT8, CPU offload) is the best fit for generating ambient, instrumental, nasheed-free background beds locally on 4 GB. Instrumental-only prompts avoid vocal-likeness issues. For an Islamic-style channel that may avoid instruments, generated ambient pads or drones are still possible but must be tested.
- **Stable Audio Open** is attractive for SFX (it was trained on Freesound CC data), but the revenue-threshold license means a small monetized channel is likely fine. Re-check the threshold if the channel grows.
- **Stick with CC0 Freesound/Openverse plus Sonniss plus Pixabay**, and avoid BBC and NC models (MusicGen, AudioLDM2).

### Gaps
- Not verified this session:
  - DiffRhythm license (believed Apache-2.0 code, but weights terms unverified).
  - TangoFlux license (believed to be the Stability AI Community License, since it is built on Stable Audio Open; unverified).
  - Stable Audio Open's exact revenue threshold (commonly cited as USD 1M annual revenue; not confirmed from stability.ai/license).
  - YouTube Audio Library terms.
  - Free Music Archive CC0 filtering.
  - Incompetech (Kevin MacLeod, CC BY 4.0 with attribution; standard knowledge, but not fetched).
  - Kenney audio (CC0; not fetched).
- Official Sonniss and BBC license texts were not fetched directly (only secondary sources were used).

## Q4. Audio post-production tools (normalization, effects, denoising own-voice recordings, stem separation)

### Takeaway
No primary sources were fetched for the post tools this session. The existing ffmpeg loudnorm at -14 LUFS remains the backbone. For cleaning the user's own voice recordings, DeepFilterNet and RNNoise are the standard open options. Speech enhancement measurably raised Indonesian TTS naturalness in one study (MOS 3.34 to 3.95 with VoiceFixer).

### Cited Findings
- Speech enhancement (VoiceFixer) improved an Indonesian voice-cloning TTS from MOS 3.34 to 3.95 — [ResearchGate paper](https://www.researchgate.net/publication/387206356_Indonesian_Voice_Cloning_Text-to-Speech_System_with_Vall-E_Based_Model_and_Speech_Enhancement)
- ACE-Step 1.5 includes built-in track/stem separation, an alternative to demucs for music stems — [GitHub ace-step/ACE-Step-1.5](https://github.com/ace-step/ACE-Step-1.5)

### Inferences
- **Suggested chain for the user's own voice:**
  1. DeepFilterNet (denoise)
  2. pedalboard (high-pass, compressor, de-esser via EQ, light reverb for storytelling)
  3. ffmpeg-normalize (two-pass EBU R128 to -14 LUFS integrated, -1 dBTP)
  4. ffmpeg sidechaincompress to duck music under narration
- Clean, denoised own-voice recordings also make better LoRA training data for VoxCPM2 cloning.

### Gaps
- None of these licenses were verified with sources this session (prior knowledge only):
  - DeepFilterNet: believed MIT/Apache-2.0 dual-licensed; runs on CPU in real time.
  - RNNoise: BSD-3.
  - Spotify pedalboard: GPL-3.0, which matters only if redistributing software, not for audio output.
  - demucs: MIT; Meta archived the repo in 2025, so community forks are needed.
  - ffmpeg-normalize: MIT.
  - VoiceFixer: MIT.

  The report writer should flag these as unverified, or the coordinator should verify them.
