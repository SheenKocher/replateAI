# PantryPal – AI Recipe Generator 🥕

**Meet PantryPal: Your Personal AI-Powered Sous-Chef** 🎉🍽️

Say goodbye to pantry panic! PantryPal instantly transforms whatever you’ve got on hand—plus any dietary preferences—into mouth-watering, chef-level recipes in just seconds. No more copy-pasting lists into ChatGPT or scrolling through endless recipe sites.  

Built from the frustration of “what’s for dinner?”, PantryPal combines the power of Google Gemini AI with a sleek, intuitive Streamlit interface. Simply list your ingredients, set your dietary restrictions and servings, and watch as AI crafts a custom recipe complete with step-by-step instructions, nutrition breakdown, and shopping list. Cooking has never been this effortless—or this inspiring!

<p align="center">
  <img src="https://img.shields.io/badge/Python-%3E%3D3.9-3776AB?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-v1.44.1-FE4A49?style=for-the-badge&logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Google%20GenAI-Gemini-blue?style=for-the-badge&logo=google" alt="Google Gemini AI">
  <img src="https://img.shields.io/badge/pandas-latest-150458?style=for-the-badge&logo=pandas" alt="pandas">
  <img src="https://img.shields.io/badge/Altair-latest-F47721?style=for-the-badge&logo=altair" alt="Altair">
  <img src="https://img.shields.io/badge/Streamlit%20Local%20Storage-FF4B00?style=for-the-badge" alt="Streamlit Local Storage">
  <img src="https://img.shields.io/badge/License-MIT-4E9F3D?style=for-the-badge&logo=github" alt="MIT License">
</p>

## Table of Contents

- [🌐 Live App](#-live-app)
- [📝 Features](#-features)
- [🚀 Deploy to Streamlit Cloud](#-deploy-to-streamlit-cloud)
- [📂 Directory Structure](#-directory-structure)
- [🧑‍🍳 How to Use](#-how-to-use)
- [⚙️ Customization](#-customization)
- [📊 Analysis Scripts](#-analysis-scripts)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [📧 Contact](#-contact)
- [🙏 Acknowledgments](#-acknowledgments)

## 🌐 Live App

Try it now in your browser: **[https://pantrypal-app.streamlit.app](https://pantrypal-app.streamlit.app)**. Feel free to explore and generate recipes with your pantry items!

### Home Page

<p align="center">
   <img src="docs/img/home.png" alt="Home Page" width="100%">
</p>

### Recipe Page

<p align="center">
   <img src="docs/img/recipe-1.png" alt="Recipe Page" width="100%">
</p>

<p align="center">
   <img src="docs/img/recipe-2.png" alt="Recipe Page" width="100%">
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
- **Estimated difficulty**: Get an idea of how challenging the recipe is.
- **Download recipe**: Save your recipe as JSON, Markdown, or plain TXT.
- **API key configuration**: Each user enters their own Gemini API key in the sidebar. The key is masked and is not saved in recipe history.
- **Interactive charts**: Nutrition information is displayed using Altair for better visualization.
- **Persistent storage**: Recipe history is saved and persists across sessions for easy access.
- **User-friendly UI**: Built with Streamlit for a clean and intuitive interface.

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
│   └── display.py       # Recipe & history rendering
├── utils/
│   ├── genai_client.py  # Gemini AI wrapper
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

## ⚙️ Customization

- **Max output tokens** & **temperature** for AI calls can be adjusted in `utils/genai_client.py`.  
- **Recipe History** uses Local Storage to persist recipe history across sessions.
  - This allows you to revisit past recipes without needing to regenerate them.

## 📊 Analysis Scripts

Once you have generated some recipes, you can analyze the data using the scripts in the `analysis/` directory. These scripts provide insights into ingredient frequency, nutrition summaries, and trends over time.

Run the following commands from the project root to execute the analysis scripts:

```bash
python analysis/ingredient_frequency.py
python analysis/nutrition_summary.py
python analysis/trends_over_time.py
```

## 🤝 Contributing

1. Fork the repo  
2. Create a new branch (`git checkout -b feature/foo`)  
3. Commit your changes (`git commit -m "Add foo"`)  
4. Push to the branch (`git push origin feature/foo`)  
5. Open a Pull Request  

## 📄 License

This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.

## 📧 Contact

This project is created and maintained by [Son Nguyen](https://sonnguyenhoang.com). Below are my contact details:
- LinkedIn: [hoangsonw](https://www.linkedin.com/in/hoangsonw/)
- GitHub: [@hoangsonww](https://github.com/hoangsonww)

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the web framework  
- [Google Gemini AI](https://cloud.google.com/generative-ai) for recipe generation  
- [Altair](https://altair-viz.github.io/) for interactive charts  
- [pandas](https://pandas.pydata.org/) for data manipulation  

---

Thank you for checking out PantryPal! 👨‍🍳 We hope it makes your cooking adventures easier and more fun. If you have any questions or suggestions, feel free to reach out! 🚀

[⬆️ Back to Top](#pantrypal--ai-recipe-generator-)

## Sustainability dashboard

View Analytics includes recipe carbon estimates (kg CO₂e), per-serving estimates, ingredient contributions, assessment coverage, plant-based weight share and pantry-name matching. Review AI-estimated weights and categories in the editable table; old recipes require manual inputs. Edits are session-only. Missing inputs are excluded and partial estimates are labeled. These describe planned recipes, not measured consumption or avoided emissions.

Emission factors: Poore & Nemecek (2018), processed by [Our World in Data](https://ourworldindata.org/grapher/ghg-per-kg-poore), downloaded 2026-11-27 into `data/food_emissions.csv`. Factors are global averages per kilogram of food. Household cooking and waste are not modeled. Water, land use and sourcing are not inferred.
