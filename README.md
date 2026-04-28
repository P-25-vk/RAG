# 🏛️ Smart Government Schemes AI Assistant

A powerful RAG (Retrieval-Augmented Generation) application that helps users discover and understand government schemes using AI-powered document retrieval and natural language processing.

## 🌟 Features

- **RAG Implementation**: Advanced document retrieval using ChromaDB and Ollama embeddings
- **AI-Powered Responses**: Context-aware answers using Llama 3.2 model
- **PDF Document Processing**: Intelligent chunking and indexing of government schemes data
- **Interactive Web Interface**: User-friendly Streamlit application
- **Vector Database**: Persistent storage with ChromaDB for fast similarity search
- **Real-time Processing**: Instant responses with caching for improved performance

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   User Query    │───▶│   Streamlit UI   │───▶│  RAG Pipeline   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                                                         ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│  AI Response    │◀───│  Ollama LLM      │◀───│  ChromaDB       │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                                                         ▼
                                               ┌─────────────────┐
                                               │ PDF Documents   │
                                               └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Ollama installed and running
- Git

### Installation

1. **Clone the repository:**
```bash
git clone <your-repository-url>
cd smart-government-schemes-ai
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

**Alternative: Use the setup script (recommended):**
```bash
python setup.py
```
This will automatically install dependencies and check your system setup.

4. **Setup Ollama:**
```bash
# Start Ollama service
ollama serve

# Pull the required model (in another terminal)
ollama pull llama3.2:latest
```

5. **Run the application:**
```bash
streamlit run main_fixed.py
```

6. **Validate your setup (optional):**
```bash
python validate_project.py
```

7. **Open your browser:**
Navigate to `http://localhost:8501`

## 📁 Project Structure

```
smart-government-schemes-ai/
├── main_fixed.py              # Main Streamlit application (primary)
├── main.py                    # Alternative simple version
├── setup.py                   # Automated setup script
├── validate_project.py        # Project validation for submission
├── govt_schemes_100_dataset.pdf # Government schemes dataset
├── requirements.txt           # Python dependencies
├── README.md                 # Project documentation
├── LICENSE                   # MIT License
├── .gitignore               # Git ignore rules
├── chroma_db/               # Vector database (auto-generated)
└── venv/                    # Virtual environment (not tracked)
```

## 🔧 Usage

1. **Start the application** using the command above
2. **Enter your question** about government schemes in the text input
3. **Click "Get Answer"** to receive AI-powered responses
4. **View source documents** in the expandable section to see retrieved context

### Example Queries

- "What education schemes are available for students?"
- "How can farmers benefit from government programs?"
- "What are the eligibility criteria for housing schemes?"
- "Tell me about healthcare benefits for senior citizens"

## 🛠️ Technical Implementation

### RAG Pipeline

1. **Document Loading**: PDF documents are loaded using LangChain's PyPDFLoader
2. **Text Chunking**: Documents are split into manageable chunks (5000 chars with 1500 overlap)
3. **Embedding Generation**: Ollama embeddings create vector representations
4. **Vector Storage**: ChromaDB stores embeddings for fast similarity search
5. **Query Processing**: User queries are embedded and matched against stored vectors
6. **Context Retrieval**: Top-k most relevant chunks are retrieved
7. **Response Generation**: Ollama LLM generates contextual responses

### Key Technologies

- **LangChain**: Document processing and RAG orchestration
- **ChromaDB**: Vector database for similarity search
- **Ollama**: Local LLM inference (Llama 3.2)
- **Streamlit**: Web application framework
- **PyPDF**: PDF document processing

## 📊 Performance Features

- **Caching**: Streamlit caching for vectorstore loading
- **Persistent Storage**: ChromaDB maintains embeddings across sessions
- **Optimized Chunking**: Balanced chunk sizes for optimal retrieval
- **Error Handling**: Robust error handling and user feedback

## 🔍 System Requirements

- **RAM**: Minimum 8GB (16GB recommended for better performance)
- **Storage**: 2GB free space for models and data
- **CPU**: Multi-core processor recommended
- **Internet**: Required for initial model download

## 🐛 Troubleshooting

### Common Issues

1. **Ollama not running:**
```bash
ollama serve
```

2. **Model not found:**
```bash
ollama pull llama3.2:latest
```

3. **Import errors:**
```bash
pip install -r requirements.txt
```

4. **Port conflicts:**
```bash
streamlit run main_fixed.py --server.port 8502
```

### Debug Mode

Run the debug version to check system status:
```bash
streamlit run main_debug.py
```

## 📈 Future Enhancements

- [ ] Multi-document support
- [ ] Advanced filtering and search
- [ ] User authentication
- [ ] API endpoints
- [ ] Mobile-responsive design
- [ ] Multi-language support

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangChain** for the RAG framework
- **Ollama** for local LLM inference
- **ChromaDB** for vector storage
- **Streamlit** for the web interface

## 📞 Support

For support and questions:
- Create an issue in this repository
- Check the troubleshooting section above
- Review the debug output from `main_debug.py`

---

**⭐ If you find this project helpful, please give it a star!**