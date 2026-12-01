import React from 'react';

export default function LanguageSelector({ language, setLanguage }) {
  const options = [
    { value: 'en', label: 'English' },
    { value: 'hi', label: 'Hindi' },
    { value: 'hi-en', label: 'Hinglish' },
  ];
  return (
    <select
      value={language}
      onChange={(e) => setLanguage(e.target.value)}
      className="border rounded p-1 bg-white"
    >
      {options.map((opt) => (
        <option key={opt.value} value={opt.value}>
          {opt.label}
        </option>
      ))}
    </select>
  );
}
