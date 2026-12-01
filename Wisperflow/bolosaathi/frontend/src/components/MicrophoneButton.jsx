import React, { useEffect, useState } from 'react';
import { useSpeechRecognition } from '../hooks/useSpeechRecognition';

export default function MicrophoneButton({ language, onResult, listening, setListening, disabled }) {
  const { transcript, listening: recognizerListening, start, stop, error } = useSpeechRecognition(language);

  // Sync external listening state with hook
  useEffect(() => {
    if (listening && !recognizerListening) start();
    if (!listening && recognizerListening) stop();
  }, [listening, recognizerListening, start, stop]);

  const handleClick = () => {
    if (disabled) return;
    // Toggle listening
    setListening(!listening);
  };

  // When recognition ends with a result, send it up
  useEffect(() => {
    if (transcript && !listening) {
      // Trim and send
      const cleaned = transcript.trim();
      if (cleaned) onResult(cleaned);
    }
  }, [transcript, listening, onResult]);

  return (
    <button
      onClick={handleClick}
      disabled={disabled}
      className={`mt-4 mx-auto flex items-center justify-center w-20 h-20 rounded-full ${listening ? 'bg-red-500' : 'bg-green-500'} hover:opacity-90 transition`}
    >
      {listening ? '🔴' : '🎤'}
    </button>
  );
}
