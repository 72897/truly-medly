# AI operations assistant

Ask for live data in plain English. The assistant plans the steps, calls real services, checks the result and answers. Made as a GenAI intern assignment.

## The problem it solves

An answer that needs live data often needs several services. People open one site for the weather and another for repositories and join the results themselves. A chatbot answers from old training data.

**What users run into**

- Facts such as star counts or the weather are out of date
- When one of two services fails, the whole answer fails
- It is not visible where an answer came from

## Features

- **Planner** turns the question into steps in JSON
- **Executor** calls the services and collects the raw answers
- **Verifier** checks that the answer is complete and writes the reply
- GitHub search and current weather as tools, each in its own file

## Built with

- Python and Streamlit
- Google Gemini
- GitHub REST API and OpenWeather

## Run it locally

You need Python 3.10 or newer.

```bash
git clone https://github.com/72897/truly-medly.git
cd truly-medly
python -m venv venv
venv\Scripts\activate        # Linux and Mac: source venv/bin/activate
pip install -r requirements.txt
```

```bash
cp .env.example .env        # then add your keys
streamlit run app.py
```

Open http://localhost:8501.

## Settings

| Name | Meaning |
| --- | --- |
| `GOOGLE_API_KEY` | Google Gemini key |
| `GITHUB_TOKEN` | GitHub token, for a higher request limit |
| `WEATHER_API_KEY` | OpenWeather key |

## How it works

```mermaid
flowchart LR
    User --> UI[Streamlit page]
    UI --> Planner
    Planner --> Executor
    Executor --> Tools[GitHub and weather]
    Tools --> Executor
    Executor --> Verifier
    Verifier --> UI
```

```text
app.py          page
agents/         planner, executor and verifier
tools/          GitHub and weather
llm/            Gemini client
utils/          reads JSON from the model's answer
```

## Questions to try

- What is the current weather in Delhi?
- Find the top 3 Python repositories on GitHub
- Show the most starred JavaScript repositories and the weather in Mumbai

## Limits

- The steps run one after another, and answers are not cached
- Only GitHub and weather are connected
- The model can still make a mistake in the plan. The verifier catches many of them, not all

## Author

Kunal Singh, [github.com/72897](https://github.com/72897)
