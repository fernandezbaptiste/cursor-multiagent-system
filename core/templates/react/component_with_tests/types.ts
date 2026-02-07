/**
 * {Component} Types
 */

export interface {Component}Props {
  /** Main title text */
  title: string;

  /** Optional description text */
  description?: string;

  /** Loading state */
  isLoading?: boolean;

  /** Action callback */
  onAction?: () => void;

  /** Additional CSS classes */
  className?: string;
}
