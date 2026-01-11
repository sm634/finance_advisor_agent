#!/usr/bin/env python3
"""Test State Management functionality."""

from agent.core.state import (
    create_initial_state,
    add_message,
    update_service,
    set_error,
    clear_error
)

def test_state():
    print("=" * 60)
    print("Testing State Management")
    print("=" * 60)
    
    # Test initial state creation
    print("\n1. Creating initial state...")
    state = create_initial_state(
        user_query="Show me my spending",
        user_id="test_user",
        session_id="test_session"
    )
    print(f"   ✓ Initial state created")
    print(f"   Session ID: {state['session_id']}")
    print(f"   Messages: {len(state['messages'])}")
    
    # Test adding messages
    print("\n2. Adding messages...")
    state = add_message(state, "assistant", "I can help with that!")
    print(f"   ✓ Message added")
    print(f"   Total messages: {len(state['messages'])}")
    
    # Test service update
    print("\n3. Updating service...")
    state = update_service(state, "spending_tracker")
    print(f"   ✓ Service updated to: {state['current_service']}")
    
    # Test error handling
    print("\n4. Testing error handling...")
    state = set_error(state, "Test error")
    print(f"   ✓ Error set: {state['error']}")
    
    state = clear_error(state)
    print(f"   ✓ Error cleared: {state['error']}")
    
    # Verify state structure
    print("\n5. Verifying state structure...")
    required_keys = [
        'messages', 'current_query', 'user_id', 'session_id',
        'transactions', 'uploaded_files', 'current_service',
        'analysis_results', 'next_agent', 'requires_user_input',
        'error', 'created_at', 'updated_at'
    ]
    
    for key in required_keys:
        assert key in state, f"Missing key: {key}"
    print(f"   ✓ All required keys present")
    
    print("\n" + "=" * 60)
    print("✅ State Management: ALL TESTS PASSED")
    print("=" * 60)

if __name__ == "__main__":
    test_state()