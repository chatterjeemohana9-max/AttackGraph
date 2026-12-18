import React from 'react';
import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';

describe('AttackGraph frontend', () => {
  it('renders successfully', () => {
    render(<h1>AttackGraph</h1>);

    expect(
      screen.getByRole('heading', {
        name: 'AttackGraph',
      })
    ).toBeInTheDocument();
  });
});