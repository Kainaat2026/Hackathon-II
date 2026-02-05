'use client';

import { memo } from 'react';
import { ChatMessage as ChatMessageType } from '@/lib/api';

interface ChatMessageProps {
  message: ChatMessageType;
  isLatest?: boolean;
}

function ChatMessageComponent({ message, isLatest }: ChatMessageProps) {
  const isUser = message.role === 'user';

  return (
    <div
      className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-3 ${isLatest ? 'animate-fade-in' : ''}`}
      role="article"
      aria-label={`${isUser ? 'Your message' : 'AI response'}`}
    >
      <div
        className={`
          max-w-[80%] rounded-lg px-4 py-2
          transition-all duration-200
          ${isUser
            ? 'bg-blue-600 text-white rounded-br-sm'
            : 'bg-gray-100 text-gray-900 rounded-bl-sm'
          }
        `}
      >
        <p className="whitespace-pre-wrap text-sm leading-relaxed">{message.content}</p>
        <p
          className={`text-xs mt-1 ${isUser ? 'text-blue-200' : 'text-gray-500'}`}
          aria-label="Message time"
        >
          {new Date(message.created_at).toLocaleTimeString([], {
            hour: '2-digit',
            minute: '2-digit',
          })}
        </p>
      </div>
    </div>
  );
}

// Memoize to prevent unnecessary re-renders
const ChatMessage = memo(ChatMessageComponent);

export default ChatMessage;
