'use client';

import { Todo } from '@/lib/api';
import TodoItem from './TodoItem';

interface TodoListProps {
  todos: Todo[];
  onToggle: (id: string) => Promise<void>;
  onUpdate: (id: string, description: string) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
}

export default function TodoList({ todos, onToggle, onUpdate, onDelete }: TodoListProps) {
  if (todos.length === 0) {
    return (
      <div
        className="text-center py-12 text-gray-500 animate-fade-in"
        role="status"
        aria-live="polite"
      >
        <svg
          className="mx-auto h-12 w-12 text-gray-300 mb-4"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
          aria-hidden="true"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={1.5}
            d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
          />
        </svg>
        <p className="text-lg font-medium">No todos yet</p>
        <p className="text-sm mt-1">Add your first todo above!</p>
      </div>
    );
  }

  const completedCount = todos.filter(t => t.completed).length;
  const pendingCount = todos.length - completedCount;

  return (
    <div>
      <div
        role="list"
        aria-label="Todo items"
        className="space-y-3"
      >
        {todos.map((todo) => (
          <TodoItem
            key={todo.id}
            todo={todo}
            onToggle={onToggle}
            onUpdate={onUpdate}
            onDelete={onDelete}
          />
        ))}
      </div>

      <div
        className="mt-6 text-sm text-gray-500 text-center animate-fade-in"
        role="status"
        aria-live="polite"
      >
        <span className="inline-flex items-center gap-4">
          <span>
            <span className="font-medium text-gray-700">{todos.length}</span> todo{todos.length !== 1 ? 's' : ''}
          </span>
          <span className="text-gray-300">|</span>
          <span>
            <span className="font-medium text-green-600">{completedCount}</span> done
          </span>
          <span className="text-gray-300">|</span>
          <span>
            <span className="font-medium text-blue-600">{pendingCount}</span> pending
          </span>
        </span>
      </div>
    </div>
  );
}
