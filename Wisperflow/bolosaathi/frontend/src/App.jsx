import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import LanguageSelector from './components/LanguageSelector';
import MicrophoneButton from './components/MicrophoneButton';
import ChatWindow from './components/ChatWindow';
import SuggestionChips from './components/SuggestionChips';
import VoiceStatus from './components/VoiceStatus';
import { postChat } from './services/api';

export default function App() {
  const [language, setLanguage] = useState('en'); // en, hi, or hi-en (hinglish fallback)
  const [messages, setMessages] = useState([]);
  const [listening, setListening] = useState(false);
  const [processing, setProcessing] = useState(false);
  const [conversationId] = useState('demo-session-01');

  const addMessage = (sender, text) => {
    setMessages((prev) => [...prev, { sender, text }]);
  };

  const handleSend = async (text) => {
    if (!text.trim()) return;
    addMessage('user', text);
    setProcessing(true);
    try {
      const resp = await postChat({
        message: text,
        language,
        conversation_id: conversationId,
        context_scheme_id: null,
      });
      addMessage('assistant', resp.reply);
    } catch (e) {
      addMessage('assistant', 'Error contacting server.');
    } finally {
      setProcessing(false);
    }
  };

  // Suggested questions handling
  const suggestions = [
    'Which government schemes are available for farmers?',
    'Tell me about crop insurance.',
    'What documents are required?',
    'How can I apply for agricultural assistance?',
  ];

  return (
    <div className="flex flex-col h-screen bg-gray-50">
      <Header />
      <main className="flex-1 overflow-y-auto p-4">
        <div className="flex justify-between items-center mb-4">
          <LanguageSelector language={language} setLanguage={setLanguage} />
          <VoiceStatus listening={listening} processing={processing} />
        </div>
        <ChatWindow messages={messages} />
        <SuggestionChips suggestions={suggestions} onSelect={handleSend} />
        <MicrophoneButton
          language={language}
          onResult={handleSend}
          listening={listening}
          setListening={setListening}
          disabled={processing}
        />
      </main>
    </div>
  );
}
