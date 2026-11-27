import json
import random
import re
import traceback
import uuid
from datetime import datetime
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st
from streamlit_local_storage import LocalStorage

from components.display import display_recipe
from components.inputs import get_user_input
from components.sustainability import render_sustainability
from utils.genai_client import GenAIRecipeGenerator

# ─── Storage class using browser localStorage ───────────────────
_local = LocalStorage()
if getattr(_local, "storedItems", None) is None:
    _local.storedItems = {}


class Storage:
    """
    Class to manage the local storage of recipe history.
    """

    def __init__(self):
        """
        Initialize the storage manager using browser localStorage.
        """
        # Nothing to initialize beyond the LocalStorage instance
        pass

    def load_history(self) -> list:
        """
        Load the recipe history from localStorage.

        :return: A list of recipe entries.
        """
        try:
            raw = _local.getItem("pantrypal_history") or "[]"
        except Exception:
            # If localStorage isn't ready or storedItems is invalid,
            # just return an empty history.
            return []

        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return []

    def save_recipe(self, recipe, image_url, user_ings, substitutions):
        """
        Save a recipe entry to the history.
        This includes the recipe details, image URL, user ingredients, and substitutions.
        The entry is appended to the existing history.
        Each entry is assigned a unique ID and timestamp.
        The history is saved back to localStorage.

        :param recipe: The recipe dictionary containing details like name, ingredients, instructions, and nutrition.
        :param image_url: The URL of the hero image for the recipe.
        :param user_ings: The list of ingredients provided by the user.
        :param substitutions: The substitutions for ingredients, either as a list of dicts or a dict mapping.
        """
        history = self.load_history()
        entry = {
            "id": uuid.uuid4().hex,
            # Local time instead of UTC
            "timestamp": datetime.now().isoformat(),
            "recipe": recipe,
            "recipe_ings": recipe.get("ingredients", []),
            "image_url": image_url,
            "user_ings": user_ings,
            "substitutions": substitutions,
        }
        history.append(entry)
        _local.setItem("pantrypal_history", json.dumps(history, indent=2))
        return entry

    def delete_recipe(self, entry_id: str):
        """
        Delete a recipe entry from the history.
        This method removes the entry with the specified ID from the history.
        The updated history is saved back to localStorage.
        If the entry ID is not found, no action is taken.
        """
        history = self.load_history()
        history = [e for e in history if e["id"] != entry_id]
        _local.setItem("pantrypal_history", json.dumps(history, indent=2))

    def clear_history(self):
        """
        Clear the entire recipe history.
        This method removes all entries from the history.
        The history is saved back to localStorage as an empty list.
        """
        _local.deleteAll()


def normalize_ingredients(raw_ings):
    """
    Normalize the ingredients list to a consistent format.

    :param raw_ings: The raw ingredients list, which can contain strings or dictionaries.
    :return: A list of normalized ingredient strings.
    """
    out = []
    for i in raw_ings:
        if isinstance(i, str):
            out.append(i)
        elif isinstance(i, dict):
            txt = i.get("item") or i.get("name") or i.get("text")
            out.append(txt if isinstance(txt, str) else json.dumps(i))
        else:
            out.append(str(i))
    return out


def render_analysis():
    """
    Load the recipe history and render three interactive Altair charts:
      1) Nutrition boxplots
      2) Recipes generated over time (line)
      3) Top ingredients by frequency (bar)

    This function is called when the user clicks the "View Analytics" button in the sidebar.

    :return: None
    """
    history = storage.load_history()
    if not history:
        st.error("📈 No recipe history found to analyze.")
        return

    render_sustainability(history)

    # ─── Nutrition DataFrame ───────────────────────────────────
    nutri_rows = []
    for entry in history:
        nutri = entry.get("recipe", {}).get("nutrition", {}) or {}
        for key, val in nutri.items():
            m = re.match(r"^\s*([\d\.]+)", val or "")
            if m:
                nutri_rows.append(
                    {
                        "name": entry["recipe"].get("name", "Unknown"),
                        "metric": key,
                        "value": float(m.group(1)),
                    }
                )

    if nutri_rows:
        df_nutri = pd.DataFrame(nutri_rows)
        st.subheader("🍽️ Nutrition Distribution")
        box = (
            alt.Chart(df_nutri)
            .mark_boxplot(extent="min-max")
            .encode(
                x=alt.X("metric:N", title="Nutrient"),
                y=alt.Y("value:Q", title="Amount per serving"),
                color=alt.Color("metric:N", legend=None),
            )
            .interactive()
        )
        st.altair_chart(box, use_container_width=True)
    else:
        st.info("No numeric nutrition data available.")

    # ─── Recipes Over Time ─────────────────────────────────────
    dates = []
    for entry in history:
        ts = entry.get("timestamp", "")
        try:
            dt = datetime.fromisoformat(ts.replace("Z", ""))
            dates.append(dt.date())
        except Exception:
            pass

    if dates:
        df_time = (
            pd.Series(dates)
            .value_counts()
            .rename_axis("date")
            .reset_index(name="count")
        )
        df_time["date"] = pd.to_datetime(df_time["date"])
        st.subheader("🕒 Recipes Generated Over Time")
        line = (
            alt.Chart(df_time)
            .mark_line(point=True)
            .encode(
                x=alt.X("date:T", title="Date"),
                y=alt.Y("count:Q", title="Recipes"),
                tooltip=["date:T", "count:Q"],
            )
            .interactive()
        )
        st.altair_chart(line, use_container_width=True)
    else:
        st.info("No timestamp data available for trends.")

    # ─── Top Ingredients ───────────────────────────────────────
    all_ings = []
    for entry in history:
        for ing in entry.get("recipe", {}).get("ingredients", []):
            if isinstance(ing, dict):
                all_ings.append(ing.get("item", ing.get("name", str(ing))))
            else:
                all_ings.append(str(ing))
    if all_ings:
        freq = (
            pd.Series([i.strip().lower() for i in all_ings])
            .value_counts()
            .reset_index(name="frequency")
            .rename(columns={"index": "ingredient"})
            .head(10)
        )
        st.subheader("🌶️ Top 10 Ingredients Used")
        bar = (
            alt.Chart(freq)
            .mark_bar()
            .encode(
                y=alt.Y("ingredient:N", sort="-x", title=None),
                x=alt.X("frequency:Q", title="Usage Count"),
                tooltip=["ingredient:N", "frequency:Q"],
            )
            .interactive()
        )
        st.altair_chart(bar, use_container_width=True)
    else:
        st.info("No ingredients data available.")


# ─── Page config ────────────────────────────────
st.set_page_config(
    page_title="PantryPal – AI Recipe Generator",
    page_icon="🍲",
    layout="wide",
)

# ─── Global CSS & FontAwesome ────────────────────
st.markdown(
    """
<link
  rel="stylesheet"
  href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"
  crossorigin="anonymous"
/>
<style>
  h1,h2,h3 { font-family:'Segoe UI',sans-serif; font-weight:600; }
  .stApp { padding:1rem 2rem; }
  .stSidebar { padding:1rem; }
  .stButton>button:hover { opacity:0.9; }
</style>
""",
    unsafe_allow_html=True,
)

# ─── User API key ───────────────────────────────
api_key = st.sidebar.text_input(
    "Gemini API key",
    type="password",
    key="gemini_api_key",
    help="Used for your current session. Not saved in recipe history.",
).strip()
if not api_key:
    st.sidebar.info("Enter your Gemini API key to generate recipes.")

ai_gen = GenAIRecipeGenerator(api_key) if api_key else None

# ─── Instantiate Storage ─────────────────────────
storage = Storage()

# ─── Sidebar inputs ──────────────────────────────
ingredients, restrictions, servings, do_generate, do_clear, do_random = get_user_input(has_api_key=bool(api_key))
st.sidebar.markdown("### Analytics")
st.sidebar.markdown("Track your recipe generation history and view trends over time.")
view_stats = st.sidebar.button("📊 View Analytics")

# ─── Load history once ────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = storage.load_history()

try:
    # If analytics requested, render and halt
    if view_stats:
        render_analysis()
        st.stop()

    # ── Clear history ──────────────────────────────
    if do_clear:
        storage.clear_history()
        st.session_state.history = []
        st.session_state.pop("current", None)
        st.session_state.pop("temp", None)

    # ── Surprise Me! feature ───────────────────────────────
    if do_random:
        if not ai_gen:
            st.error("⚠️ Cannot surprise — AI key missing.")
        else:
            with st.spinner("🔀 Generating a surprise recipe…"):
                recipe = ai_gen.generate([], restrictions, servings)
                recipe["servings"] = servings
                recipe["ingredient_details"] = recipe["ingredients"]
                recipe_ings = normalize_ingredients(recipe["ingredients"])
                recipe["ingredients"] = recipe_ings
                st.session_state.temp = {
                    "recipe": recipe,
                    "recipe_ings": recipe_ings,
                    "user_ings": [],
                }
                st.session_state.pop("current", None)

    # ── Generate recipe ────────────────────────────
    if do_generate:
        if not ingredients:
            st.warning("✏️ Please add at least one ingredient.")
        elif not ai_gen:
            st.error("⚠️ Cannot generate: missing AI key.")
        else:
            with st.spinner("👩‍🍳 Generating your recipe…"):
                recipe = ai_gen.generate(ingredients, restrictions, servings)
                recipe["servings"] = servings
                recipe["ingredient_details"] = recipe["ingredients"]
                recipe_ings = normalize_ingredients(recipe["ingredients"])
                recipe["ingredients"] = recipe_ings
                st.session_state.temp = {
                    "recipe": recipe,
                    "recipe_ings": recipe_ings,
                    "user_ings": ingredients,
                }
                st.session_state.pop("current", None)

    # ── Save new recipes ───────────────────────────
    if "temp" in st.session_state:
        temp = st.session_state.temp
        recipe = temp["recipe"]
        recipe_ings = temp["recipe_ings"]
        user_ings = temp["user_ings"]
        entry = storage.save_recipe(recipe, "", user_ings, {})
        st.session_state.history = storage.load_history()
        st.session_state.current = entry
        st.session_state.pop("temp")

    # ── Display current recipe ──────────────────────
    if "current" in st.session_state:
        cur = st.session_state.current
        st.title(f"🍲 {cur['recipe']['name']}")
        if ai_gen and st.button("Suggest ingredient substitutions", key="suggest_substitutions"):
            missing = [
                ing for ing in cur["recipe"]["ingredients"]
                if ing.lower() not in {u.lower() for u in cur["user_ings"]}
            ]
            try:
                with st.spinner("Finding substitutions…"):
                    cur["substitutions"] = ai_gen.get_substitutions(missing) if missing else {}
            except Exception:
                st.warning("Substitutions are unavailable right now. Your recipe is ready below.")
        display_recipe(
            cur["recipe"],
            cur["recipe"]["ingredients"],
            cur["image_url"],
            cur["user_ings"],
            cur["substitutions"],
            key_prefix="current",
        )

    # ── History or welcome ──────────────────────────
    else:
        if not st.session_state.history:
            st.markdown(
                """
                <div style="text-align:center; margin-top:4rem; color:#2c3e50;">
                  <h1 style="font-size:2.5rem; margin-bottom:0.5rem;">👋 Welcome to PantryPal!</h1>
                  <p style="font-size:1.2rem; max-width:600px; margin:0 auto 1.5rem;">
                    Get started by adding ingredients in thesidebar<br/>
                    and clicking <strong>🍴 Generate Recipe</strong>.
                  </p>
                  <img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZXd1eGltdmc3ajdoMGx2ZnVmaXl1NzhhdGNtMHFrczcyYWluNTZ0dyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Rm3AnLkH6Oy7bwFOXS/giphy.gif"
                       alt="Cooking GIF"
                       style="max-width:300px; border-radius:8px; box-shadow:0 4px 12px rgba(0,0,0,0.1);" />
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.header("🗂️ Recipe History")
            for entry in reversed(st.session_state.history):
                rid = entry["id"]
                name = entry["recipe"]["name"]
                ts = entry["timestamp"][:19].replace("T", " ")
                with st.expander(f"{name} — {ts}", expanded=False):
                    display_recipe(
                        entry["recipe"],
                        entry.get("recipe_ings", entry["recipe"]["ingredients"]),
                        entry["image_url"],
                        entry["user_ings"],
                        entry["substitutions"],
                        key_prefix=f"hist_{rid}",
                    )
                    if st.button("🗑️ Delete Recipe", key=f"del_{rid}"):
                        storage.delete_recipe(rid)
                        st.session_state.history = storage.load_history()
                        st.stop()

except Exception as e:
    st.error("🚨 Unexpected error:")
    st.text(str(e))
    st.text(traceback.format_exc())
