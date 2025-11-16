# QA Copilot

A QA test generation tool that leverages vision AI and vector embeddings to analyze UI screenshots and enable natural language search for UI components.

## Overview

QA Copilot is designed to help QA engineers by:
- Parsing UI screenshots to extract structured information about UI components
- Storing UI screens with vector embeddings for semantic search
- Enabling natural language queries to find relevant UI screens
- Supporting multiple document formats for test documentation

## Features

### UI Screen Analysis
- **Vision AI Parsing**: Uses Google Gemini (gemini-2.5-flash) to analyze UI screenshots and extract:
  - Screen name and purpose
  - All visible UI components (buttons, inputs, modals, etc.)
  - Possible user actions
  - User flows and interaction patterns

- **Vector Embeddings**: Generates 768-dimensional embeddings using:
  - **Vision embeddings**: ViT (Vision Transformer) for image content
  - **Text embeddings**: MPNet for natural language queries

### Document Ingestion
Supports parsing of multiple document formats:
- PDF (`.pdf`)
- Word Documents (`.docx`)
- Markdown (`.md`)
- PowerPoint (`.pptx`)
- Excel (`.xlsx`)
- Images (`.png`, `.jpg`, `.jpeg`)

### Vector Search
- Stores UI screens in a Qdrant vector database
- Enables semantic search using natural language queries
- Returns ranked results based on cosine similarity

## Project Structure

```
qa-copilot/
├── cli.py                      # Main CLI application
├── ingest/
│   ├── ingest.py              # Document ingestion router
│   └── parsers/               # Format-specific parsers
│       ├── pdf_parser.py
│       ├── docx_parser.py
│       ├── md_parser.py
│       ├── pptx_parser.py
│       ├── xlsx_parser.py
│       └── image_parser.py    # UI image parsing with vision AI
├── llm/
│   ├── vision_embeddings.py   # Vision transformer embeddings (ViT)
│   ├── vision_ui_parser.py    # Gemini-based UI analysis
│   └── text_embedding.py      # Text embeddings (MPNet)
├── vectorstore/
│   └── store.py               # Qdrant vector database operations
└── docs/
    └── ui/                    # UI screenshots for ingestion
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd qa-copilot
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install google-generativeai==0.8.5 \
    sentence-transformers==5.1.2 \
    qdrant-client==1.15.1 \
    transformers==4.57.1 \
    torch==2.9.1 \
    typer==0.20.0 \
    python-docx==1.2.0 \
    python-pptx==1.0.2 \
    Pillow
```

4. Configure your Gemini API key in `llm/vision_ui_parser.py`:
```python
genai.configure(api_key="YOUR_API_KEY")
```

## Usage

### CLI Commands

#### Ingest UI Screenshots
Parse and store UI screenshots from the `docs/ui/` directory:
```bash
python cli.py ingest-ui
```

This command:
- Processes all images in `docs/ui/`
- Analyzes each screenshot with Gemini AI
- Generates vision embeddings
- Stores structured UI data in the vector database

#### Search UI Screens
Search for UI screens using natural language:
```bash
python cli.py search-ui "login screen"
python cli.py search-ui "phone number input" --limit 3
```

Returns ranked results with:
- Similarity score
- File path
- Structured UI JSON (components, actions, notes)

#### Clear Database
Remove all stored UI screens:
```bash
python cli.py clear-db
```

#### Ingest Documents (Testing)
Test document parsing:
```bash
python cli.py ingest-docs
```

### Example Output

```bash
$ python cli.py search-ui "login screen"

Top 5 results for: 'login screen'

-----
Score: 0.019123500380261834
Path: docs/ui/login_otp_input.png
UI JSON:
{
  "screen_name": "SMS Verification Modal",
  "purpose": "To verify a user's phone number by requiring them to enter a 4-digit code sent via SMS",
  "components": [
    {"type": "Modal", "label": "Verification Dialog", "details": "..."},
    {"type": "Input Field", "label": "Code Input 1", "details": "..."},
    ...
  ],
  "user_actions": [
    "Enter a digit into each of the four code input fields",
    "Tap the 'Next' button to proceed",
    ...
  ],
  "notes": "The timer suggests a resend action is available after countdown"
}
-----
```

## Technical Details

### Vision AI Pipeline
1. **Image Processing**: UI screenshots are loaded and preprocessed
2. **Vision Embedding**: ViT model generates 768-dim embeddings
3. **Structured Parsing**: Gemini AI extracts UI components and actions
4. **Storage**: Both embedding and structured data stored in Qdrant

### Text Embedding Pipeline
1. **Query Processing**: Natural language queries are embedded using MPNet
2. **Vector Search**: Qdrant performs cosine similarity search
3. **Results Ranking**: Top-k results returned by relevance score

### Database Schema
Each UI screen is stored as a point in Qdrant with:
- **ID**: MD5 hash of filepath (ensures consistency across runs)
- **Vector**: 768-dimensional embedding from ViT
- **Payload**:
  - `path`: Original file path
  - `ui_json`: Structured UI analysis from Gemini

## Dependencies

- **google-generativeai**: Gemini AI for vision-based UI analysis
- **sentence-transformers**: MPNet for text embeddings
- **transformers**: ViT for vision embeddings
- **torch**: PyTorch backend for transformers
- **qdrant-client**: Vector database for semantic search
- **typer**: CLI framework
- **Pillow**: Image processing
- **python-docx**: Word document parsing
- **python-pptx**: PowerPoint parsing

## Configuration

### Gemini API
Update the API key in `llm/vision_ui_parser.py`:
```python
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

### Vector Database
The Qdrant database is stored locally at `vectorstore/qdrant_db/`. To change the location, update `vectorstore/store.py`:
```python
client = QdrantClient(path="your/custom/path")
```

### Embedding Models
To change the embedding models, update:
- Vision embeddings in `llm/vision_embeddings.py`
- Text embeddings in `llm/text_embedding.py`

Note: Ensure both models output 768-dimensional vectors for compatibility.

## Limitations

- Currently only supports PNG and JPG image formats for UI ingestion
- Requires Gemini API key for UI analysis
- Vector database is local-only (no distributed setup)
- Document ingestion commands are for testing only

## Future Enhancements

- [ ] Add test case generation from UI screens
- [ ] Support for video/GIF UI walkthroughs
- [ ] Integration with test frameworks
- [ ] Export capabilities for test plans
- [ ] Batch processing improvements
- [ ] Web interface for search and visualization

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]
