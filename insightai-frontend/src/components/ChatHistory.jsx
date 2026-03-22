import { useEffect, useRef } from "react";

export default function ChatHistory({ chats }) {
  const chatEndRef = useRef(null);

  // Auto-scroll to the bottom when new messages load
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chats]);

  if (!chats || chats.length === 0) {
    return <p className="text-gray-500 text-center mt-10">No messages in this session.</p>;
  }

  return (
    <div className="flex flex-col space-y-4">
      {chats.map((c, i) => {
        const isUser = c.role === "user";
        return (
          <div 
            key={i} 
            className={`flex ${isUser ? "justify-end" : "justify-start"}`}
          >
            <div 
              className={`max-w-[80%] rounded-2xl px-5 py-3 text-sm shadow-sm ${
                isUser 
                  ? "bg-blue-600 text-white rounded-br-sm" 
                  : "bg-white border border-gray-100 text-gray-800 rounded-bl-sm"
              }`}
            >
              <div className="font-semibold text-xs mb-1 opacity-70">
                {isUser ? "User" : "AI Assistant"}
              </div>
              <p className="whitespace-pre-wrap leading-relaxed">
                {c.content}
              </p>
            </div>
          </div>
        );
      })}
      {/* Invisible div to help with auto-scrolling */}
      <div ref={chatEndRef} />
    </div>
  );
}