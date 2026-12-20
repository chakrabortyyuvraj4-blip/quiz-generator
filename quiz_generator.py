from google import genai
from pydantic import BaseModel, Field
from google.genai import types

client = genai.Client()

class QuizQuestion(BaseModel):
    question : str = Field(..., description="The question for which to provide options and a correct answer and explanation.")
    options : list[str] = Field(..., description="A list of options for the question. There will be total of 4 options provided for each question. The format for the first option will be 'A. <option text>', the second option will be 'B. <option text>', the third option will be 'C. <option text>', and the fourth option will be 'D. <option text>'.")
    correct_answer : str = Field(..., description="The correct answer to the question should be one of the options provided : 'A', 'B', 'C', or 'D'.")
    explanation : str = Field(..., description="A brief explanation of the correct answer. The explanation should provide clarity on why the correct answer is correct. Provide additional context if necessary.")

class Quiz(BaseModel):
    title : str = Field(..., description="The title of the quiz.")
    questions : list[QuizQuestion] = Field(..., description="A list of questions for the quiz. Each question will have options, a correct answer, and an explanation.")

study_notes = """
Gradient descent minimizes a cost function J(w, b) by repeatedly
updating the parameters (w and b) in the direction opposite to the gradient.
The update rule is w = w - alpha * dJ/dw and b = b - alpha * dJ/db, where alpha is the learning rate.
The updates must be made simultaneously, meaning that the new values of w and b are computed using the old values of w and b.
If alpha is too small, convergence is slow. If alpha is too large,
the updates can overshoot the minimum and fail to converge.
At a minimum, the gradient is zero, so w and b stop changing.
To determine if the algorithm has converged, we can check if the change in the cost function is below a certain threshold or if the gradient is close to zero.
The cost function will also keep decreasing with each iteration until it reaches a minimum. If the cost function increases, it indicates that the learning rate is too high and the algorithm is diverging or there is a bug in the code.
"""

prompt = f"""
You are a machine learning tutor. Generate a 3-question multiple-choice
quiz based ONLY on the study notes between the <notes> tags below.

<notes>
{study_notes}
</notes>
"""

response = client.models.generate_content(
    model = "gemini-3.5-flash-lite",
    contents=prompt,
    config = types.GenerateContentConfig(
        response_mime_type = "application/json",
        response_schema = Quiz
    )
)

quiz_obj = Quiz.model_validate_json(response.text)

print(f"Quiz Title: {quiz_obj.title}\n")

score = 0

for i, q in enumerate(quiz_obj.questions,start=1):
    print(f"Question {i}: {q.question}\n")
    
    for option in q.options:
        print(option)

    while(True):
        ans = input("\nEnter your answer (A, B, C, or D): ")
        print()
        ans = ans.strip().upper()

        if ans in ['A', 'B', 'C', 'D']:
            break
        else:
            print("Invalid input. Please enter A, B, C, or D.")

    if ans == q.correct_answer.strip().upper()[0]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Incorrect. The correct answer is {q.correct_answer}.\n")

    print(f"Explanation: {q.explanation}\n")

if(score == len(quiz_obj.questions)):
    print("Congratulations! You answered all questions correctly!")
elif(score == 0):
    print("You did not answer any questions correctly. Better luck next time!")
elif(score <len(quiz_obj.questions)):
    print("You did a good job! Keep practicing!")

print(f"Your final score is {score}/{len(quiz_obj.questions)}.")