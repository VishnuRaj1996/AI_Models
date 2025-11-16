# 🧠 AI-Powered Financial Insights RAG Agent

This project is a **Retrieval-Augmented Generation (RAG) system** built to analyze 
**company conference call transcripts**, extract financial insights, and provide 
industry-level intelligence using a **web-search fallback**. 

It is specifically designed for financial analysts, equity research teams, 
and valuation professionals.

---

## 🚀 Key Features

### 1. 📄 Conference Call Intelligence
Upload any company’s ConCall (PDF), and the system:
- Extracts text
- Generates embeddings
- Stores vectors in FAISS
- Retrieves relevant management commentary

### 2. 🌐 Web Search Fallback
If the transcript doesn’t contain the answer:
- Web search is triggered automatically
- Retrieves industry outlook, peer benchmarks, growth rates
- Synthesizes into a clean financial summary

### 3. 🤖 Powered by Gemini
The reasoning engine uses **Google Gemini** to produce:
- Management commentary summaries  
- Market viewpoints  
- Peer comparison  
- Margin / sales / EBIT insights  

### 4. 📊 Investment-Oriented Outputs
Designed for valuation use cases:
- Revenue outlook
- Margin trends
- CapEx guidance
- Working capital cycle
- Industry tailwinds/headwinds

---

## 📁 Project Structure

