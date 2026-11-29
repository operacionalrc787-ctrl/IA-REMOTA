---
name: local-audio-transcription
description: Transcrever e alinhar áudio/vídeo no próprio computador sem enviar mídia a serviços externos.
---

# Transcrição 100% local

Use Whisper, whisper.cpp, faster-whisper, Vosk, sherpa-onnx ou outra opção licenciada que funcione no hardware disponível.

1. Confirme idioma, diarização, timestamps e saída desejada (TXT, SRT, VTT, JSON).
2. Escolha modelo e aceleração conforme CPU/GPU e memória. Baixe pesos apenas para uso local; depois da instalação, processe sem chamadas remotas.
3. Mantenha áudio, vídeo e transcrições no disco local. Não use APIs de nuvem, envio de mídia ou upload de URLs sem pedido específico.
4. Preserve timestamps e ordem dos falantes. Sinalize trechos incertos em vez de inventar palavras; ofereça revisão do texto antes de usá-lo como legenda final.
5. Diferencie a licença do código da licença dos pesos e confira os idiomas e condições de uso de cada modelo.

## Entrega

Informe modelo, idioma, formato, arquivos gerados e limites observados. Não declare transcrição perfeita sem revisão humana.
