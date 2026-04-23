import google.generativeai as genai


genai.configure(api_key="AIzaSyAxKHcF1twTEQawmW6SG9QL8vlExyknu7w")
model = genai.GenerativeModel('gemini-2.5-flash')


def get_ai_response(question:str,notes:list):
    context = " ".join([item for sublist in notes for item in sublist])
    prompt =f""" You are a helpful assistant. 
    Use the following retrieved notes to answer the user's question.
    If the answer isn't in the notes, say you don't know.
    
    NOTES: {context}
    QUESTION: {question}"""
    
    response =model.generate_content(prompt)
    return response.text