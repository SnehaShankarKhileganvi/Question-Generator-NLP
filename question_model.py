
from transformers import pipeline

print("Loading NLP Question Generation Model...")

question_generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

def generate_questions(context, answer):
    highlighted_context = context.replace(
        answer,
        "<hl> " + answer + " <hl>",
        1
    )

    input_text = "generate question: " + highlighted_context

    result = question_generator(
        input_text,
        max_length=128,
        num_beams=4
    )

    return result[0]["generated_text"]


if __name__ == "__main__":

    context = "Python is a high-level programming language created by Guido van Rossum."

    answer = "Guido van Rossum"

    question = generate_questions(context, answer)

    print("\nInput Text:")
    print(context)

    print("\nGenerated Question:")
    print(question)
