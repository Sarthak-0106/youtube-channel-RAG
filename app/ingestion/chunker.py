from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text, metadata):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)

    docs = []
    for chunk in chunks:
        docs.append({
            "content": chunk,
            "metadata": metadata
        })

    return docs