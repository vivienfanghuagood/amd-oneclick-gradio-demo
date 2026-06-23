import os
import gradio as gr


def greet(name, intensity):
    return "Hello, " + (name or "world") + "!" * int(intensity)


with gr.Blocks(title="AMD OneClick Gradio Demo") as demo:
    gr.Markdown("# AMD OneClick — Gradio Demo\nA minimal Gradio app you can deploy as a Space on AMD GPUs.")
    with gr.Row():
        name = gr.Textbox(label="Your name", value="Radeon")
        intensity = gr.Slider(1, 10, value=3, step=1, label="Excitement")
    out = gr.Textbox(label="Output")
    gr.Button("Greet", variant="primary").click(greet, [name, intensity], out)


if __name__ == "__main__":
    # GRADIO_SERVER_NAME / GRADIO_SERVER_PORT / GRADIO_ROOT_PATH are injected by
    # the platform; launch() picks them up automatically.
    demo.launch()
