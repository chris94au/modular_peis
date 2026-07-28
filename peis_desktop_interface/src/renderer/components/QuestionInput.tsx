import React, { useState } from 'react';

interface Props {
  onSearch: (question: string) => void;
  isLoading: boolean;
}

export const QuestionInput: React.FC<Props> = ({ onSearch, isLoading }) => {
  const [question, setQuestion] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (question.trim()) {
      onSearch(question);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ display: 'flex', gap: '0.5rem' }}>
      <input
        type="text"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Stelle deine Frage..."
        disabled={isLoading}
        style={{
          flex: 1,
          padding: '0.75rem 1rem',
          fontSize: '1rem',
          borderRadius: '4px',
          border: '1px solid #ccc',
        }}
      />
      <button
        type="submit"
        disabled={isLoading}
        style={{
          padding: '0.75rem 1.5rem',
          fontSize: '1rem',
          backgroundColor: '#007bff',
          color: 'white',
          border: 'none',
          borderRadius: '4px',
          cursor: isLoading ? 'not-allowed' : 'pointer',
        }}
      >
        {isLoading ? 'Analysiere...' : 'Fragen'}
      </button>
    </form>
  );
};