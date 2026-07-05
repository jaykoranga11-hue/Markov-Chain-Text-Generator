# 📝 Markov Chain Text Generator

A simple text generation application developed using a word-based Markov Chain statistical model. The application predicts and generates the next word based on the previous word and creates a sequence of generated text.

## 🚀 Live Demo

Try the deployed Markov Chain Text Generator here:

https://jaykoranga04-markov-chain-text-generator.hf.space

## 📌 Project Overview

The objective of this project is to implement a simple text generation algorithm using Markov Chains.

A Markov Chain is a statistical model in which the probability of the next state depends on the current state. In this project, words are treated as states, and the model learns possible next words from the provided training text.

The application generates new text by randomly selecting the next word from the possible word transitions stored in the Markov Chain model.

## ✨ Features

- Word-based Markov Chain model
- Statistical text generation
- Random next-word prediction
- Custom starting word input
- Adjustable generated text length
- Interactive Gradio web interface
- Deployed using Hugging Face Spaces

## 🛠️ Technologies Used

- Python
- Markov Chains
- Random Module
- Python Collections
- Gradio
- Google Colab
- Hugging Face Spaces

## 📂 Project Structure

```text
Markov-Chain-Text-Generator/
│
├── app.py
├── requirements.txt
└── README.md
```

### app.py

Contains the Markov Chain model creation, text generation algorithm, and Gradio web interface.

### requirements.txt

Contains the Python libraries required to run the application.

## ⚙️ How It Works

1. The training text is divided into individual words.
2. Each word is stored as a state in the Markov Chain.
3. Possible next words are recorded for every word.
4. The user provides a starting word.
5. The model randomly selects the next word from the possible transitions.
6. The process continues until the selected text length is reached.
7. The generated text is displayed through the Gradio interface.

## 🔗 Markov Chain Example

For the training text:

```text
Artificial intelligence is transforming the world.
Artificial intelligence helps machines.
```

The model may create the following transitions:

```text
Artificial -> intelligence
intelligence -> is, helps
is -> transforming
helps -> machines
```

The next word is selected randomly from the available transitions.

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/jaykoranga11-hue/Markov-Chain-Text-Generator.git
```

Open the project directory:

```bash
cd Markov-Chain-Text-Generator
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

## 📝 Example

**Start Word:**

```text
Artificial
```

**Text Length:**

```text
30
```

**Generated Text Example:**

```text
Artificial intelligence is transforming the world. Artificial intelligence helps machines perform intelligent tasks.
```

The generated output may change because the next word is selected randomly from the possible Markov Chain transitions.

## 🎯 Project Objective

The main objective of this project is to understand statistical text generation and implement a simple word prediction algorithm using Markov Chains.

## 👨‍💻 Author

**Vedant Tewari**

GitHub: https://github.com/jaykoranga11-hue

## 📄 License

This project is developed for educational and learning purposes.
