# AMD OneClick — Gradio Demo

A minimal [Gradio](https://www.gradio.app/) app used as a demo template for
deploying a Gradio Space on AMD GPUs via AMD OneClick.

## Run locally
```bash
pip install -r requirements.txt
python app.py
```

## Deploy on AMD OneClick
Publish a template with Deploy Type = **Gradio App**, point it at this repo,
and the platform runs `python app.py`, serving the app under the Space URL.
The base path and port are configured automatically.
