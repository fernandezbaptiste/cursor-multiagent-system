/**
 * {Component} Tests
 */

import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import { {Component} } from './{Component}';
import type { {Component}Props } from './types';

const defaultProps: {Component}Props = {
  title: 'Test Title',
  description: 'Test description',
};

const renderComponent = (props: Partial<{Component}Props> = {}) => {
  return render(<{Component} {...defaultProps} {...props} />);
};

describe('{Component}', () => {
  describe('rendering', () => {
    it('renders with title', () => {
      renderComponent();

      expect(screen.getByText('Test Title')).toBeInTheDocument();
    });

    it('renders with description when provided', () => {
      renderComponent({ description: 'Custom description' });

      expect(screen.getByText('Custom description')).toBeInTheDocument();
    });

    it('does not render description when not provided', () => {
      renderComponent({ description: undefined });

      expect(screen.queryByText('Test description')).not.toBeInTheDocument();
    });

    it('applies custom className', () => {
      renderComponent({ className: 'custom-class' });

      const component = screen.getByTestId('{component}');
      expect(component).toHaveClass('custom-class');
    });
  });

  describe('loading state', () => {
    it('shows loading skeleton when isLoading is true', () => {
      renderComponent({ isLoading: true });

      expect(screen.getByTestId('{component}-loading')).toBeInTheDocument();
      expect(screen.queryByTestId('{component}')).not.toBeInTheDocument();
    });

    it('shows content when isLoading is false', () => {
      renderComponent({ isLoading: false });

      expect(screen.getByTestId('{component}')).toBeInTheDocument();
      expect(screen.queryByTestId('{component}-loading')).not.toBeInTheDocument();
    });
  });

  describe('interactions', () => {
    it('calls onAction when action button is clicked', () => {
      const onAction = jest.fn();
      renderComponent({ onAction });

      fireEvent.click(screen.getByTestId('{component}-action'));

      expect(onAction).toHaveBeenCalledTimes(1);
    });

    it('does not render action button when onAction is not provided', () => {
      renderComponent({ onAction: undefined });

      expect(screen.queryByTestId('{component}-action')).not.toBeInTheDocument();
    });
  });

  describe('accessibility', () => {
    it('has accessible button', () => {
      const onAction = jest.fn();
      renderComponent({ onAction });

      const button = screen.getByRole('button');
      expect(button).toBeInTheDocument();
    });
  });
});
