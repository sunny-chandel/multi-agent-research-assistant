"""
Multi-Agent Research Assistant - Streamlit Web Interface
"""

import streamlit as st
import os
from dotenv import load_dotenv

from src.orchestrator import ResearchOrchestrator

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔬",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "orchestrator" not in st.session_state:
    st.session_state.orchestrator = None


def init_orchestrator(openai_key: str, tavily_key: str):
    """Initialize the research orchestrator"""
    os.environ["OPENAI_API_KEY"] = openai_key
    os.environ["TAVILY_API_KEY"] = tavily_key
    return ResearchOrchestrator()


def main():
    st.title("🔬 Multi-Agent Research Assistant")
    st.markdown("AI-powered research using multiple specialized agents")

    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        openai_key = st.text_input(
            "OpenAI API Key",
            type="password",
            value=os.getenv("OPENAI_API_KEY", ""),
            help="Enter your OpenAI API key"
        )

        tavily_key = st.text_input(
            "Tavily API Key",
            type="password",
            value=os.getenv("TAVILY_API_KEY", ""),
            help="Enter your Tavily API key for web search"
        )

        model_name = st.selectbox(
            "Model",
            ["gpt-4", "gpt-4-turbo-preview", "gpt-3.5-turbo"],
            index=0
        )

        max_results = st.slider(
            "Max Search Results",
            min_value=3,
            max_value=10,
            value=5
        )

        st.divider()

        # Document upload
        st.header("📁 Upload Documents")
        uploaded_files = st.file_uploader(
            "Upload documents to analyze",
            type=["pdf", "txt", "docx"],
            accept_multiple_files=True,
            help="Upload documents for the document analysis agent"
        )

        if uploaded_files:
            st.success(f"Uploaded {len(uploaded_files)} file(s)")

        st.divider()

        # Initialize button
        if st.button("Initialize Agents", type="primary"):
            if not openai_key or not tavily_key:
                st.error("Please enter both API keys!")
            else:
                with st.spinner("Initializing agents..."):
                    st.session_state.orchestrator = init_orchestrator(
                        openai_key, tavily_key
                    )
                    st.success("✅ Agents initialized!")

        # Clear history button
        if st.button("Clear History"):
            st.session_state.messages = []
            st.rerun()

    # Main content area
    if st.session_state.orchestrator is None:
        st.info("👈 Please configure your API keys and initialize the agents to get started!")

        # Show example queries
        st.markdown("### Example Research Queries")
        examples = [
            "What are the latest breakthroughs in quantum computing?",
            "Research the impact of AI on healthcare in 2024",
            "Compare different approaches to carbon capture technology",
            "What are the key trends in renewable energy storage?"
        ]
        for example in examples:
            st.markdown(f"- {example}")
        return

    # Chat interface
    st.markdown("---")

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            # Show agent activity if present
            if "agent_activity" in message:
                with st.expander("🤖 Agent Activity"):
                    for activity in message["agent_activity"]:
                        st.markdown(f"**{activity['agent']}**: {activity['action']}")

            # Show sources if present
            if "sources" in message and message["sources"]:
                with st.expander("📚 Sources"):
                    for source in message["sources"]:
                        st.markdown(f"- [{source['title']}]({source['url']})")

    # Chat input
    if query := st.chat_input("Enter your research query..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        # Generate research response
        with st.chat_message("assistant"):
            # Show agent status
            status_container = st.empty()
            agent_activities = []

            with st.spinner("Researching..."):
                # Update status as agents work
                status_container.markdown("🔍 **Web Search Agent** searching...")
                agent_activities.append({
                    "agent": "Web Search Agent",
                    "action": "Searching the web for relevant information"
                })

                status_container.markdown("📄 **Document Agent** analyzing...")
                agent_activities.append({
                    "agent": "Document Agent",
                    "action": "Analyzing uploaded documents"
                })

                status_container.markdown("📝 **Summarizer Agent** synthesizing...")
                agent_activities.append({
                    "agent": "Summarizer Agent",
                    "action": "Creating comprehensive summary"
                })

                # Run the research
                try:
                    result = st.session_state.orchestrator.research(query)
                    status_container.empty()

                    # Display results
                    st.markdown(result.summary)

                    if result.key_findings:
                        st.markdown("### 🔑 Key Findings")
                        for finding in result.key_findings:
                            st.markdown(f"- {finding}")

                    # Save to history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": result.summary,
                        "agent_activity": agent_activities,
                        "sources": result.sources
                    })

                    # Show sources
                    if result.sources:
                        with st.expander("📚 Sources"):
                            for source in result.sources:
                                st.markdown(f"- [{source['title']}]({source['url']})")

                except Exception as e:
                    status_container.empty()
                    st.error(f"Error during research: {str(e)}")


if __name__ == "__main__":
    main()
