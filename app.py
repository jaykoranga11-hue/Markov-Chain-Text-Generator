
import random
import gradio as gr

from collections import defaultdict


training_text = """
Artificial intelligence is transforming the world.
Artificial intelligence helps machines perform intelligent tasks.
Machine learning is a branch of artificial intelligence.
Machine learning allows computers to learn from data.
Deep learning uses neural networks to learn complex patterns.
Technology is changing the way people live and work.
Python is a popular programming language for artificial intelligence.
Data science helps extract useful information from data.
Generative artificial intelligence can create text and images.
Computer science is the study of computers and computational systems.
Artificial intelligence is used in healthcare education and automation.
Machine learning models learn patterns from training data.
"""


def build_markov_chain(text):

    words = text.split()

    markov_chain = defaultdict(list)

    for i in range(len(words) - 1):

        current_word = words[i]

        next_word = words[i + 1]

        markov_chain[current_word].append(next_word)

    return markov_chain


markov_model = build_markov_chain(training_text)


def generate_text(start_word, length=30):

    if start_word not in markov_model:

        return "Start word not found in the Markov Chain model."

    current_word = start_word

    generated_words = [current_word]

    for _ in range(int(length) - 1):

        possible_words = markov_model.get(current_word)

        if not possible_words:
            break

        next_word = random.choice(possible_words)

        generated_words.append(next_word)

        current_word = next_word

    return " ".join(generated_words)


demo = gr.Interface(

    fn=generate_text,

    inputs=[
        gr.Textbox(
            label="Start Word",
            placeholder="Enter a starting word..."
        ),

        gr.Slider(
            minimum=5,
            maximum=100,
            value=30,
            step=1,
            label="Text Length"
        )
    ],

    outputs=gr.Textbox(
        label="Generated Text"
    ),

    title="📝 Markov Chain Text Generator",

    description="Generate text using a word-based Markov Chain statistical model.",

    examples=[
        ["Artificial", 30],
        ["Machine", 30],
        ["Deep", 25],
        ["Technology", 20],
        ["Python", 25]
    ]
)


if __name__ == "__main__":

    demo.launch()
