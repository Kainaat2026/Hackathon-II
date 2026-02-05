'use client';

import { useState, memo } from 'react';
import { Todo } from '@/lib/api';

interface TodoItemProps {
  todo: Todo;
  onToggle: (id: string) => Promise<void>;
  onUpdate: (id: string, description: string) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
}

function TodoItemComponent({ todo, onToggle, onUpdate, onDelete }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [editValue, setEditValue] = useState(todo.description);
  const [loading, setLoading] = useState(false);

  const handleToggle = async () => {
    setLoading(true);
    try {
      await onToggle(todo.id);
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async () => {
    if (!editValue.trim()) return;
    setLoading(true);
    try {
      await onUpdate(todo.id, editValue.trim());
      setIsEditing(false);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async () => {
    setLoading(true);
    try {
      await onDelete(todo.id);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleSave();
    } else if (e.key === 'Escape') {
      setEditValue(todo.description);
      setIsEditing(false);
    }
  };

  return (
    <div
      role="listitem"
      className={`
        stagger-item flex items-center gap-3 p-4 bg-white rounded-lg shadow-sm border
        transition-all duration-200 ease-in-out
        hover:shadow-md hover:border-gray-300
        ${todo.completed ? 'border-green-200 bg-green-50/50' : 'border-gray-200'}
        ${loading ? 'opacity-70' : ''}
      `}
    >
      <input
        type="checkbox"
        id={`todo-${todo.id}`}
        checked={todo.completed}
        onChange={handleToggle}
        disabled={loading}
        aria-label={`Mark "${todo.description}" as ${todo.completed ? 'incomplete' : 'complete'}`}
        className="
          w-5 h-5 text-blue-600 rounded border-gray-300
          focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
          cursor-pointer disabled:cursor-not-allowed
          transition-transform duration-150 hover:scale-110
        "
      />

      {isEditing ? (
        <input
          type="text"
          value={editValue}
          onChange={(e) => setEditValue(e.target.value)}
          onBlur={handleSave}
          onKeyDown={handleKeyDown}
          autoFocus
          aria-label="Edit todo description"
          className="
            flex-1 px-2 py-1 border border-blue-300 rounded
            focus:outline-none focus:ring-2 focus:ring-blue-500
            animate-fade-in
          "
        />
      ) : (
        <label
          htmlFor={`todo-${todo.id}`}
          className={`
            flex-1 cursor-pointer select-none
            transition-all duration-200
            ${todo.completed ? 'line-through text-gray-500' : 'text-gray-900'}
          `}
          onDoubleClick={() => setIsEditing(true)}
          title="Double-click to edit"
        >
          {todo.description}
        </label>
      )}

      <div className="flex items-center gap-1">
        {!isEditing && (
          <button
            onClick={() => setIsEditing(true)}
            disabled={loading}
            aria-label={`Edit "${todo.description}"`}
            className="
              p-2 text-gray-400 hover:text-blue-600 hover:bg-blue-50
              rounded-lg transition-colors duration-150
              focus:outline-none focus-visible:ring-2 focus-visible:ring-blue-500
              disabled:opacity-50 disabled:cursor-not-allowed
            "
          >
            <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
              <path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z" />
            </svg>
          </button>
        )}
        <button
          onClick={handleDelete}
          disabled={loading}
          aria-label={`Delete "${todo.description}"`}
          className="
            p-2 text-gray-400 hover:text-red-600 hover:bg-red-50
            rounded-lg transition-colors duration-150
            focus:outline-none focus-visible:ring-2 focus-visible:ring-red-500
            disabled:opacity-50 disabled:cursor-not-allowed
          "
        >
          <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fillRule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clipRule="evenodd" />
          </svg>
        </button>
      </div>
    </div>
  );
}

// Memoize to prevent unnecessary re-renders when sibling todos change
const TodoItem = memo(TodoItemComponent, (prevProps, nextProps) => {
  return (
    prevProps.todo.id === nextProps.todo.id &&
    prevProps.todo.description === nextProps.todo.description &&
    prevProps.todo.completed === nextProps.todo.completed
  );
});

export default TodoItem;
