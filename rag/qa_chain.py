from rag.retriever import Retriever
import re

class QAChain:
    def __init__(self, top_k=5):
        self.retriever = Retriever(top_k=top_k)

    def _clean_text(self, text: str) -> str:
        """
        Clean formatting artifacts from retrieved chunks
        """
        text = re.sub(r"\s+", " ", text)   # normalize spaces
        text = text.replace(" - ", "-")
        return text.strip()

    def answer(self, question: str) -> dict:
        retrieved_chunks = self.retriever.retrieve(question)

        answer_parts = []
        sources = set()

        for chunk in retrieved_chunks:
            content = self._clean_text(chunk["content"])

            # Avoid very short / meaningless fragments
            if len(content.split()) < 8:
                continue

            answer_parts.append(content)
            sources.add(chunk["metadata"]["source"])

        if not answer_parts:
            return {
                "answer": "The provided documents do not contain enough information to answer this question.",
                "sources": [],
                "contexts": retrieved_chunks
            }

        # Combine top relevant chunks into a readable paragraph
        answer = " ".join(answer_parts[:3])

        return {
            "answer": answer,
            "sources": sorted(list(sources)),
            "contexts": retrieved_chunks
        }
