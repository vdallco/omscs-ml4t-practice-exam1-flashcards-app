import PyPDF2
import re
import json

def parse_pdf_questions(pdf_path):
    """
    Parse questions from a PDF file and extract structured data.
    """
    questions = []
    
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        
        for page_num, page in enumerate(pdf_reader.pages):
            text = page.extract_text()
            
            # Split text into lines and clean up
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            
            # Parse questions from the page
            page_questions = extract_questions_from_text('\n'.join(lines))
            questions.extend(page_questions)
    
    return questions

def extract_questions_from_text(text):
    """
    Extract individual questions from text using regex patterns.
    """
    questions = []
    
    # Pattern to match: Question X: ... A) ... B) ... C) ... D) ... Correct answer: X
    pattern = r'Question\s+(\d+):\s*(.*?)\s*A\)\s*(.*?)\s*B\)\s*(.*?)\s*C\)\s*(.*?)\s*D\)\s*(.*?)\s*Correct\s+answer:\s*([A-D])'
    
    matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)
    
    for match in matches:
        question_num, question_text, option_a, option_b, option_c, option_d, correct_answer = match
        
        # Clean up text (remove extra whitespace, newlines)
        question_text = re.sub(r'\s+', ' ', question_text).strip()
        option_a = re.sub(r'\s+', ' ', option_a).strip()
        option_b = re.sub(r'\s+', ' ', option_b).strip()
        option_c = re.sub(r'\s+', ' ', option_c).strip()
        option_d = re.sub(r'\s+', ' ', option_d).strip()
        
        question_data = {
            "id": int(question_num),
            "question": question_text,
            "options": {
                "A": option_a,
                "B": option_b,
                "C": option_c,
                "D": option_d
            },
            "correct_answer": correct_answer.upper()
        }
        
        questions.append(question_data)
    
    return questions

def save_questions_to_json(questions, output_path):
    """
    Save extracted questions to a JSON file.
    """
    with open(output_path, 'w', encoding='utf-8') as file:
        json.dump(questions, file, indent=2, ensure_ascii=False)
    
    print(f"Saved {len(questions)} questions to {output_path}")

# Alternative parser for more complex layouts
def extract_questions_alternative_method(text):
    """
    Alternative parsing method for complex PDF layouts.
    """
    questions = []
    
    # Split by "Question" to get individual question blocks
    question_blocks = re.split(r'Question\s+\d+:', text)[1:]  # Skip first empty element
    
    for i, block in enumerate(question_blocks, 1):
        # Extract question text (everything before option A)
        question_match = re.search(r'^(.*?)A\)', block, re.DOTALL)
        if not question_match:
            continue
            
        question_text = question_match.group(1).strip()
        
        # Extract options A, B, C, D
        options = {}
        option_pattern = r'([A-D])\)\s*(.*?)(?=[A-D]\)|Correct\s+answer:|$)'
        option_matches = re.findall(option_pattern, block, re.DOTALL)
        
        for letter, option_text in option_matches:
            options[letter] = re.sub(r'\s+', ' ', option_text).strip()
        
        # Extract correct answer
        answer_match = re.search(r'Correct\s+answer:\s*([A-D])', block, re.IGNORECASE)
        if not answer_match:
            continue
            
        correct_answer = answer_match.group(1).upper()
        
        if len(options) == 4:  # Only add if we have all 4 options
            question_data = {
                "id": i,
                "question": question_text,
                "options": options,
                "correct_answer": correct_answer
            }
            questions.append(question_data)
    
    return questions

# Usage example
if __name__ == "__main__":
    # Replace with your PDF file path
    pdf_path = "questions.pdf"
    output_path = "questions.json"
    
    try:
        # Try main parsing method
        questions = parse_pdf_questions(pdf_path)
        
        # If few questions found, try alternative method
        if len(questions) < 5:
            print("Trying alternative parsing method...")
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                full_text = ""
                for page in pdf_reader.pages:
                    full_text += page.extract_text() + "\n"
                
                questions = extract_questions_alternative_method(full_text)
        
        # Save to JSON file
        save_questions_to_json(questions, output_path)
        
        # Print sample question for verification
        if questions:
            print("\nSample question:")
            sample = questions[0]
            print(f"Question: {sample['question']}")
            print(f"A) {sample['options']['A']}")
            print(f"B) {sample['options']['B']}")
            print(f"C) {sample['options']['C']}")
            print(f"D) {sample['options']['D']}")
            print(f"Correct Answer: {sample['correct_answer']}")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have PyPDF2 installed: pip install PyPDF2")