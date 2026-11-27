import pandas as pd
import streamlit as st

from utils.sustainability import FACTORS, SOURCE_URL, calculate, ingredient_rows


def render_sustainability(history):
    st.header("🌱 Carbon footprint & sustainability")
    st.caption("Estimates for planned recipes, not measured emissions or meals consumed.")
    index = st.selectbox(
        "Recipe to assess", range(len(history)),
        format_func=lambda i: f"{history[i]['recipe'].get('name', 'Recipe')} · {history[i].get('timestamp', '')[:19]}",
        key="sustainability_recipe",
    )
    entry = history[index]
    recipe = entry['recipe']
    key = str(entry.get('id', index))
    st.caption(
        "Review the food categories and uncooked ingredient weights for the whole recipe. "
        "New recipes use AI-estimated weights; older recipes may need manual entries. "
        "Edits here are temporary and are not saved to recipe history."
    )
    rows = ingredient_rows(recipe)
    if not rows:
        st.info("This recipe has no ingredients to assess.")
        return
    edited = st.data_editor(
        pd.DataFrame(rows), hide_index=True, use_container_width=True,
        disabled=['Ingredient', 'Amount'], key=f"footprint_rows_{key}",
        column_config={
            'Weight (g)': st.column_config.NumberColumn(min_value=0.0, step=1.0),
            'Food category': st.column_config.SelectboxColumn(options=['Unknown', *FACTORS]),
        },
    )
    saved_servings = recipe.get('servings')
    if not isinstance(saved_servings, int) or not 1 <= saved_servings <= 12:
        saved_servings = None
    portions = st.number_input("Recipe servings", min_value=1, max_value=12,
                               value=saved_servings, key=f"footprint_servings_{key}")
    result = calculate(edited.to_dict('records'), portions)
    c1, c2, c3 = st.columns(3)
    complete = result['coverage'] == 100
    c1.metric("Estimated recipe footprint" if complete else "Estimated footprint (partial)",
              f"{result['total']:.2f} kg CO₂e" if result['total'] is not None else "Not available")
    c2.metric("Per serving" if complete else "Per serving (partial)",
              f"{result['per_serving']:.2f} kg CO₂e" if result['per_serving'] is not None else "Not available")
    c3.metric("Ingredients assessed", f"{result['coverage']:.0f}%")
    if not complete:
        st.info("Missing weights or food categories are excluded, not counted as zero. Complete the table for a whole-recipe estimate.")
    c1, c2 = st.columns(2)
    c1.metric("Plant-based share of assessed weight",
              f"{result['plant_share']:.0f}%" if result['plant_share'] is not None else "Not available")
    pantry = {str(i).strip().casefold() for i in entry.get('user_ings', [])}
    matched = sum(row['Ingredient'].strip().casefold() in pantry for row in rows)
    c2.metric("Ingredients matching pantry", f"{matched / len(rows) * 100:.0f}%" if pantry else "Not recorded")
    st.caption("Pantry share uses exact ingredient-name matches, not quantities. It indicates potential pantry use, not measured waste avoided.")
    if result['details']:
        st.subheader("Ingredient carbon contributions")
        frame = pd.DataFrame(result['details']).groupby('Ingredient', as_index=False)['kg CO₂e'].sum()
        st.bar_chart(frame, x='Ingredient', y='kg CO₂e')
    with st.expander("How these estimates work"):
        st.markdown(
            "Carbon = ingredient weight in kg × category emissions factor; per-serving values divide by recipe servings. "
            "Factors are global food-supply-chain averages, not local measurements. Household cooking, "
            "your travel and household waste are not modeled. Category choices and AI weight estimates introduce uncertainty. "
            "Plant share and pantry share are descriptive indicators, not an overall sustainability score. "
            "Water use, land use, seasonality and sourcing are not estimated from the available recipe data.\n\n"
            f"Source: [Poore & Nemecek (2018), processed by Our World in Data]({SOURCE_URL})."
        )
        st.dataframe(pd.DataFrame([{'Food category': k, 'kg CO₂e / kg food': v} for k, v in FACTORS.items()]), hide_index=True)
