const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface User {
  id: string;
  email: string;
  created_at: string;
}

export interface Todo {
  id: string;
  description: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

export interface ApiError {
  detail: string;
}

export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  created_at: string;
}

export interface ChatResponse {
  response: string;
  messages: ChatMessage[];
}

// Simple in-memory cache for GET requests
interface CacheEntry<T> {
  data: T;
  timestamp: number;
}

const cache = new Map<string, CacheEntry<unknown>>();
const pendingRequests = new Map<string, Promise<unknown>>();

const CACHE_TTL = 30000; // 30 seconds

function getCacheKey(endpoint: string): string {
  return endpoint;
}

function getFromCache<T>(key: string): T | null {
  const entry = cache.get(key) as CacheEntry<T> | undefined;
  if (!entry) return null;

  if (Date.now() - entry.timestamp > CACHE_TTL) {
    cache.delete(key);
    return null;
  }

  return entry.data;
}

function setCache<T>(key: string, data: T): void {
  cache.set(key, { data, timestamp: Date.now() });
}

function invalidateCache(pattern?: string): void {
  if (!pattern) {
    cache.clear();
    return;
  }

  for (const key of cache.keys()) {
    if (key.includes(pattern)) {
      cache.delete(key);
    }
  }
}

async function fetchApi<T>(
  endpoint: string,
  options: RequestInit = {},
  useCache = false
): Promise<T> {
  const isGet = !options.method || options.method === 'GET';
  const cacheKey = getCacheKey(endpoint);

  // Check cache for GET requests
  if (isGet && useCache) {
    const cached = getFromCache<T>(cacheKey);
    if (cached !== null) {
      return cached;
    }

    // Request deduplication - reuse pending requests
    const pending = pendingRequests.get(cacheKey) as Promise<T> | undefined;
    if (pending) {
      return pending;
    }
  }

  const request = fetch(`${API_URL}${endpoint}`, {
    ...options,
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
  }).then(async (response) => {
    if (!response.ok) {
      const error: ApiError = await response.json().catch(() => ({ detail: 'Request failed' }));
      throw new Error(error.detail);
    }

    if (response.status === 204) {
      return undefined as T;
    }

    const data = await response.json();

    // Cache successful GET responses
    if (isGet && useCache) {
      setCache(cacheKey, data);
    }

    return data as T;
  }).finally(() => {
    pendingRequests.delete(cacheKey);
  });

  if (isGet && useCache) {
    pendingRequests.set(cacheKey, request);
  }

  return request;
}

// Auth API
export const authApi = {
  register: (email: string, password: string) =>
    fetchApi<User>('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    }),

  login: (email: string, password: string) =>
    fetchApi<{ access_token: string }>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    }),

  logout: () => {
    invalidateCache(); // Clear all cache on logout
    return fetchApi<{ message: string }>('/api/auth/logout', {
      method: 'POST',
    });
  },

  me: () => fetchApi<User>('/api/auth/me', {}, true),
};

// Todos API with cache invalidation
export const todosApi = {
  list: () => fetchApi<Todo[]>('/api/todos', {}, true),

  create: (description: string) => {
    invalidateCache('/api/todos');
    return fetchApi<Todo>('/api/todos', {
      method: 'POST',
      body: JSON.stringify({ description }),
    });
  },

  update: (id: string, description: string) => {
    invalidateCache('/api/todos');
    return fetchApi<Todo>(`/api/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify({ description }),
    });
  },

  delete: (id: string) => {
    invalidateCache('/api/todos');
    return fetchApi<void>(`/api/todos/${id}`, {
      method: 'DELETE',
    });
  },

  toggle: (id: string) => {
    invalidateCache('/api/todos');
    return fetchApi<Todo>(`/api/todos/${id}/toggle`, {
      method: 'PATCH',
    });
  },
};

// Chat API - no caching (real-time data)
export const chatApi = {
  getHistory: () => fetchApi<ChatMessage[]>('/api/chat/history'),

  sendMessage: (message: string) => {
    invalidateCache('/api/todos'); // Chat may modify todos
    return fetchApi<ChatResponse>('/api/chat/message', {
      method: 'POST',
      body: JSON.stringify({ message }),
    });
  },

  clearHistory: () =>
    fetchApi<void>('/api/chat/history', {
      method: 'DELETE',
    }),
};
