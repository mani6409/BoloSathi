import { useState, useEffect, useRef } from 'react';

export function useSpeechRecognition(lang = 'en-IN') {
  const [transcript, setTranscript] = useState('');
  const [listening, setListening] = useState(false);
  const [error, setError] = useState(null);
  const recognitionRef = useRef(null);

  useEffect(() => {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
      setError('Speech recognition not supported in this browser');
      return;
    }
    const recognizer = new SpeechRecognition();
    recognizer.continuous = false;
    recognizer.interimResults = false;
    recognizer.lang = lang;
    recognizer.onresult = (event) => {
      const result = event.results[0][0].transcript;
      setTranscript(result);
    };
    recognizer.onerror = (e) => {
      setError(e.error);
    };
    recognizer.onend = () => {
      setListening(false);
    };
    recognitionRef.current = recognizer;
    return () => {
      recognizer.abort();
    };
  }, [lang]);

  const start = () => {
    if (recognitionRef.current && !listening) {
      setTranscript('');
      setError(null);
      recognitionRef.current.start();
      setListening(true);
    }
  };

  const stop = () => {
    if (recognitionRef.current && listening) {
      recognitionRef.current.stop();
    }
  };

  return { transcript, listening, error, start, stop };
}
