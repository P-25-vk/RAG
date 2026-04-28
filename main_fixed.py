import streamlit as st
import os
import sys

# Configure Streamlit to avoid the PyTorch issue
st.set_page_config(
    page_title="Smart Government Schemes AI", 
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Smart Government Schemes AI")
st.markdown("*Your AI assistant for government schemes information*")

# Initialize session state
if 'vectorstore_loaded' not in st.session_state:
    st.session_state.vectorstore_loaded = False
    st.session_state.vectorstore = None

# Sidebar
with st.sidebar:
    st.header("📊 System Status")
    
    # Check files
    pdf_exists = os.path.exists("govt_schemes_100_dataset.pdf")
    chroma_exists = os.path.exists("chroma_db")
    
    if pdf_exists:
        st.success("✅ Dataset Ready")
    else:
        st.error("❌ Dataset Missing")
    
    if chroma_exists:
        st.success("✅ Vector DB Ready")
    else:
        st.warning("⚠️ Vector DB Missing")
    
    st.header("🔧 Actions")
    if st.button("🔄 Reload System"):
        st.session_state.vectorstore_loaded = False
        st.rerun()

def load_rag_system():
    """Load the RAG system with error handling"""
    try:
        # Import only when needed to avoid startup issues
        from langchain_community.document_loaders import PyPDFLoader
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        from langchain_ollama import OllamaEmbeddings
        from langchain_chroma import Chroma
        
        # Create embeddings
        embeddings = OllamaEmbeddings(model="llama3.2:latest")
        
        # Load or create vectorstore
        if os.path.exists("chroma_db"):
            vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
            st.success("✅ Loaded existing vector database")
        else:
            st.info("📚 Creating new vector database...")
            docs = PyPDFLoader("govt_schemes_100_dataset.pdf").load()
            splitter = RecursiveCharacterTextSplitter(chunk_size=5000, chunk_overlap=1500)
            chunks = splitter.split_documents(docs)
            vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory="chroma_db")
            st.success("✅ Vector database created successfully")
        
        return vectorstore, True
        
    except Exception as e:
        st.error(f"❌ Failed to load RAG system: {str(e)}")
        return None, False

def generate_answer(query, vectorstore):
    """Generate answer using the RAG system"""
    try:
        import ollama
        
        # Retrieve relevant documents
        results = vectorstore.similarity_search(query, k=3)
        context = "\n\n".join([doc.page_content for doc in results])
        
        # Generate answer
        response = ollama.chat(
            model="llama3.2:latest",
            messages=[
                {"role": "user", "content": f"Answer the question based on the context provided.\n\nContext: {context}"},
                {"role": "user", "content": query}
            ]
        )
        
        return response["message"]["content"], results, True
        
    except Exception as e:
        st.error(f"❌ Failed to generate answer: {str(e)}")
        return None, None, False

# Main interface
st.header("💬 Ask About Government Schemes")

# Load RAG system if not already loaded
if not st.session_state.vectorstore_loaded:
    with st.spinner("🔄 Loading RAG system..."):
        vectorstore, success = load_rag_system()
        if success:
            st.session_state.vectorstore = vectorstore
            st.session_state.vectorstore_loaded = True
        else:
            st.error("Failed to load the system. Please check the requirements.")

# Query interface
if st.session_state.vectorstore_loaded:
    user_query = st.text_input("Enter your question about government schemes:", key="query_input")
    
    col1, col2 = st.columns([1, 4])
    with col1:
        ask_button = st.button("🔍 Get Answer", type="primary")
    
    if ask_button and user_query:
        with st.spinner("🤖 Processing your question..."):
            answer, sources, success = generate_answer(user_query, st.session_state.vectorstore)
            
            if success:
                # Display answer
                st.markdown("### 💬 Answer")
                st.write(answer)
                
                # Display sources
                if sources:
                    with st.expander("📄 Source Documents"):
                        for i, doc in enumerate(sources):
                            st.markdown(f"**Source {i+1}:**")
                            content = doc.page_content
                            if len(content) > 500:
                                content = content[:500] + "..."
                            st.text(content)
                            if i < len(sources) - 1:
                                st.markdown("---")
            else:
                st.error("Failed to generate answer. Please try again.")

else:
    st.warning("⚠️ System not loaded. Please check the sidebar for status.")

# Instructions
st.markdown("---")
st.markdown("### 📋 Setup Instructions")

with st.expander("🔧 If you're having issues, follow these steps:"):
    st.markdown("""
    **1. Make sure Ollama is running:**
    ```bash
    ollama serve
    ```
    
    **2. Install the required model:**
    ```bash
    ollama pull llama3.2:latest
    ```
    
    **3. Check if your PDF file exists:**
    - Make sure `govt_schemes_100_dataset.pdf` is in the same folder as this script
    
    **4. If you get import errors:**
    ```bash
    pip install langchain langchain-community langchain-text-splitters langchain-ollama langchain-chroma chromadb ollama streamlit
    ```
    
    **5. If Streamlit crashes on startup:**
    - Try running: `pip uninstall torch torchvision torchaudio`
    - Then: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu`
    """)

# Footer
st.markdown("---")
st.markdown("*This AI assistant provides information about government schemes. Always verify details with official sources.*")