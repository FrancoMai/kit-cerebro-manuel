# Propuesta: audio largo con Gemini, no Whisper local
- Senal: vas a transcribir un audio o video largo (mentoria, llamada).
- Causa raiz: se arranco por Whisper local, que fallo (PyAV metadata_errors); Gemini flash hizo 52 min en ~3 min.
- Accion: UPDATE de la linea de INDEX que ya trata transcripcion/Whisper (grep "Whisper" = 2 matches), sumando:
  "Audio largo: Gemini flash primero (rotar claves si 429); Whisper local solo de respaldo."
- Parche: skill /transcribir, paso de audio/video: poner Gemini flash como via 1 y Whisper local como via 2.
- Checklist: 2026-11-23 | skill transcribir | Audio largo: transcribir con Gemini flash primero; Whisper local solo si Gemini no responde.
