import streamlit as st
import time
from datetime import datetime, timedelta
import json
import io

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state variables
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_start_time" not in st.session_state:
    st.session_state.session_start_time = datetime.now()

if "total_messages" not in st.session_state:
    st.session_state.total_messages = 0

if "bot_name" not in st.session_state:
    st.session_state.bot_name = "AI Assistant"

if "user_name" not in st.session_state:
    st.session_state.user_name = "User"

# Sidebar Configuration
with st.sidebar:
    st.header("🔧 Configuration")
    
    # Bot Configuration
    st.subheader("Bot Settings")
    bot_name = st.text_input("Bot Name", value=st.session_state.bot_name)
    st.session_state.bot_name = bot_name
    
    user_name = st.text_input("Your Name", value=st.session_state.user_name)
    st.session_state.user_name = user_name
    
    # Model Selection
    model_option = st.selectbox(
        "Select AI Model",
        ["GPT-3.5", "GPT-4", "Claude", "Gemini"],
        index=0
    )
    
    # Temperature Setting
    temperature = st.slider("Response Creativity", 0.0, 1.0, 0.7, 0.1)
    
    # Max Tokens
    max_tokens = st.number_input("Max Response Length", 50, 2000, 500, 50)
    
    st.divider()
    
    # Session Statistics
    st.subheader("📊 Session Stats")
    
    # Calculate session duration
    current_time = datetime.now()
    session_duration = current_time - st.session_state.session_start_time
    
    # Format duration
    hours, remainder = divmod(session_duration.total_seconds(), 3600)
    minutes, seconds = divmod(remainder, 60)
    duration_str = f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d}"
    
    st.metric("Session Duration", duration_str)
    st.metric("Total Messages", len(st.session_state.messages))
    st.metric("User Messages", len([msg for msg in st.session_state.messages if msg["role"] == "user"]))
    st.metric("Bot Responses", len([msg for msg in st.session_state.messages if msg["role"] == "assistant"]))
    
    # Session Info
    st.info(f"Session started: {st.session_state.session_start_time.strftime('%H:%M:%S')}")
    
    st.divider()
    
    # Actions
    st.subheader("⚡ Actions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.session_start_time = datetime.now()
            st.rerun()
    
    with col2:
        if st.button("📥 Export Chat", use_container_width=True):
            if st.session_state.messages:
                # Create chat export
                chat_export = f"Chat Export - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                chat_export += f"Session Duration: {duration_str}\n"
                chat_export += f"Total Messages: {len(st.session_state.messages)}\n"
                chat_export += "="*50 + "\n\n"
                
                for msg in st.session_state.messages:
                    role = st.session_state.user_name if msg["role"] == "user" else st.session_state.bot_name
                    timestamp = msg.get("timestamp", "Unknown time")
                    chat_export += f"[{timestamp}] {role}: {msg['content']}\n\n"
                
                # Create download button
                st.download_button(
                    label="💾 Download Chat",
                    data=chat_export,
                    file_name=f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            else:
                st.warning("No messages to export!")

# Main chat interface
st.title("🤖 AI Chatbot Interface")
st.markdown("---")

# Display chat messages
chat_container = st.container()

with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "timestamp" in message:
                st.caption(f"⏰ {message['timestamp']}")

# Chat input
if prompt := st.chat_input(f"Message {st.session_state.bot_name}..."):
    # Add user message to chat history
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.messages.append({
        "role": "user", 
        "content": prompt,
        "timestamp": timestamp
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption(f"⏰ {timestamp}")
    
    # Generate bot response (simulate AI response)
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Simulate typing effect
        sample_responses = [
            f"Hello {st.session_state.user_name}! I understand you're asking about: '{prompt}'. Let me help you with that.",
            f"That's an interesting question about '{prompt}'. Based on my knowledge, I can provide you with some insights.",
            f"Thanks for your message, {st.session_state.user_name}! Regarding '{prompt}', here's what I think...",
            f"I appreciate your question about '{prompt}'. Let me break this down for you.",
        ]
        
        import random
        response = random.choice(sample_responses)
        
        # Simulate streaming response
        for chunk in response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        
        message_placeholder.markdown(full_response)
        
        # Add timestamp
        bot_timestamp = datetime.now().strftime("%H:%M:%S")
        st.caption(f"⏰ {bot_timestamp}")
    
    # Add assistant response to chat history
    st.session_state.messages.append({
        "role": "assistant", 
        "content": full_response,
        "timestamp": bot_timestamp
    })

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; font-size: 0.8em;'>
        Built with Streamlit 🚀 | Session Active: {} | Model: {} | Temperature: {}
    </div>
    """.format(duration_str, model_option, temperature), 
    unsafe_allow_html=True
)

# Auto-refresh for session stats (optional)
if st.session_state.messages:
    time.sleep(1)
    st.rerun()