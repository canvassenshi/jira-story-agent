from collections import defaultdict

import streamlit as st

from app import run

st.set_page_config(page_title="Jira Story Generator", layout="wide")

st.title("Jira Story Generator")

requirement = st.text_area(
    "Describe what you need built",
    placeholder="e.g. Add a notification system with email and in-app alerts...",
    height=120,
)

generate_clicked = st.button("Generate Stories", type="primary")

if generate_clicked:
    if not requirement.strip():
        st.warning("Enter a requirement first.")
    else:
        with st.spinner("Planning, reviewing, and generating stories..."):
            final_state = run(requirement)
        st.session_state["stories"] = final_state.get("stories") or []

stories = st.session_state.get("stories")

if stories:
    # Group by first label as the "category"; fall back to Uncategorized.
    categorized = defaultdict(list)
    for story in stories:
        labels = story.get("labels") or []
        category = labels[0] if labels else "Uncategorized"
        categorized[category].append(story)

    priority_color = {"High": "#e03131", "Medium": "#f08c00", "Low": "#2f9e44"}

    for category, items in categorized.items():
        st.subheader(category.capitalize())

        cols = st.columns(2)
        for i, story in enumerate(items):
            col = cols[i % 2]
            color = priority_color.get(story.get("priority", "Medium"), "#868e96")

            with col:
                with st.container(border=True):
                    st.markdown(f"**{story.get('title', 'Untitled')}**")

                    badge_col1, badge_col2 = st.columns(2)
                    with badge_col1:
                        st.markdown(
                            f"<span style='color:{color}; font-weight:600'>"
                            f"{story.get('priority', 'Medium')} priority</span>",
                            unsafe_allow_html=True,
                        )
                    with badge_col2:
                        if story.get("story_points") is not None:
                            st.markdown(f"**{story['story_points']} pts**")

                    st.write(story.get("description", ""))

                    ac = story.get("acceptance_criteria") or []
                    if ac:
                        st.markdown("**Acceptance criteria:**")
                        for item in ac:
                            st.markdown(f"- {item}")