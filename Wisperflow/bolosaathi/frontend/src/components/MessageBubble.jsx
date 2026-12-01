import React from 'react';

export default function MessageBubble({ sender, text }) {
  const isUser = sender === 'user';
  const bg = isUser ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-800';
  const align = isUser ? 'self-end' : 'self-start';
  return (
    <div className={`max-w-xs ${align} my-1`}>
      <div className={`rounded-lg p-2 ${bg}`}>{text}</div>
    </div>
  );
}
