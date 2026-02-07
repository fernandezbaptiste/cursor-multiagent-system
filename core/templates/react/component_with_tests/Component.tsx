/**
 * {Component} Component
 *
 * Description of what this component does.
 */

import React, { memo, useCallback } from 'react';
import type { {Component}Props } from './types';

export const {Component}: React.FC<{Component}Props> = memo(({
  title,
  description,
  isLoading = false,
  onAction,
  className = '',
}) => {
  const handleClick = useCallback(() => {
    onAction?.();
  }, [onAction]);

  if (isLoading) {
    return (
      <div
        className={`animate-pulse bg-gray-200 rounded-lg p-4 ${className}`}
        data-testid="{component}-loading"
      >
        <div className="h-4 bg-gray-300 rounded w-3/4 mb-2" />
        <div className="h-3 bg-gray-300 rounded w-1/2" />
      </div>
    );
  }

  return (
    <div
      className={`bg-white rounded-lg shadow-md p-4 ${className}`}
      data-testid="{component}"
    >
      <h3 className="text-lg font-semibold text-gray-900">
        {title}
      </h3>
      {description && (
        <p className="mt-2 text-gray-600">
          {description}
        </p>
      )}
      {onAction && (
        <button
          type="button"
          onClick={handleClick}
          className="mt-4 px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
          data-testid="{component}-action"
        >
          Action
        </button>
      )}
    </div>
  );
});

{Component}.displayName = '{Component}';

export default {Component};
