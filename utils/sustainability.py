"""Food footprint estimates using Poore & Nemecek (2018), via OWID."""
import csv
import math
from pathlib import Path

SOURCE_URL = "https://ourworldindata.org/grapher/ghg-per-kg-poore"
with (Path(__file__).resolve().parents[1] / "data/food_emissions.csv").open() as f:
    FACTORS = {r['Entity']: float(r['Greenhouse gas emissions per kilogram']) for r in csv.DictReader(f)}
ANIMAL = {
    'Beef (beef herd)', 'Beef (dairy herd)', 'Cheese', 'Eggs', 'Fish (farmed)',
    'Lamb & Mutton', 'Milk', 'Pig Meat', 'Poultry Meat', 'Prawns (farmed)',
}


def positive_number(value):
    try:
        number = float(value)
        return number if math.isfinite(number) and number > 0 else None
    except (TypeError, ValueError):
        return None


def ingredient_rows(recipe):
    rows = []
    for ingredient in recipe.get('ingredient_details', recipe.get('ingredients', [])):
        item = ingredient if isinstance(ingredient, dict) else {'item': str(ingredient)}
        category = item.get('food_category')
        rows.append({
            'Ingredient': str(item.get('item') or item.get('name') or 'Unknown'),
            'Amount': str(item.get('amount', 'Not recorded')),
            'Weight (g)': positive_number(item.get('grams')),
            'Food category': category if category in FACTORS else 'Unknown',
        })
    return rows


def calculate(rows, servings):
    details = []
    mass = plant_mass = 0.0
    for row in rows:
        grams = positive_number(row.get('Weight (g)'))
        category = row.get('Food category')
        if grams is None or category not in FACTORS:
            continue
        mass += grams
        if category not in ANIMAL:
            plant_mass += grams
        details.append({'Ingredient': row['Ingredient'], 'kg CO₂e': grams / 1000 * FACTORS[category]})
    total = sum(row['kg CO₂e'] for row in details) if details else None
    portions = positive_number(servings)
    return {
        'total': total,
        'per_serving': total / portions if total is not None and portions else None,
        'coverage': len(details) / len(rows) * 100 if rows else 0,
        'plant_share': plant_mass / mass * 100 if mass else None,
        'details': details,
    }
