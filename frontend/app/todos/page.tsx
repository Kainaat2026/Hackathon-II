'use client';

import { useEffect, useState, useCallback } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/auth';
import { todosApi, Todo } from '@/lib/api';
import AddTodo from '@/components/AddTodo';
import TodoList from '@/components/TodoList';
import ChatPanel from '@/components/ChatPanel';

export default function TodosPage() {
  const { user, loading: authLoading, logout } = useAuth();
  const router = useRouter();
  const [todos, setTodos] = useState<Todo[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchTodos = useCallback(async () => {
    try {
      const data = await todosApi.list();
      setTodos(data);
      setError('');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch todos');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (!authLoading && !user) {
      router.push('/login');
    } else if (user) {
      fetchTodos();
    }
  }, [user, authLoading, router, fetchTodos]);

  const handleAdd = async (description: string) => {
    const newTodo = await todosApi.create(description);
    setTodos((prev) => [newTodo, ...prev]);
  };

  const handleToggle = async (id: string) => {
    const updatedTodo = await todosApi.toggle(id);
    setTodos((prev) =>
      prev.map((t) => (t.id === id ? updatedTodo : t))
    );
  };

  const handleUpdate = async (id: string, description: string) => {
    const updatedTodo = await todosApi.update(id, description);
    setTodos((prev) =>
      prev.map((t) => (t.id === id ? updatedTodo : t))
    );
  };

  const handleDelete = async (id: string) => {
    await todosApi.delete(id);
    setTodos((prev) => prev.filter((t) => t.id !== id));
  };

  const handleTodoChange = () => {
    // Refresh todos when chat modifies them
    fetchTodos();
  };

  if (authLoading || (!user && !authLoading)) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-gray-500">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold text-gray-900">Todo App</h1>
          <div className="flex items-center gap-4">
            <span className="text-sm text-gray-600">{user?.email}</span>
            <button
              onClick={logout}
              className="text-sm text-red-600 hover:text-red-700 font-medium"
            >
              Logout
            </button>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-7xl mx-auto px-4 py-8 w-full">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 h-[calc(100vh-140px)]">
          {/* Todo List Panel */}
          <div className="flex flex-col">
            <h2 className="text-lg font-semibold text-gray-900 mb-4">My Todos</h2>

            {error && (
              <div className="mb-4 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded">
                {error}
              </div>
            )}

            <AddTodo onAdd={handleAdd} />

            <div className="flex-1 overflow-y-auto">
              {loading ? (
                <div className="text-center py-12 text-gray-500">Loading todos...</div>
              ) : (
                <TodoList
                  todos={todos}
                  onToggle={handleToggle}
                  onUpdate={handleUpdate}
                  onDelete={handleDelete}
                />
              )}
            </div>
          </div>

          {/* Chat Panel */}
          <div className="h-full">
            <ChatPanel onTodoChange={handleTodoChange} />
          </div>
        </div>
      </main>
    </div>
  );
}
