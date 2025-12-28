"""
Conversation memory management for Finance Advisor Agent.
Stores and retrieves conversation history.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
import json
from pathlib import Path
from agent.core.state import Message


class ConversationMemory:
    """
    Manages conversation history and context.
    Provides short-term and long-term memory capabilities.
    """
    
    def __init__(
        self,
        session_id: str,
        max_messages: int = 100,
        persist_directory: str = "data/conversations"
    ):
        """
        Initialize conversation memory.
        
        Args:
            session_id: Unique session identifier
            max_messages: Maximum messages to keep in memory
            persist_directory: Directory to persist conversations
        """
        self.session_id = session_id
        self.max_messages = max_messages
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        
        self.messages: List[Message] = []
        self.metadata: Dict[str, Any] = {
            "session_id": session_id,
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        # Try to load existing conversation
        self._load()
    
    def add_message(self, role: str, content: str, metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        Add a message to memory.
        
        Args:
            role: Message role ('user' or 'assistant')
            content: Message content
            metadata: Optional metadata
        """
        message = Message(
            role=role,
            content=content,
            timestamp=datetime.utcnow().isoformat(),
            metadata=metadata
        )
        
        self.messages.append(message)
        
        # Trim if exceeds max
        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]
        
        self.metadata["updated_at"] = datetime.utcnow().isoformat()
        self.metadata["message_count"] = len(self.messages)
    
    def get_messages(self, n: Optional[int] = None) -> List[Message]:
        """
        Get recent messages.
        
        Args:
            n: Number of recent messages (None for all)
            
        Returns:
            List of messages
        """
        if n is None:
            return self.messages.copy()
        return self.messages[-n:]
    
    def get_context(self, n_messages: int = 10) -> str:
        """
        Get conversation context as formatted string.
        
        Args:
            n_messages: Number of recent messages to include
            
        Returns:
            Formatted conversation context
        """
        recent_messages = self.get_messages(n_messages)
        
        context_lines = []
        for msg in recent_messages:
            role = msg["role"].capitalize()
            content = msg["content"]
            context_lines.append(f"{role}: {content}")
        
        return "\n".join(context_lines)
    
    def clear(self) -> None:
        """Clear all messages from memory."""
        self.messages = []
        self.metadata["updated_at"] = datetime.utcnow().isoformat()
        self.metadata["message_count"] = 0
    
    def save(self) -> None:
        """Persist conversation to disk."""
        file_path = self.persist_directory / f"{self.session_id}.json"
        
        data = {
            "metadata": self.metadata,
            "messages": self.messages
        }
        
        with open(file_path, "w") as f:
            json.dump(data, f, indent=2)
    
    def _load(self) -> bool:
        """
        Load conversation from disk if exists.
        
        Returns:
            True if loaded, False otherwise
        """
        file_path = self.persist_directory / f"{self.session_id}.json"
        
        if not file_path.exists():
            return False
        
        try:
            with open(file_path, "r") as f:
                data = json.load(f)
            
            self.metadata = data.get("metadata", self.metadata)
            self.messages = data.get("messages", [])
            
            return True
        except Exception:
            return False
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get a summary of the conversation.
        
        Returns:
            Summary dictionary
        """
        return {
            "session_id": self.session_id,
            "message_count": len(self.messages),
            "created_at": self.metadata.get("created_at"),
            "updated_at": self.metadata.get("updated_at"),
            "first_message": self.messages[0]["content"] if self.messages else None,
            "last_message": self.messages[-1]["content"] if self.messages else None
        }
    
    def __len__(self) -> int:
        return len(self.messages)
    
    def __repr__(self) -> str:
        return f"ConversationMemory(session={self.session_id}, messages={len(self.messages)})"


class MemoryManager:
    """
    Manages multiple conversation memories.
    Provides session management and retrieval.
    """
    
    def __init__(self, persist_directory: str = "data/conversations"):
        """
        Initialize memory manager.
        
        Args:
            persist_directory: Directory to persist conversations
        """
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self.sessions: Dict[str, ConversationMemory] = {}
    
    def get_or_create_session(self, session_id: str, max_messages: int = 100) -> ConversationMemory:
        """
        Get existing session or create new one.
        
        Args:
            session_id: Session identifier
            max_messages: Maximum messages per session
            
        Returns:
            ConversationMemory instance
        """
        if session_id not in self.sessions:
            self.sessions[session_id] = ConversationMemory(
                session_id=session_id,
                max_messages=max_messages,
                persist_directory=str(self.persist_directory)
            )
        
        return self.sessions[session_id]
    
    def list_sessions(self) -> List[str]:
        """
        List all persisted session IDs.
        
        Returns:
            List of session IDs
        """
        return [
            f.stem for f in self.persist_directory.glob("*.json")
        ]
    
    def delete_session(self, session_id: str) -> bool:
        """
        Delete a session.
        
        Args:
            session_id: Session to delete
            
        Returns:
            True if deleted, False if not found
        """
        # Remove from memory
        if session_id in self.sessions:
            del self.sessions[session_id]
        
        # Remove from disk
        file_path = self.persist_directory / f"{session_id}.json"
        if file_path.exists():
            file_path.unlink()
            return True
        
        return False
    
    def save_all(self) -> None:
        """Save all active sessions."""
        for memory in self.sessions.values():
            memory.save()
    
    def __repr__(self) -> str:
        return f"MemoryManager(active_sessions={len(self.sessions)})"
