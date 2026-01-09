import gradio as gr
import random
import time

BOT_CHOICES = ["How are you?", "I love you", "I'm very hungry"]

def respond(message, history):
    history = history or []
    history.append({"role": "user", "content": message})

    bot_message = random.choice(BOT_CHOICES)

    # assistant 메시지 자리 만들기
    history.append({"role": "assistant", "content": ""})

    # 한 글자씩 채우면서 yield
    for ch in bot_message:
        history[-1]["content"] += ch
        time.sleep(0.05)
        yield "", history

with gr.Blocks() as demo:
    chatbot = gr.Chatbot(layout="panel")
    msg = gr.Textbox(placeholder="Type a message and press Enter...")
    clear = gr.ClearButton([msg, chatbot])

    msg.submit(respond, [msg, chatbot], [msg, chatbot])

demo.queue()   # ✅ 스트리밍/제너레이터 사용 시 권장
demo.launch()
