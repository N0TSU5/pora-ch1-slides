import json

import streamlit as st

import demos
from slides import SLIDES

SOURCE = "https://porabook.com/book/modeling-robot-dynamics/"

st.set_page_config(page_title="PORA ch. 1: Modeling robot dynamics", layout="centered")


def build_context(i, demo_state):
    s = SLIDES[i]
    parts = [
        "I am studying chapter 1 (Modeling Robot Dynamics) of 'Principles of Robot Autonomy' "
        f"({SOURCE}). Below is one slide from my study deck.",
        f"Section: {s['section']}\nSlide {i + 1}/{len(SLIDES)}: {s['title']}",
        s["body"],
    ]
    if demo_state:
        parts.append(f"Interactive demo on this slide, current settings: {demo_state}")
    if s["q"]:
        parts.append(f"Practice question: {s['q']}\nGiven answer: {s['a']}")
    if i > 0:
        parts.append(f"Previous slide: {SLIDES[i - 1]['title']}")
    if i + 1 < len(SLIDES):
        parts.append(f"Next slide: {SLIDES[i + 1]['title']}")
    parts.append(
        "Please help me understand this: (1) give the intuition in plain words, "
        "(2) walk through the math step by step, (3) show one new worked example with numbers, "
        "(4) point out a common mistake, (5) ask me one question to check my understanding."
    )
    return "\n\n".join(parts)


def copy_button(text):
    payload = json.dumps(text).replace("<", "\\u003c")
    # The execCommand fallback covers non-HTTPS access (e.g. over a LAN IP).
    st.html(
        f"""
<button id="copy-ctx" style="padding:.4rem .9rem;border-radius:.5rem;border:1px solid #8886;
  background:transparent;color:inherit;cursor:pointer;font:inherit;white-space:nowrap">📋 copy context</button>
<script>
(() => {{
  const btn = document.getElementById("copy-ctx");
  const text = {payload};
  const fallback = () => {{
    const t = document.createElement("textarea");
    t.value = text;
    document.body.appendChild(t);
    t.select();
    const ok = document.execCommand("copy");
    t.remove();
    return ok;
  }};
  const done = ok => {{
    btn.textContent = ok ? "✅ copied" : "⚠️ use the text below";
    setTimeout(() => btn.textContent = "📋 copy context", 1500);
  }};
  btn.onclick = () => navigator.clipboard
    ? navigator.clipboard.writeText(text).then(() => done(true), () => done(fallback()))
    : done(fallback());
}})();
</script>
""",
        unsafe_allow_javascript=True,
    )


def go_to(i):
    st.session_state.i = max(0, min(len(SLIDES) - 1, i))
    st.query_params["slide"] = str(st.session_state.i + 1)


if "i" not in st.session_state:
    start = st.query_params.get("slide", "1")
    go_to(int(start) - 1 if start.isdecimal() else 0)

i = st.session_state.i
s = SLIDES[i]

with st.sidebar:
    st.header("PORA · chapter 1")
    st.caption(f"[Read the chapter]({SOURCE})")
    sections = list(dict.fromkeys(x["section"] for x in SLIDES))
    for sec in sections:
        with st.expander(sec, expanded=sec == s["section"]):
            for j, x in enumerate(SLIDES):
                if x["section"] == sec:
                    st.button(f"{j + 1}. {x['title']}", key=f"nav{j}", on_click=go_to, args=(j,),
                              type="primary" if j == i else "tertiary")

st.progress((i + 1) / len(SLIDES), text=f"{s['section']} · {i + 1}/{len(SLIDES)}")
left, right = st.columns([4, 1], vertical_alignment="center")
left.subheader(s["title"])
copy_slot = right.empty()  # filled after the demo, so it includes the slider values

st.markdown(s["body"])

demo_state = None
if s["demo"]:
    st.divider()
    demo_state = getattr(demos, s["demo"])()

if s["q"]:
    st.info(f"**Question.** {s['q']}")
    with st.expander("Answer"):
        st.write(s["a"])

context = build_context(i, demo_state)
with copy_slot:
    copy_button(context)

st.divider()
prev_col, _, next_col = st.columns([1, 3, 1])
prev_col.button("← Prev", on_click=go_to, args=(i - 1,), disabled=i == 0, shortcut="Left")
next_col.button("Next →", on_click=go_to, args=(i + 1,), disabled=i == len(SLIDES) - 1, shortcut="Right")

with st.expander("Preview the context text"):
    st.code(context, language=None, wrap_lines=True)
