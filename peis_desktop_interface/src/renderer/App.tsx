import React, { useState } from 'react';
import { QuestionInput } from './components/QuestionInput';
import { SummaryView } from './components/SummaryView';
import { ClaimsView } from './components/ClaimsView';
import { SourcesView } from './components/SourcesView';
import { EvidenceView } from './components/EvidenceView';
import { UncertaintiesView } from './components/UncertaintiesView';
import { requestResearchReport } from './services/api';
import { ResearchReportViewDTO } from '../shared/dtos';

export default function App() {
  const [report, setReport] = useState<ResearchReportViewDTO | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const handleSearch = async (question: string) => {
    setLoading(true);
    setError(null);
    try {
      const response = await requestResearchReport({ question });
      if (response.success && response.data) {
        setReport(response.data);
      } else {
        setError(response.error || 'Fehler beim Abrufen des Berichts.');
      }
    } catch (err: any) {
      setError(err.message || 'Ein unerwarteter Fehler ist aufgetreten.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: '1000px', margin: '0 auto', padding: '2rem' }}>
      <header style={{ marginBottom: '2rem', textAlign: 'center' }}>
        <h1>Personal Epistemic Information System</h1>
        <p>PEIS Desktop Interface</p>
      </header>

      <QuestionInput onSearch={handleSearch} isLoading={loading} />

      {error && (
        <div style={{ background: '#ffebee', color: '#c62828', padding: '1rem', borderRadius: '4px', margin: '1rem 0' }}>
          {error}
        </div>
      )}

      {report && (
        <main style={{ display: 'grid', gap: '1.5rem', marginTop: '2rem' }}>
          <SummaryView summary={report.summary} />
          <ClaimsView claims={report.claims} />
          <SourcesView sources={report.sources} />
          <EvidenceView evidence={report.evidence} />
          <UncertaintiesView uncertainties={report.uncertainties} />
        </main>
      )}
    </div>
  );
}