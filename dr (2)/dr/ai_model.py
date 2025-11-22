import google.generativeai as genai
prompt = input("Enter your prompt: ")
genai.configure(api_key="AIzaSyA2p6ykjfK4ebvdqKseE73J2zOp10I9RBo")
model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content(prompt)
print(response.text)