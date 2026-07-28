import {
describe,
it,
expect
} from 'vitest';

import {
render,
screen
} from '@testing-library/react';

import App from '../App';



describe(
'App Rendering',
()=>{


it(
'should render application title',
()=>{


render(<App/>);


expect(
screen.getByText(
'Personal Epistemic Information System'
)
)
.toBeDefined();


});


});