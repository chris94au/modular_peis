import React from 'react';
import { ClaimViewDTO } from '../../shared/dtos';

interface Props {
  claims: ClaimViewDTO[];
}

export const ClaimsView: React.FC<Props> = ({ claims }) => (
  <section style={{ background: 'white', padding: '1.5rem', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.05)' }}>
    <h2>Claims (Kernaussagen)</h2>
    {claims.length === 0 ? (
      <p>Keine Claims verzeichnet.</p>
    ) : (
      <ul style={{ paddingLeft: '1.2rem' }}>
        {claims.map((claim) => (
          <li key={claim.id} style={{ marginBottom: '0.75rem' }}>
            <p style={{ margin: 0 }}>{claim.statement}</p>
            <small style={{ color: '#666' }}>Extraktionssicherheit: {(claim.extractionConfidence * 100).toFixed(0)}%</small>
          </li>
        ))}
      </ul>
    )}
  </section>
);