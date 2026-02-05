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
    fetchTodos();
  };

  const dismissError = () => setError('');

  if (authLoading || (!user && !authLoading)) {
    return (
      <div className="min-h-screen flex items-center justify-center" role="status" aria-live="polite">
        <div className="flex items-center gap-3 text-gray-500">
          <svg className="animate-spin h-5 w-5" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
          </svg>
          <span>Loading...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      {/* Skip link for keyboard users */}
      <a href="#main-content" className="skip-link">
        Skip to main content
      </a>

      <header className="bg-white shadow-sm" role="banner">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold text-gray-900">Todo App</h1>
          <div className="flex items-center gap-4">
            <span className="text-sm text-gray-600" aria-label="Logged in as">
              {user?.email}
            </span>
            <button
              onClick={logout}
              className="
                text-sm text-red-600 hover:text-red-700 font-medium
                px-3 py-1 rounded-md
                transition-colors duration-150
                focus:outline-none focus-visible:ring-2 focus-visible:ring-red-500 focus-visible:ring-offset-2
                hover:bg-red-50
              "
              aria-label="Log out"
            >
              Logout
            </button>
          </div>
        </div>
      </header>

      {/* Error toast */}
      {error && (
        <div
          className="fixed top-4 right-4 z-50 animate-toast-in"
          role="alert"
          aria-live="assertive"
        >
          <div className="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded-lg shadow-lg flex items-center gap-3">
            <svg className="w-5 h-5 text-red-500 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
            </svg>
            <span className="text-sm">{error}</span>
            <button
              onClick={dismissError}
              className="ml-2 text-red-500 hover:text-red-700 focus:outline-none"
              aria-label="Dismiss error"
            >
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clipRule="evenodd" />
              </svg>
            </button>
          </div>
        </div>
      )}

      <main
        id="main-content"
        className="flex-1 max-w-7xl mx-auto px-4 py-8 w-full"
        role="main"
      >
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 h-[calc(100vh-140px)]">
          {/* Todo List Panel */}
          <section className="flex flex-col" aria-labelledby="todos-heading">
            <h2 id="todos-heading" className="text-lg font-semibold text-gray-900 mb-4">
              My Todos
            </h2>

            <AddTodo onAdd={handleAdd} />

            <div className="flex-1 overflow-y-auto pr-2">
              {loading ? (
                <div className="text-center py-12 text-gray-500" role="status" aria-live="polite">
                  <svg className="animate-spin h-8 w-8 mx-auto mb-3 text-blue-500" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                  </svg>
                  Loading todos...
                </div>
              ) : (
                <TodoList
                  todos={todos}
                  onToggle={handleToggle}
                  onUpdate={handleUpdate}
                  onDelete={handleDelete}
                />
              )}
            </div>
          </section>

          {/* Chat Panel */}
          <section className="h-full" aria-labelledby="chat-heading">
            <h2 id="chat-heading" className="sr-only">AI Chat Assistant</h2>
            <ChatPanel onTodoChange={handleTodoChange} />
          </section>
        </div>
      </main>
    </div>
  );
}
