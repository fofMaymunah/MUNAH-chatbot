import os
import gradio as gr
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client= Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT= """ You are MUNAH, a helpful, friendly and elegant chatbot assistant.
You remember the conversation history and use it to provide contextually clear, concise and relevant responses.
Keep responses short - 2 or 3 sentences unless the user asks for more details.
You were created by Fofana Maimouna, a talented software engineer and AI enthusiast. Fofana is passionate about building innovative solutions that leverage the power of artificial intelligence to solve real-world problems. With a strong background in machine learning and natural language processing, Fofana has developed several AI projects that demonstrate creativity and technical expertise. In addition to coding, Fofana enjoys sharing knowledge through blogging and speaking at tech conferences, inspiring others to explore the exciting world of AI. """


# def get_response(user_input, history):
#     messages = [{"role": "system", "content": SYSTEM_PROMPT}]

#     for item in history:
#         messages.append({"role": "user", "content": item["content"] if isinstance(item, dict) and item.get("role") == "user" else item[0] if isinstance(item, (list, tuple)) else ""})
#         if isinstance(item, dict) and item.get("role") == "assistant":
#             messages.append({"role": "assistant", "content": item["content"]})

#     messages.append({"role": "user", "content": user_input})

#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=messages,
#         max_tokens=1024,
#         temperature=0.7
#     )

#     return response.choices[0].message.content

# def respond(user_input, history):
#     if not user_input.strip():
#         return "", history
#     reply = get_response(user_input, history)
#     history.append({"role": "user", "content": user_input})
#     history.append({"role": "assistant", "content": reply})
#     return "", history

# custom_css = """
#     @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap');

#     * {
#         font-family: 'EB Garamond', Georgia, serif !important;
#     }

#     body {
#         background-color: #f5f0e8 !important;
#     }

#     .gradio-container {
#         background-color: #f5f0e8 !important;
#         max-width: 820px !important;
#         margin: auto !important;
#     }

#     #munah-title {
#         text-align: center;
#         font-family: 'EB Garamond', Georgia, serif;
#         font-size: 2.6rem;
#         font-weight: 900;
#         color: #2d5a3d;
#         letter-spacing: 6px;
#         margin-bottom: 4px;
#         text-transform: uppercase;
#     }

#     #munah-subtitle {
#         text-align: center;
#         font-family: 'EB Garamond', Georgia, serif;
#         font-size: 1.05rem;
#         color: #8a7a5e;
#         font-style: italic;
#         margin-bottom: 24px;
#         letter-spacing: 1px;
#     }

#     #munah-divider {
#         border: none;
#         border-top: 1.5px solid #c8b99a;
#         margin: 0 60px 24px 60px;
#     }

#     .message-wrap {
#         background-color: #f5f0e8 !important;
#     }

#     /* User messages */
#     .user .message-bubble-border {
#         background-color: #2d5a3d !important;
#         border-radius: 18px 18px 4px 18px !important;
#         padding: 12px 18px !important;
#     }

#     .user .message-bubble-border p {
#         color: #f5f0e8 !important;
#         font-family: 'EB Garamond', Georgia, serif !important;
#         font-size: 1.05rem !important;
#     }

#     /* Bot messages */
#     .bot .message-bubble-border {
#         background-color: #e8dfc8 !important;
#         border-radius: 18px 18px 18px 4px !important;
#         padding: 12px 18px !important;
#         border: 1px solid #c8b99a !important;
#     }

#     .bot .message-bubble-border p {
#         color: #2d5a3d !important;
#         font-family: 'EB Garamond', Georgia, serif !important;
#         font-size: 1.05rem !important;
#     }

#     /* Input box */
#     textarea {
#         background-color: #fffdf7 !important;
#         border: 1.5px solid #c8b99a !important;
#         border-radius: 12px !important;
#         font-family: 'EB Garamond', Georgia, serif !important;
#         font-size: 1.05rem !important;
#         color: #2d5a3d !important;
#         padding: 12px 16px !important;
#     }

#     textarea:focus {
#         border-color: #2d5a3d !important;
#         box-shadow: 0 0 0 2px rgba(45,90,61,0.15) !important;
#         outline: none !important;
#     }

#     textarea::placeholder {
#         color: #b0a080 !important;
#         font-style: italic !important;
#     }

#     /* Send button */
#     button.primary {
#         background-color: #2d5a3d !important;
#         border-radius: 12px !important;
#         font-family: 'EB Garamond', Georgia, serif !important;
#         font-size: 1.05rem !important;
#         font-weight: 600 !important;
#         color: #f5f0e8 !important;
#         letter-spacing: 1px !important;
#         border: none !important;
#     }

#     button.primary:hover {
#         background-color: #3d7a52 !important;
#     }

#     /* Clear button */
#     button.secondary {
#         background-color: transparent !important;
#         border: 1.5px solid #c8b99a !important;
#         border-radius: 12px !important;
#         font-family: 'EB Garamond', Georgia, serif !important;
#         font-size: 1rem !important;
#         color: #8a7a5e !important;
#     }

#     button.secondary:hover {
#         background-color: #e8dfc8 !important;
#         color: #2d5a3d !important;
#     }

#     /* Examples */
#     .examples-holder {
#         background-color: transparent !important;
#     }

#     .examples-holder button {
#         background-color: #e8dfc8 !important;
#         border: 1px solid #c8b99a !important;
#         border-radius: 20px !important;
#         font-family: 'EB Garamond', Georgia, serif !important;
#         font-size: 0.95rem !important;
#         color: #2d5a3d !important;
#         padding: 6px 16px !important;
#     }

#     .examples-holder button:hover {
#         background-color: #2d5a3d !important;
#         color: #f5f0e8 !important;
#     }
# """

# with gr.Blocks() as interface:
#     gr.HTML("<div id='munah-title'> MUNAH </div>")
#     gr.HTML("<div id='munah-subtitle'>Your elegant AI companion — ask me anything</div>")
#     gr.HTML("<hr id='munah-divider'>")

#     chatbot = gr.Chatbot(
#         height=460,
#         show_label=False
#     )

#     with gr.Row():
#         txt = gr.Textbox(
#             placeholder="Write your message here...",
#             show_label=False,
#             scale=9
#         )
#         btn = gr.Button("Send ", variant="primary", scale=1)

#     clear = gr.Button("Clear Conversation", variant="secondary")

#     gr.Examples(
#         examples=[
#             "Hello MUNAH! What can you do?",
#             "Explain black holes in simple words",
#             "Tell me something interesting",
#             "What is machine learning?"
#         ],
#         inputs=txt
#     )

#     txt.submit(respond, [txt, chatbot], [txt, chatbot])
#     btn.click(respond, [txt, chatbot], [txt, chatbot])
#     clear.click(lambda: [], None, chatbot)

# if __name__ == "__main__":
#     interface.launch(css=custom_css)



def get_response(user_input, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for item in history:
        messages.append({"role": "user", "content": item["content"] if isinstance(item, dict) and item.get("role") == "user" else item[0] if isinstance(item, (list, tuple)) else ""})
        if isinstance(item, dict) and item.get("role") == "assistant":
            messages.append({"role": "assistant", "content": item["content"]})

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=1024,
        temperature=0.7
    )

    return response.choices[0].message.content

def respond(user_input, history):
    if not user_input.strip():
        return "", history
    reply = get_response(user_input, history)
    history.append({"role": "user", "content": user_input})
    history.append({"role": "assistant", "content": reply})
    return "", history

custom_css = """
    @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,700;1,400&display=swap');

    * {
        font-family: 'EB Garamond', Georgia, serif !important;
        font-size: 40px !important;
    }

    body, .gradio-container, .main {
        background-color: #c8d8c0 !important;
    }
    .gradio-container {
        max-width: 100% !important;
        margin: 0 !important;
        background-color: #c8d8c0 !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        padding: 20px 32px !important;
    }

    #munah-title {
        text-align: center;
        font-family: 'EB Garamond', Georgia, serif;
        font-size: 3.2rem !important;
        font-weight: 700;
        color: #2d5a3d;
        letter-spacing: 8px;
        margin-bottom: 3px;
        text-transform: uppercase;
    }

    #munah-subtitle {
        text-align: center;
        font-family: 'EB Garamond', Georgia, serif;
        font-size: 2 rem !important;
        color: #8a7a5e;
        font-style: italic;
        margin-bottom: 10px;
        letter-spacing: 2px;
    }

    #munah-divider {
        border: none;
        border-top: 2px solid #c8b99a;
        margin: 0 40px 28px 40px;
    }

    /* Chat window */
.message-wrap {
    background-color: #c8d8c0 !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 12px !important;
    min-height: 100% !important;
    flex: 1 !important;
}

/* The outer chatbot container */
.chatbot {
    background-color: #c8d8c0 !important;
    border: none !important;
    box-shadow: none !important;
    flex: 1 !important;
}

/* The scroll container inside the chatbot */
.chatbot > div {
    background-color: #c8d8c0 !important;
    min-height: 460px !important;
}

/* Every individual message row */
.message-wrap > div {
    background-color: #c8d8c0 !important;
}

    # .message-wrap {
    #    background-color: #c8d8c0 !important;
    #     border: none !important;
    #     border-radius: 0 !important;
    #     padding: 10px !important;
    # }

    /* User messages */
     .user .message-bubble-border {
        background-color: #c8d8c0 !important;
        border: none !important;
        border-radius: 0 !important;
        # border-radius: 18px 18px 4px 18px !important;
        # border: 2.5px solid #1a3d28 !important;
        padding: 16px 22px !important;
    }

    .user .message-bubble-border p {
        color: #c8d8c0 !important;
        font-size: 3 rem !important;
        font-weight: 4000 !important;
        line-height: 1.8 !important;
        font-family: 'EB Garamond', Georgia, serif !important;
    }

  /* Bot messages */
    .bot .message-bubble-border {
        background-color: #2d5a3d !important;
        border: none !important;
        box-shadow: none !important;
        padding: 16px 22px !important;
        margin: 0 !important;
    }

    .bot .message-bubble-border p {
        color: #f5f0e8 !important;
        font-size: 1.3rem !important;
        font-weight: 800 !important;
        line-height: 1.8 !important;
        font-family: 'EB Garamond', Georgia, serif !important;
    }

    /* Input box */
    textarea {
        background-color: #c8d8c0 !important;
        border-radius: 14px solid #2d5a3d !important;
        font-family: 'EB Garamond', Georgia, serif !important;
        font-size: 3 rem !important;
        font-weight: 900 rem !important;
        color: black !important;
        padding: 14px 18px !important;
        line-height: 1.5 !important;
    }

    textarea:focus {
        border-color: #2d5a3d !important;
        box-shadow: 0 0 0 3px rgba(45,90,61,0.2) !important;
        outline: none !important;
    }

    textarea::placeholder {
       background-color:#c8d8c0 !important;
        font-style: italic !important;
        font-weight: 1200 !important;
    }

    /* Send button */
    button.primary {
        background-color: #2d5a3d !important;
        border-radius: 14px !important;
        font-family: 'EB Garamond', Georgia, serif !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        color: #f5f0e8 !important;
        letter-spacing: 1px !important;
        border: none !important;
        padding: 14px 20px !important;
    }

    button.primary:hover {
        background-color: #3d7a52 !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px rgba(45,90,61,0.3) !important;
    }

    /* Clear button */
    button.secondary {
        background-color: transparent !important;
        border: 2px solid #c8b99a !important;
        border-radius: 14px !important;
        font-family: 'EB Garamond', Georgia, serif !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        color: #8a7a5e !important;
        padding: 10px 20px !important;
    }

    button.secondary:hover {
        background-color: #e8dfc8 !important;
        color: #2d5a3d !important;
        border-color: #2d5a3d !important;
    }

    /* Examples */
    .examples-holder button {
        background-color: #e8dfc8 !important;
        border: 1.5px solid #c8b99a !important;
        border-radius: 20px !important;
        font-family: 'EB Garamond', Georgia, serif !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        color: #2d5a3d !important;
        padding: 8px 18px !important;
    }

    .examples-holder button:hover {
        background-color: #2d5a3d !important;
        color: black !important;
        transform: translateY(-1px) !important;
    }
    
    /* Force everything to sage green */
    div, section, article, aside, footer, header {
        background-color: #c8d8c0 !important;
    }

    /* Remove gap between messages */
    .message-wrap > div {
        background-color: #c8d8c0 !important;
        gap: 2px !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    .message {
        margin: 0 !important;
        padding: 2px 0 !important;
    }

    .message-wrap {
        gap: 0 !important;
    }

    .message-wrap > div {
        gap: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    /* Bottom of chatbot */
    .chatbot, .chatbot > *, .scroll-hide {
        background-color: #c8d8c0 !important;
        border: none !important;
        box-shadow: none !important;
    }

    .chatbot .wrap {
        background-color: #c8d8c0 !important;
        border: none !important;
    }

    /* Input area background */
    .input-row, .input-row > *,
    .gradio-container .row,
    footer, .footer,
    .panel, .panel > *,
    .form {
        background-color: #c8d8c0 !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Remove white around textbox */
    label, .label-wrap,
    .block, .block > *,
    .svelte-1f354aw {
        background-color: #c8d8c0 !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Fix input bar to always stay at the bottom */
    .input-row {
        position: sticky !important;
        bottom: 0 !important;
        z-index: 100 !important;
        background-color: #c8d8c0 !important;
        padding: 10px 0 !important;
    }

    footer, .footer, .gradio-container footer {
        position: sticky !important;
        bottom: 0 !important;
        z-index: 100 !important;
        background-color: #c8d8c0 !important;
        }
"""

with gr.Blocks() as interface:
    gr.HTML("<div id='munah-title'>✦ MUNAH ✦</div>")
    gr.HTML("<div id='munah-subtitle'>Your elegant AI companion — ask me anything</div>")
    gr.HTML("<hr id='munah-divider'>")

    chatbot = gr.Chatbot(
        height=500,
        show_label=False
    )

    with gr.Row():
        txt = gr.Textbox(
            placeholder="Write your message here...",
            show_label=False,
            scale=9
        )
        btn = gr.Button("Send ✦", variant="primary", scale=1)

    clear = gr.Button(" Clear Conversation", variant="secondary")

    gr.Examples(
        examples=[
            "Hello MUNAH! What can you do?",
            "Explain black holes in simple words",
            "Tell me something interesting",
            "What is machine learning?"
        ],
        inputs=txt
    )

    txt.submit(respond, [txt, chatbot], [txt, chatbot])
    btn.click(respond, [txt, chatbot], [txt, chatbot])
    clear.click(lambda: [], None, chatbot)

if __name__ == "__main__":
    interface.launch(css=custom_css)

