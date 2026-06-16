from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains.retrieval import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from app.core.config import settings
from app.ingestion.pipeline import IngestionPipeline

class RAGEngine:
    def __init__(self, pipeline: IngestionPipeline):
        self.pipeline = pipeline
        self.llm = self._get_llm()
        
        system_prompt = (
            "You are an assistant for question-answering tasks. "
            "Use the following pieces of retrieved context to answer the question. "
            "If you don't know the answer, say that you don't know. "
            "Use three sentences maximum and keep the answer concise."
            "\n\n"
            "{context}"
        )
        
        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{input}"),
            ]
        )
        
        self.question_answer_chain = create_stuff_documents_chain(self.llm, self.prompt)
        self.rag_chain = create_retrieval_chain(self.pipeline.get_retriever(), self.question_answer_chain)

    def _get_llm(self):
        if settings.GOOGLE_API_KEY:
            # Using a stable alias from the available list
            return ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=settings.GOOGLE_API_KEY)
        else:
            raise ValueError("No API Key found for LLM (Google API Key is required)")

    def query(self, user_input: str):
        response = self.rag_chain.invoke({"input": user_input})
        return response
