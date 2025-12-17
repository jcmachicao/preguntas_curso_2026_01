import os
import gradio as gr
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def chat(message, history):
    if not message:
        return history

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful educational chatbot."},
            *history,
            {"role": "user", "content": message}
        ],
        max_tokens=200
    )

    reply = response.choices[0].message.content

    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": reply})

    return history

with gr.Blocks() as demo:
    gr.Markdown("# 🧠 Learning Chatbot (MVP)")
    chatbot = gr.Chatbot(type="messages")
    msg = gr.Textbox(label="Your message")
    clear = gr.Button("Clear")

    state = gr.State([])

    msg.submit(chat, [msg, state], state)
    clear.click(lambda: [], None, state)

demo.launch(server_name="0.0.0.0", server_port=7860)
