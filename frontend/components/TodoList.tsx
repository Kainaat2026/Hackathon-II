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
      <div className="text-center py-12 text-gray-500">
        <p className="text-lg">No todos yet</p>
        <p className="text-sm mt-1">Add your first todo above!</p>
      </div>
    );
  }

  const completedCount = todos.filter(t => t.completed).length;

  return (
    <div>
      <div className="space-y-3">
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

      <div className="mt-6 text-sm text-gray-500 text-center">
        {todos.length} todo{todos.length !== 1 ? 's' : ''}, {completedCount} completed
      </div>
    </div>
  );
}
