import gradio as gr
import random
import time

def respond(message, history):
    bot_message = random.choice(["How are you?", "I love you", "I'm very hungry"])
    history = history or []
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": bot_message})
    time.sleep(1)
    return "", history

with gr.Blocks() as demo:
    chatbot = gr.Chatbot()  # ✅ type 인자 없음 (6.2.0)
    msg = gr.Textbox()
    clear = gr.ClearButton([msg, chatbot])

    msg.submit(respond, [msg, chatbot], [msg, chatbot])

demo.launch()
