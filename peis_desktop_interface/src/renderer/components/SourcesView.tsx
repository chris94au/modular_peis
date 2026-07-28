import React from 'react';
import { SourceViewDTO } from '../../shared/dtos';
import { openExternalUrl } from '../services/api';

interface Props {
  sources: SourceViewDTO[];
}

export const SourcesView: React.FC<Props> = ({ sources }) => {
  const handleLinkClick = (e: React.MouseEvent<HTMLAnchorElement>, url: string) => {
    e.preventDefault();
    openExternalUrl(url);
  };

  return (
    <section style={{ background: 'white', padding: '1.5rem', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.05)' }}>
      <h2>Quellen</h2>
      {sources.length === 0 ? (
        <p>Keine Quellen verfügbar.</p>
      ) : (
        <ul style={{ paddingLeft: '1.2rem' }}>
          {sources.map((source) => (
            <li key={source.id} style={{ marginBottom: '0.5rem' }}>
              <strong>{source.name}</strong> ({source.sourceType}) –{' '}
              <a 
                href={source.url} 
                onClick={(e) => handleLinkClick(e, source.url)}
                style={{ color: '#007bff', cursor: 'pointer', textDecoration: 'underline' }}
              >
                {source.url}
              </a>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
};