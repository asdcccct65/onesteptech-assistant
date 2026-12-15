# 🛟 One Step Tech Assistant

Simple tech help for older adults, one step at a time. Built to go with the
[One Step Tech YouTube channel](https://youtube.com/@OneStepTech-b1u).

## Features
- **Pick a problem**: big one-tap buttons for 8 common tech issues
- **Step-by-step cards** with a "Read it to me" button
- **Video guide** embedded in every guide
- **Ask a question** in plain words and get the matching guide (optional AI answers)
- **Scam checker**: paste a text or email to see warning signs and what to do

## Run it locally
```
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## Optional AI answers
Set `ANTHROPIC_API_KEY` (locally as an environment variable, or in Streamlit Cloud
under *Settings → Secrets*). Without it, the app still works using its built-in guides.

Built with Python and Streamlit.
