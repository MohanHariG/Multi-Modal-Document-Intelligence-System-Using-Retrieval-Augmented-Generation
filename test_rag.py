from rag.qa_chain import QAChain

qa = QAChain()

question = "What are the key risks to Qatar’s economic outlook?"
result = qa.answer(question)

print("\nANSWER:\n", result["answer"])
print("\nSOURCES:\n", result["sources"])
