import streamlit as st
import os
import json
from src.embeddings import LocalEmbedder
from src.store import EmbeddingStore
from src.agent import KnowledgeBaseAgent
from src.chunking import RecursiveChunker, FixedSizeChunker, SentenceChunker
from src.models import Document

# 1. Cấu hình giao diện trang web
st.set_page_config(page_title="RAG Demo App", page_icon="🤖", layout="wide")
st.title("🤖 Trợ lý ảo RAG (Local Embeddings)")

# 2. Khởi tạo hệ thống
@st.cache_resource
def init_store():
    from dotenv import load_dotenv
    from openai import OpenAI
    
    load_dotenv(r"D:\AI20K\Day 7\.env")
    
    client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url=os.getenv("DASHSCOPE_BASE_URL")
    )
    llm_model = os.getenv("TRAVEL_AGENT_MODEL", "qwen-max")

    embedder = LocalEmbedder(model_name=r"D:\AI20K\models\all-MiniLM-L6-v2")
    store = EmbeddingStore(collection_name="demo_docs", embedding_fn=embedder)
    
    return client, llm_model, store

client, llm_model, store = init_store()

# Hàm gọi LLM thực tế
def real_llm(prompt: str) -> str:
    try:
        with open(r"D:\AI20K\Day 7\Day-07-Lab-Data-Foundations\system_prompt.txt", "r", encoding="utf-8") as f:
            sys_prompt = f.read()
    except FileNotFoundError:
        sys_prompt = "Bạn là một trợ lý ảo RAG."

    api_messages = [{"role": "system", "content": sys_prompt}]
    
    if "messages" in st.session_state and len(st.session_state.messages) > 0:
        history = st.session_state.messages[:-1]
        for msg in history:
            api_messages.append({"role": msg["role"], "content": msg["content"]})
            
    api_messages.append({"role": "user", "content": prompt})

    # Lưu lại nguyên văn trace (để hiển thị lên UI)
    st.session_state.last_trace = api_messages

    response = client.chat.completions.create(
        model=llm_model,
        messages=api_messages,
        temperature=0.3
    )
    return response.choices[0].message.content

agent = KnowledgeBaseAgent(store=store, llm_fn=real_llm)

if "processed_files" not in st.session_state:
    st.session_state.processed_files = []

# 3. Thanh bên lề (Sidebar) - Quản lý Settings
with st.sidebar:
    st.header("⚙️ 1. Cấu hình Chunking")
    chunk_strategy = st.selectbox("Chiến lược cắt văn bản", ["Recursive Character", "Fixed Size", "Sentence"])
    
    if chunk_strategy in ["Recursive Character", "Fixed Size"]:
        chunk_size = st.slider("Chunk Size (Ký tự)", min_value=100, max_value=2000, value=500, step=50)
    else:
        max_sentences = st.slider("Max Sentences (Số câu / Chunk)", min_value=1, max_value=20, value=3, step=1)
        
    st.header("🔎 2. Cấu hình Tìm kiếm (Retrieval)")
    top_k = st.slider("Top K (Số lượng chunk trích xuất)", min_value=1, max_value=10, value=3, step=1)
    score_threshold = st.slider("Score Threshold (Ngưỡng hiển thị nguồn)", min_value=0.0, max_value=1.0, value=0.0, step=0.05)

    st.header("📂 3. Nạp dữ liệu")
    uploaded_files = st.file_uploader("Tải file Markdown", type=["md"], accept_multiple_files=True)
    
    if st.button("Xử lý & Đưa vào Database"):
        if uploaded_files:
            with st.spinner("Đang cắt văn bản (chunking) và mã hóa (embedding)..."):
                try:
                    store._client.delete_collection(store._collection_name)
                    store._collection = store._client.create_collection(store._collection_name)
                except Exception:
                    pass
                
                # Tùy biến thuật toán Chunking dựa vào Settings
                if chunk_strategy == "Recursive Character":
                    chunker = RecursiveChunker(chunk_size=chunk_size)
                elif chunk_strategy == "Fixed Size":
                    chunker = FixedSizeChunker(chunk_size=chunk_size)
                else:
                    chunker = SentenceChunker(max_sentences=max_sentences)
                
                all_docs = []
                st.session_state.processed_files = [] 
                
                for file in uploaded_files:
                    content = file.read().decode("utf-8")
                    chunks = chunker.chunk(content)
                    
                    st.session_state.processed_files.append({
                        "name": file.name,
                        "content": content,
                        "chunks": chunks
                    })
                    
                    for i, chunk_text in enumerate(chunks):
                        doc_id = f"{file.name}_{i}"
                        doc = Document(id=doc_id, content=chunk_text, metadata={"source": file.name})
                        all_docs.append(doc)
                
                store.add_documents(all_docs)
            st.success(f"Đã nạp thành công {len(all_docs)} chunks bằng thuật toán {chunk_strategy}!")
        else:
            st.warning("Vui lòng tải lên ít nhất 1 file.")
            
    st.divider()
    st.metric(label="Tổng số Chunks trong Vector DB", value=store.get_collection_size())

# 4. Giao diện Đa Màn hình (Tabs)
tab1, tab2 = st.tabs(["💬 Trò chuyện với RAG", "✂️ Phân tích Chunking"])

# --- TAB 1: Chat ---
with tab1:
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
            # Khối hiển thị Nguồn trích dẫn (Có áp dụng Score Threshold Setting)
            if "sources" in msg and msg["sources"]:
                valid_sources = [src for src in msg["sources"] if src.get("score", 0) >= score_threshold]
                if valid_sources:
                    with st.expander(f"📚 Nguồn thông tin (Top {top_k} | Điểm >= {score_threshold:.2f})"):
                        for idx, src in enumerate(valid_sources, 1):
                            source_file = src["metadata"].get("source", "Unknown")
                            chunk_id = src["id"]
                            score = src.get("score", 0)
                            st.markdown(f"**[{idx}] File:** `{source_file}` | **Chunk ID:** `{chunk_id}` | **Độ tin cậy:** `{score:.2f}`")
                            st.text(src["content"])
            
            # Khối hiển thị Retrieval Trace
            if "trace" in msg and msg["trace"]:
                with st.expander("🔍 Retrieval Trace (Dữ liệu gửi lên LLM)"):
                    st.json(msg["trace"])

    if prompt := st.chat_input("Hỏi tôi thông tin gì đó trong tài liệu..."):
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("assistant"):
            with st.spinner("Đang truy xuất Vector DB và suy nghĩ..."):
                # Áp dụng cấu hình Top K động
                retrieved_sources = store.search(prompt, top_k=top_k)
                answer = agent.answer(prompt, top_k=top_k)
                st.markdown(answer)
                
                # Hiển thị Citation
                valid_sources = [src for src in retrieved_sources if src.get("score", 0) >= score_threshold]
                if valid_sources:
                    with st.expander(f"📚 Nguồn thông tin (Top {top_k} | Điểm >= {score_threshold:.2f})"):
                        for idx, src in enumerate(valid_sources, 1):
                            source_file = src["metadata"].get("source", "Unknown")
                            chunk_id = src["id"]
                            score = src.get("score", 0)
                            st.markdown(f"**[{idx}] File:** `{source_file}` | **Chunk ID:** `{chunk_id}` | **Độ tin cậy:** `{score:.2f}`")
                            st.text(src["content"])
                
                # Hiển thị Trace
                trace_data = st.session_state.get("last_trace", [])
                if trace_data:
                    with st.expander("🔍 Retrieval Trace (Dữ liệu gửi lên LLM)"):
                        st.json(trace_data)

        st.session_state.messages.append({
            "role": "assistant", 
            "content": answer,
            "sources": retrieved_sources,
            "trace": trace_data
        })

# --- TAB 2: Phân tích Chunking ---
with tab2:
    st.header("Trực quan hóa quá trình Phân đoạn (Chunking)")
    st.write("Màn hình này cho phép bạn đối chiếu trực tiếp văn bản gốc và các mảnh (chunks) được cắt ra theo chiến lược đang chọn.")
    
    if "processed_files" in st.session_state and len(st.session_state.processed_files) > 0:
        file_names = [f["name"] for f in st.session_state.processed_files]
        selected_file_name = st.selectbox("Chọn file để xem", file_names)
        
        file_data = next(f for f in st.session_state.processed_files if f["name"] == selected_file_name)
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(f"📄 Nội dung gốc")
            with st.container(height=600):
                st.markdown(file_data["content"])
                
        with col2:
            st.subheader(f"🧩 Các Chunks ({len(file_data['chunks'])})")
            with st.container(height=600):
                for idx, chunk_text in enumerate(file_data["chunks"]):
                    with st.expander(f"Chunk #{idx+1} (Kích thước: {len(chunk_text)} ký tự)"):
                        st.text(chunk_text)
    else:
        st.info("Vui lòng tải lên và xử lý file ở thanh bên trái (Sidebar) để xem phân tích Chunking.")
