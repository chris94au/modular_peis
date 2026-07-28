import React from 'react';
import { EvidenceViewDTO } from '../../shared/dtos';


interface Props {

  evidence: EvidenceViewDTO[];

}



export const EvidenceView: React.FC<Props> =
({
  evidence
}) => (

<section
style={{
background:'white',
padding:'1.5rem',
borderRadius:'8px',
boxShadow:'0 2px 4px rgba(0,0,0,0.05)'
}}
>

<h2>Evidenz</h2>


{
evidence.length === 0

?

<p>Keine Evidenz vorhanden.</p>

:

<ul>

{
evidence.map(item => (

<li
key={item.id}
style={{
marginBottom:'0.75rem'
}}
>

<div>
<strong>Referenz:</strong> {item.reference}
</div>


<div>
<strong>Typ:</strong> {item.evidenceType}
</div>


<div>
<strong>Relation:</strong> {item.relation}
</div>


<div>
<strong>Evidenzstärke:</strong>{' '}
{
(item.evidenceStrength * 100)
.toFixed(0)
}%
</div>


</li>

))
}

</ul>

}

</section>

);