# PantryPal – AI Recipe Generator 🥕

**Meet PantryPal: Your Personal AI-Powered Sous-Chef** 🎉🍽️

**PantryPal** is an AI-powered recipe generator that turns available ingredients into personalised meals based on dietary preferences and serving sizes.

Built with Google Gemini AI and Streamlit, it generates custom recipes with step-by-step instructions, nutritional breakdowns and shopping lists. Its sustainability dashboard also provides insights into estimated carbon footprints and plant-based ingredient proportions, encouraging more sustainable food choices.

<p align="center">
  <img src="https://img.shields.io/badge/Python-%3E%3D3.9-3776AB?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-v1.44.1-FE4A49?style=for-the-badge&logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Google%20GenAI-Gemini-blue?style=for-the-badge&logo=google" alt="Google Gemini AI">
  <img src="https://img.shields.io/badge/pandas-latest-150458?style=for-the-badge&logo=pandas" alt="pandas">
  <img src="https://img.shields.io/badge/Altair-latest-F47721?style=for-the-badge&logo=altair" alt="Altair">
  <img src="https://img.shields.io/badge/Streamlit%20Local%20Storage-FF4B00?style=for-the-badge" alt="Streamlit Local Storage">

</p>

## 📝 Features

Although **Streamlit** is not a full-fledged web framework, it provides a simple and effective way to create 
interactive data-based web applications. Here are some of the key features of PantryPal:

- **Pantry-based recipe generation**: Enter your pantry items and get a recipe tailored to what you have.
- **Surprise Me!**: Let the AI create a random recipe from scratch.
- **Dietary restrictions**: Choose from options like Vegetarian, Vegan, Gluten-Free, and more.
- **Servings slider**: Adjust the number of servings from 1 to 12.
- **Interactive ingredients checklist**: Check off ingredients as you gather them.
- **Shopping list download**: Download a TXT file of your shopping list.
- **Nutrition bar & donut charts**: Visualize the nutritional breakdown per serving.
- **Carbon footprint estimates**: Assess recipe and per-serving emissions, with an ingredient contribution chart.
- **Sustainability indicators**: Review plant-based weight share, pantry ingredient matches, and assessment coverage.
- **Editable assumptions**: Review estimated ingredient weights and food categories before interpreting results.
- **Estimated difficulty**: Get an idea of how challenging the recipe is.
- **Download recipe**: Save your recipe as JSON, Markdown, or plain TXT.
- **API key configuration**: Each user enters their own Gemini API key in the sidebar. The key is masked and is not saved in recipe history.
- **Interactive charts**: Nutrition information is displayed using Altair for better visualization.
- **Persistent storage**: Recipe history is saved and persists across sessions for easy access.
- **User-friendly UI**: Built with Streamlit for a clean and intuitive interface.

## 🌱 Carbon Footprint & Sustainability

Open **📊 View Analytics** in the sidebar to assess recipes from your saved history. The dashboard combines ingredient quantities with published food emissions factors to estimate the footprint of a planned recipe.

### What the dashboard shows

| Metric | Meaning |
|---|---|
| **Estimated recipe footprint** | Sum of assessed ingredient emissions, in **kg CO₂e** (kilograms of carbon dioxide equivalent). |
| **Per serving** | Recipe footprint divided by the number of servings. Requires a valid serving count. |
| **Ingredient carbon contributions** | A bar chart showing which assessed ingredients contribute most to the estimate. |
| **Ingredients assessed** | Percentage of ingredient entries with both a positive weight and a supported food category. This is coverage by entry count, not by weight or emissions. |
| **Plant-based share of assessed weight** | Plant-based ingredient weight as a percentage of all assessed ingredient weight. |
| **Ingredients matching pantry** | Percentage of recipe ingredient entries whose names match the pantry items supplied during generation. Matches ignore case and surrounding spaces. |

Pantry matching uses names rather than quantities or synonyms. For example, `tomato` and `cherry tomatoes` do not match automatically. When no pantry list was supplied, such as with **Surprise Me!**, this indicator displays **Not recorded**.

### Assess a recipe

1. Generate a recipe so that it is added to your history.
2. Click **📊 View Analytics**, then select a recipe under **Recipe to assess**.
3. Review **Weight (g)** and **Food category** in the ingredient table. Weights should represent the uncooked ingredients for the **whole recipe**, not one serving.
4. Confirm **Recipe servings**, especially for older saved recipes.
5. Review the footprint, coverage, plant-based share, and ingredient contribution chart together.
6. Expand **How these estimates work** to inspect the source and category emissions factors.

New recipes retain AI-estimated ingredient weights and categories for review. Older recipes may lack this information and require manual entries. Dashboard edits are temporary and are **not saved back to recipe history**.

### Calculation and example

```text
Ingredient footprint (kg CO₂e) = weight (g) ÷ 1,000 × emissions factor (kg CO₂e/kg food)
Recipe footprint              = sum of assessed ingredient footprints
Per-serving footprint         = recipe footprint ÷ servings
```

For example, 200 g of rice at **4.45 kg CO₂e per kg** contributes **0.89 kg CO₂e** to a recipe. Split across two servings, that ingredient contributes approximately **0.45 kg CO₂e per serving**. Other ingredients must be added to obtain the full recipe estimate.

### Data source and interpretation

Factors come from **Poore & Nemecek (2018), processed by Our World in Data**: [Greenhouse gas emissions per kilogram of food product](https://ourworldindata.org/grapher/ghg-per-kg-poore). The dataset was downloaded on **27 November 2026** and is bundled in [`data/food_emissions.csv`](data/food_emissions.csv), so dashboard calculations do not require a separate emissions API.

- **Missing data stays missing.** Ingredients with unknown categories or missing, zero, or invalid weights are excluded. Incomplete estimates are labeled **partial**. If no ingredients can be assessed, the footprint displays **Not available** rather than zero.
- **These are estimates for planned recipes.** They do not measure meals actually cooked or consumed, carbon savings, or food waste avoided.
- **Global averages vary from local conditions.** Actual impacts depend on production methods, sourcing, and supply chains. AI-estimated weights and category choices add uncertainty.
- **Household impacts are outside the calculation.** Cooking energy, personal shopping travel, and household waste are not modeled.
- **The indicators are not an overall sustainability score.** Plant share and pantry matching describe recipe composition and potential pantry use. Water use, land use, seasonality, and sourcing are not currently assessed.

## 🚀 Deploy to Streamlit Cloud

1. Push this repository to GitHub.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), create an app and select your repository and branch.
3. Set the main file path to `app.py`.
4. Deploy. Dependencies are installed from `requirements.txt`, and app settings are read from `.streamlit/config.toml`.
5. Open the app and enter your Gemini API key in the sidebar to generate recipes.

No server API key or Streamlit Secrets configuration is required. Each user's key is held in their Streamlit session and used by the app to call Gemini.

## 📂 Directory Structure

```
pantrypal/
├── app.py
├── .streamlit/
│   └── config.toml      # Streamlit configuration
├── analysis/
│   ├── ingredient_frequency.py
│   ├── nutrition_summary.py
│   └── trends_over_time.py
├── components/
│   ├── inputs.py        # Sidebar input UI
│   ├── display.py       # Recipe & history rendering
│   └── sustainability.py # Sustainability dashboard
├── data/
│   └── food_emissions.csv # Published food emissions factors
├── utils/
│   ├── genai_client.py  # Gemini AI wrapper
│   ├── sustainability.py # Footprint calculations & validation
│   └── storage.py       # JSON‐file storage for history
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## 🧑‍🍳 How to Use

Enter your Gemini API key in the sidebar first. Recipe generation is enabled once a key is provided.

1. **Enter Ingredients**  
   - Paste a comma-separated list of pantry items (e.g. `chicken, rice, tomato`).  
2. **Select Dietary Restrictions** (optional)  
   - Choose from Vegetarian, Vegan, Gluten-Free, Dairy-Free, etc.  
3. **Adjust Servings**  
   - Slide to set portions (1–12).  
4. **Generate**  
   - Click **Generate Recipe** to fetch from Gemini AI.  
5. **View Recipe**
   - See the title, ingredients checklist, shopping list, nutrition charts, difficulty, instructions, and substitutions.
6. **Download**
   - Grab the recipe as JSON, Markdown, or plain TXT; download your shopping list (TXT).  
7. **History**
   - Scroll down to revisit past recipes; use **Delete** to remove any entry.  
8. **Surprise Me!**
   - Click to have Gemini invent a random recipe from scratch (no pantry required).  
9. **Clear History**
    - Wipe all saved recipes with one click.  
10. **Enjoy Cooking!**
    - Get cooking with your generated recipe! 🧑‍🍳
    - Share your creations on social media with #PantryPal!
