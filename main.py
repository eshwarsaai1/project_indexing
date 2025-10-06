from vector_store import VectorStore
from embedding_manager import EmbeddingManager
from rag_retriver import RAGRetriever
from utils import process_page_markup, process_variables_JSON, describe_variable, describe_widget
import pages
import json

embedding_manager = EmbeddingManager()

vectorstore=VectorStore()

retriver = RAGRetriever(embedding_manager=embedding_manager, vector_store=vectorstore)



# all_variable_documents = process_variables_JSON("Main", "WMPRJ567319876543456213", pages.variables)
# # all_markup_documents = process_page_markup("Main", "WMPRJ567319876543456213", pages.markup)
# # print(all_variable_documents)
# # print(all_markup_documents)


# variable_descriptions = [ describe_variable(json.loads(doc.page_content)) for doc in all_variable_documents]

# print(variable_descriptions)

# ## Generate the Embeddings
# variable_embeddings=embedding_manager.generate_embeddings(variable_descriptions)

# ##store int he vector dtaabase
# vectorstore.add_documents(all_variable_documents,variable_embeddings)






# markup_descriptions = [describe_widget(json.loads(doc.page_content)) for doc in all_markup_documents]
# print(markup_descriptions)

# ## Generate the Embeddings
# markup_embeddings=embedding_manager.generate_embeddings(markup_descriptions)

# ##store int he vector dtaabase
# vectorstore.add_documents(all_markup_documents,markup_embeddings)

query = "employeeData"


results = retriver.retrieve(query=query, metadata_filter= {"page_name": "Main", "file_type": "json", "chunk_type": "variable"})


# vectorstore.update_documents({"project_id": "WMPRJ567319876543456213", "page_name": "Main", "file_type": "json", "chunk_type": "variable"}, all_variable_documents, variable_embeddings)

print(results)