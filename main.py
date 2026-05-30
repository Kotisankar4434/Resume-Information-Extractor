from extractor import extract_resume_info

resume_text = """
Name : Koti Sankar

Email : koti02@gmail.com

Phone : 1234567890

Experience : 2 years

Skills : Python, C, SQL
"""

result = extract_resume_info(resume_text)

print("Extracted Information:\n")
print(result)