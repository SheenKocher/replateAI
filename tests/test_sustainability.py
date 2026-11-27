import unittest

from utils.sustainability import calculate, ingredient_rows


class SustainabilityTests(unittest.TestCase):
    def test_weight_conversion_and_servings(self):
        result = calculate([
            {'Ingredient': 'rice', 'Weight (g)': 200, 'Food category': 'Rice'},
            {'Ingredient': 'chicken', 'Weight (g)': 300, 'Food category': 'Poultry Meat'},
        ], 2)
        self.assertAlmostEqual(result['total'], 3.851)
        self.assertAlmostEqual(result['per_serving'], 1.9255)
        self.assertEqual(result['plant_share'], 40)
        self.assertEqual(result['coverage'], 100)

    def test_unknown_is_not_zero(self):
        result = calculate(ingredient_rows({'ingredients': ['rice', 'salt']}), None)
        self.assertIsNone(result['total'])
        self.assertIsNone(result['per_serving'])
        self.assertIsNone(result['plant_share'])
        self.assertEqual(result['coverage'], 0)

    def test_partial_and_invalid_values(self):
        rows = [{'Ingredient': 'rice', 'Weight (g)': n, 'Food category': 'Rice'}
                for n in [100, -1, float('nan'), float('inf'), None]]
        result = calculate(rows, 0)
        self.assertAlmostEqual(result['total'], .445)
        self.assertEqual(result['coverage'], 20)
        self.assertIsNone(result['per_serving'])

    def test_preserved_details(self):
        rows = ingredient_rows({'ingredients': ['rice'], 'ingredient_details': [
            {'item': 'rice', 'amount': '100 g', 'grams': 100, 'food_category': 'Rice'}]})
        self.assertEqual(rows[0]['Weight (g)'], 100)
        self.assertEqual(rows[0]['Amount'], '100 g')


if __name__ == '__main__':
    unittest.main()
