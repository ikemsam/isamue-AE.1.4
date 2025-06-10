import streamlit as st
import os
import openai
import google.generativeai as genai
import logging
import json
from dotenv import load_dotenv


load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


try:
    openai.api_key = os.environ["OPENAI_API_KEY"]
    openai_enabled = True
except KeyError:
    st.sidebar.warning(
        "OpenAI API key not found. OpenAI provider is disabled.", icon="🚨"
    )
    openai_enabled = False
try:
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
    gemini_enabled = True
except KeyError:
    st.sidebar.warning(
        "Google API key not found. Gemini provider is disabled.", icon="🚨"
    )
    gemini_enabled = False

# --- CONSTANTS FOR PRICING ---
# Pricing for gpt-3.5-turbo per 1 million tokens (as of late 2024)
GPT3_5_TURBO_INPUT_PRICE = 0.50
GPT3_5_TURBO_OUTPUT_PRICE = 1.50


st.set_page_config(page_title="AI Coach Pro", page_icon="🤖")
st.title("🤖 AI Interview Coach Pro")
st.markdown(
    "Your advanced mock interview partner. Now with cost tracking and expert settings!"
)

# --- SIDEBAR SETTINGS ---
st.sidebar.header("⚙️ Settings")
available_providers = []
if openai_enabled:
    available_providers.append("OpenAI (GPT-3.5)")
if gemini_enabled:
    available_providers.append("Google (Gemini)")
if not available_providers:
    st.error("No LLM providers configured.", icon="🚨")
    st.stop()
default_provider_index = 0 if openai_enabled else 0
provider = st.sidebar.radio(
    "Choose your LLM Provider:", available_providers, index=default_provider_index
)
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
difficulty = st.sidebar.radio(
    "Select Question Difficulty:", ("Easy", "Medium", "Hard"), index=1
)
persona = st.sidebar.radio(
    "Select Interviewer Persona:",
    ("Friendly & Encouraging", "Neutral & Professional", "Strict & Skeptical"),
)


if provider == "OpenAI (GPT-3.5)":
    st.sidebar.subheader("Advanced OpenAI Settings")
    top_p = st.sidebar.slider(
        "Top P",
        0.0,
        1.0,
        1.0,
        0.1,
        help="Controls nucleus sampling. 1.0 means consider all tokens.",
    )
    frequency_penalty = st.sidebar.slider(
        "Frequency Penalty",
        0.0,
        2.0,
        0.0,
        0.1,
        help="Decreases the model's likelihood to repeat the same line verbatim.",
    )
    presence_penalty = st.sidebar.slider(
        "Presence Penalty",
        0.0,
        2.0,
        0.0,
        0.1,
        help="Increases the model's likelihood to talk about new topics.",
    )

# --- CHATBOT LOGIC & STATE INITIALIZATION ---
if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_cost" not in st.session_state:
    st.session_state.total_cost = 0.0
if "last_turn_cost" not in st.session_state:
    st.session_state.last_turn_cost = 0.0


interviewer_system_prompt = f"You are an expert career coach and interviewer. Your persona is '{persona}'. The questions you generate must be of '{difficulty}' difficulty."


st.sidebar.subheader("Cost Tracking (OpenAI Only)")
st.sidebar.metric("Cost of Last Turn", f"${st.session_state.last_turn_cost:.6f}")
st.sidebar.metric("Total Session Cost", f"${st.session_state.total_cost:.6f}")


for i, message in enumerate(st.session_state.messages):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            col1, col2 = st.columns(2)
            with col1:
                if st.button(
                    "Critique this response",
                    key=f"critique_{i}",
                    use_container_width=True,
                ):
                    st.session_state.critique_request = {
                        "user_prompt": st.session_state.messages[i - 1]["content"],
                        "response_to_critique": message["content"],
                    }
            with col2:
                if st.button(
                    "Generate Guidelines",
                    key=f"guideline_{i}",
                    use_container_width=True,
                ):
                    st.session_state.guideline_request = {
                        "question_to_evaluate": message["content"]
                    }

if "critique_request" in st.session_state and st.session_state.critique_request:
    with st.spinner("The AI Judge is deliberating..."):

        st.info("Critique logic would run here.")
    st.session_state.critique_request = None

if "guideline_request" in st.session_state and st.session_state.guideline_request:
    with st.spinner("Generating evaluation guidelines..."):

        with st.expander("See Evaluation Guidelines"):
            st.markdown("Guideline logic would run here.")
    st.session_state.guideline_request = None


if prompt := st.chat_input("Your answer or next question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        try:
            api_messages = [
                {"role": "system", "content": interviewer_system_prompt}
            ] + st.session_state.messages

            if provider == "OpenAI (GPT-3.5)":

                response = openai.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=api_messages,
                    temperature=temperature,
                    top_p=top_p,
                    frequency_penalty=frequency_penalty,
                    presence_penalty=presence_penalty,
                )
                full_response = response.choices[0].message.content

                usage = response.usage
                prompt_tokens = usage.prompt_tokens
                completion_tokens = usage.completion_tokens
                turn_cost = ((prompt_tokens / 1_000_000) * GPT3_5_TURBO_INPUT_PRICE) + (
                    (completion_tokens / 1_000_000) * GPT3_5_TURBO_OUTPUT_PRICE
                )
                st.session_state.last_turn_cost = turn_cost
                st.session_state.total_cost += turn_cost

            elif provider == "Google (Gemini)":

                st.session_state.last_turn_cost = 0.0
                full_history_prompt = "\n".join(
                    [f"{m['role'].title()}: {m['content']}" for m in api_messages]
                )
                model = genai.GenerativeModel("gemini-1.5-pro-latest")
                response = model.generate_content(
                    full_history_prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=temperature
                    ),
                )
                full_response = response.text

            message_placeholder.markdown(full_response)
            st.session_state.messages.append(
                {"role": "assistant", "content": full_response}
            )

            st.rerun()

        except Exception as e:
            st.error(f"An error occurred: {e}", icon="🚨")
