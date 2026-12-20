# Quiz Generator

A command-line tool that turns study notes into a multiple-choice quiz using the Gemini API. Paste in your notes, and it generates questions with answer options and explanations, then runs the quiz in your terminal and scores you.

## How it works

1. Your study notes are placed inside `<notes>` tags in a prompt, so the model treats them as source material and not as instructions.
2. The prompt asks Gemini to write a quiz based only on those notes.
3. The reply is requested as structured JSON matching a Pydantic schema (`Quiz` holds a title and a list of `QuizQuestion` objects, each with a question, four options, a correct answer, and an explanation).
4. The JSON is parsed and validated into Python objects.
5. The quiz runs in the terminal. Your input is cleaned and validated (only A, B, C or D is accepted), and your score is shown at the end.

## Requirements

- Python 3.9 or newer
- A Gemini API key from [Google AI Studio](https://aistudio.google.com)

## Setup

Install the dependencies:

```
pip install -U google-genai pydantic
```

Set your API key as an environment variable. The script reads it from there, so the key is never stored in the code.

PowerShell:

```
$env:GEMINI_API_KEY="your_key_here"
```

macOS / Linux:

```
export GEMINI_API_KEY="your_key_here"
```

The variable lasts only for the current terminal session. Never commit your key to the repository.

## Usage

```
python quiz_generator.py
```

To quiz yourself on different material, replace the text in the `study_notes` variable in `quiz_generator.py`. To change the number of questions, edit the prompt (it currently asks for 3).

## Example run

```
Quiz Title: Gradient Descent Quiz

Question 1: How must the parameters w and b be updated during each iteration of gradient descent?

A. Sequentially, using the newly computed value of w to compute b
B. Simultaneously, using the old values of w and b
C. Randomly, depending on the gradient magnitude
D. Alternately, updating only one parameter per iteration

Enter your answer (A, B, C, or D): b

Correct!

Explanation: The updates must be made simultaneously, meaning that the new values of w and b are computed using the old values of w and b.

Question 2: What happens if the learning rate alpha is set too large?

A. Convergence is extremely slow
B. The gradient becomes zero immediately
C. The updates can overshoot the minimum and fail to converge
D. The cost function will continually decrease at a faster rate

Enter your answer (A, B, C, or D): a

Incorrect. The correct answer is C.

Explanation: If alpha is too large, the updates can overshoot the minimum and fail to converge.

Question 3: What does it indicate if the cost function increases with an iteration?

A. The algorithm has successfully converged to a minimum
B. The learning rate is too small and needs to be increased
C. The gradient has reached zero
D. The learning rate is too high and the algorithm is diverging or there is a bug

Enter your answer (A, B, C, or D): d

Correct!

Explanation: If the cost function increases, it indicates that the learning rate is too high and the algorithm is diverging or there is a bug in the code.

You did a good job! Keep practicing!
Your final score is 2/3.
```

## Tech used

- Python
- Gemini API via the `google-genai` library
- Pydantic for schema definition and validation

## Possible improvements

- Load notes from a `.txt` file instead of a variable in the code
- Let the user choose the number of questions
- Save quiz results to a file

## Reason to make this

It can help you revise what you have studied by quizzing you on that topic.