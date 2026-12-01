import { useState, useEffect, useRef } from 'react';

export function useSpeechSynthesis() {
  const [speaking, setSpeaking] = useState(false);
  const utteranceRef = useRef(null);

  const speak = (text, lang = 'en-IN') => {
    if (!('speechSynthesis' in window)) return;
    const utter = new SpeechSynthesisUtterance(text);
    // Choose a voice that matches the language, fallback to default
    const voice = speechSynthesis.getVoices().find(v => v.lang.startsWith(lang)) || null;
    if (voice) utter.voice = voice;
    utter.lang = lang;
    utter.onstart = () => setSpeaking(true);
    utter.onend = () => setSpeaking(false);
    utter.onerror = () => setSpeaking(false);
    utteranceRef.current = utter;
    speechSynthesis.speak(utter);
  };

  const stop = () => {
    if (speechSynthesis.speaking) {
      speechSynthesis.cancel();
      setSpeaking(false);
    }
  };

  return { speaking, speak, stop };
}
