import React from 'react';

interface Props {
  summary: string;
}

export const SummaryView: React.FC<Props> = ({ summary }) => (
  <section style={{ background: 'white', padding: '1.5rem', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.05)' }}>
    <h2>Zusammenfassung</h2>
    <p style={{ lineHeight: '1.6' }}>{summary}</p>
  </section>
);