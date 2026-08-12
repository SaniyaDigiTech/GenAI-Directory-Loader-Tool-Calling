from langchain_community.document_loaders import (
    DirectoryLoader,
    PyPDFLoader,
    TextLoader
)
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, ToolMessage
import os

load_dotenv()
api_key=os.getenv("api_key")

docs = []

# PDF Loader
pdf_loader = DirectoryLoader(
    path=r"C:\Users\saniy\OneDrive\Desktop\GI PROJECT\File_Loader",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)
docs.extend(pdf_loader.load())

#pdf tools
@tool

def search_pdf(que: str):
    """Search relevant information from PDF documents.
    Use tools when the User asking about the syllabuss"""

    result = []

    for i in pdf_loader:

        if question.lower() in i.page_content.lower():
            result.append(i.page_content)

    if result:
        return "\n".join(result)

    return "PDF information not found."


# TXT Loader
text_loader = DirectoryLoader(
    path=r"C:\Users\saniy\OneDrive\Desktop\GI PROJECT\File_Loader",
    glob="*.txt",
    loader_cls=TextLoader
)
docs.extend(text_loader.load())

#Text tools
@tool
def search_text(que: str):
    """Search relevant information from Text documents.
    Use tools whenever the user asking about the command (github/git)"""

    result = []

    for i in text_loader:

        if question.lower() in i.page_content.lower():
            result.append(i.page_content)

    if result:
        return "\n".join(result)

    return "Text information not found."

#llm part
llm = ChatGroq(model="llama-3.3-70b-versatile",temperature=0,api_key=api_key)
#llm binds all the tools 
llm_tool = llm.bind_tools([search_pdf,search_text])

#question
question=input("How can i help you today?")
message=[HumanMessage(content=question)]

response=llm_tool.invoke(message)
print("\nLLM Decided:")
print(response.tool_calls)
message.append(response)

all_tool={
    "search_pdf":search_pdf,
    "search_text":search_text
}

for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        tool_result = all_tool[tool_name].invoke( tool_call["args"] )

        print("\nTool Result:",tool_result)
        message.append( ToolMessage( content=tool_result, tool_call_id=tool_call["id"] ) )
        final_response = llm.invoke(message)
        print("\nFinal Answer:",final_response.content)
   

