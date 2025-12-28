from langchain.text_splitter import RecursiveCharacterTextSplitter

def chunk_sections(sections):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    docs = []
    for section in sections:
        chunks = splitter.split_text(section.content)
        for chunk in chunks:
            docs.append({
                "text": chunk,
                "section": section.section_name
            })

    return docs
