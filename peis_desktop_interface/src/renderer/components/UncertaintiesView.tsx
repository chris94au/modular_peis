import React from 'react';

interface Props {
  uncertainties: string[];
}

export const UncertaintiesView: React.FC<Props> = ({ uncertainties }) => (
  <section style={{ background: 'white', padding: '1.5rem', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.05)' }}>
    <h2>Unsicherheiten</h2>
    {uncertainties.length === 0 ? (
      <p>Keine Unklarheiten gemeldet.</p>
    ) : (
      <ul style={{ paddingLeft: '1.2rem', color: '#856404' }}>
        {uncertainties.map((item, index) => (
          <li key={index} style={{ marginBottom: '0.5rem' }}>
            {item}
          </li>
        ))}
      </ul>
    )}
  </section>
);