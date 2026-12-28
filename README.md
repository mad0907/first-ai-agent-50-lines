# Build an AI agent in about 50 lines, no framework

A small AI agent that looks up office stock with one tool. It runs on your own laptop. No API key, no cost per question.

## Run it
1. Install Ollama from https://ollama.com and open it.
2. Download the model: `ollama pull qwen3:4b-instruct`
3. Run: `python3 agent.py`
4. Try a planned failure: `python3 agent.py "How many weeks will our staplers last?"` The item is not in the list, so the agent should say so and not guess.

## How it works
Goal, think, act (use the tool), look at the result, check, and go around again. It stops when it is done, or after 5 rounds.

All data is made up.

Author: Dr. Munmun Das (moons2star@gmail.com)
