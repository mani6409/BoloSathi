import React from 'react';
import MessageBubble from './MessageBubble';

export default function ChatWindow({ messages }) {
  return (
    <div className="flex flex-col space-y-2 mb-4 max-h-96 overflow-y-auto p-2 bg-white rounded shadow">
      {messages.map((msg, idx) => (
        <MessageBubble key={idx} sender={msg.sender} text={msg.text} />
      ))}
    </div>
  );
}
