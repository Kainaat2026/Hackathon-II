'use client';

import { useState, FormEvent, useRef, useEffect } from 'react';

interface AddTodoProps {
  onAdd: (description: string) => Promise<void>;
}

export default function AddTodo({ onAdd }: AddTodoProps) {
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (success) {
      const timer = setTimeout(() => setSuccess(false), 2000);
      return () => clearTimeout(timer);
    }
  }, [success]);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!description.trim() || loading) return;

    setLoading(true);
    try {
      await onAdd(description.trim());
      setDescription('');
      setSuccess(true);
      inputRef.current?.focus();
    } finally {
      setLoading(false);
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="mb-6 animate-fade-in"
      role="form"
      aria-label="Add new todo"
    >
      <div className="flex gap-2">
        <div className="relative flex-1">
          <input
            ref={inputRef}
            type="text"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="What needs to be done?"
            aria-label="New todo description"
            aria-describedby="add-todo-hint"
            className={`
              w-full px-4 py-3 border rounded-lg
              transition-all duration-200
              focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent
              ${success ? 'border-green-300 bg-green-50' : 'border-gray-300'}
            `}
          />
          {success && (
            <div className="absolute right-3 top-1/2 -translate-y-1/2 text-green-500 animate-fade-in">
              <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
              </svg>
            </div>
          )}
        </div>
        <button
          type="submit"
          disabled={!description.trim() || loading}
          aria-label={loading ? 'Adding todo...' : 'Add todo'}
          className={`
            px-6 py-3 rounded-lg font-medium
            transition-all duration-200
            focus:outline-none focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:ring-offset-2
            disabled:opacity-50 disabled:cursor-not-allowed
            ${loading
              ? 'bg-blue-400 text-white'
              : 'bg-blue-600 text-white hover:bg-blue-700 active:scale-95'
            }
          `}
        >
          {loading ? (
            <span className="flex items-center gap-2">
              <svg className="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
              </svg>
              Adding
            </span>
          ) : (
            <span className="flex items-center gap-2">
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
              </svg>
              Add
            </span>
          )}
        </button>
      </div>
      <p id="add-todo-hint" className="sr-only">
        Press Enter to add the todo or click the Add button
      </p>
    </form>
  );
}
