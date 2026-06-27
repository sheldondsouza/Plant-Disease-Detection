fertilizer_data = {
    'Apple': {
        'recommendation': 'Use a balanced fertilizer with equal N-P-K (e.g., 10-10-10) in early spring.',
        'npk': 'N: 10, P: 10, K: 10',
        'notes': 'For diseased trees, focus on potassium (K) to improve disease resistance.'
    },
    'Blueberry': {
        'recommendation': 'Use fertilizers formulated for acid-loving plants (e.g., ammonium sulfate).',
        'npk': 'N: 10, P: 5, K: 5',
        'notes': 'Avoid nitrate-based fertilizers as blueberries prefer ammonium.'
    },
    'Cherry': {
        'recommendation': 'Apply low-nitrogen fertilizer unless growth is poor.',
        'npk': 'N: 5, P: 10, K: 10',
        'notes': 'Excessive nitrogen can promote powdery mildew.'
    },
    'Corn': {
        'recommendation': 'High nitrogen requirement. Apply side-dressing of nitrogen when corn is knee-high.',
        'npk': 'N: 20, P: 10, K: 10',
        'notes': 'Ensure adequate phosphorus for root development to resist blights.'
    },
    'Grape': {
        'recommendation': 'Grapes need little fertilizer. Use balanced NPK if soil is deficient.',
        'npk': 'N: 10, P: 10, K: 10',
        'notes': 'Potassium is critical for fruit quality and disease resistance.'
    },
    'Orange': {
        'recommendation': 'Citrus-specific fertilizer with micronutrients (zinc, iron, manganese).',
        'npk': 'N: 13, P: 7, K: 13',
        'notes': 'For greening, foliar sprays of micronutrients can help manage symptoms.'
    },
    'Peach': {
        'recommendation': 'Balanced fertilizer applied in early spring.',
        'npk': 'N: 10, P: 10, K: 10',
        'notes': 'Avoid high nitrogen late in the season to prevent winter injury and diseases.'
    },
    'Pepper,_bell': {
        'recommendation': 'High phosphorus and potassium for blooming and fruiting.',
        'npk': 'N: 5, P: 10, K: 10',
        'notes': 'Excess nitrogen causes lush foliage which is prone to bacterial spot.'
    },
    'Potato': {
        'recommendation': 'High potassium and moderate nitrogen.',
        'npk': 'N: 10, P: 20, K: 20',
        'notes': 'Potassium helps tubers resist early and late blight.'
    },
    'Raspberry': {
        'recommendation': 'Balanced fertilizer in spring before new growth.',
        'npk': 'N: 10, P: 10, K: 10',
        'notes': 'Organic compost is highly recommended.'
    },
    'Soybean': {
        'recommendation': 'Requires phosphorus and potassium. Inoculate seeds for nitrogen fixation.',
        'npk': 'N: 0, P: 20, K: 20',
        'notes': 'Soybeans fix their own nitrogen; do not add excess N.'
    },
    'Squash': {
        'recommendation': 'Rich compost or balanced fertilizer before planting.',
        'npk': 'N: 10, P: 10, K: 10',
        'notes': 'Avoid overhead watering when applying water-soluble fertilizers.'
    },
    'Strawberry': {
        'recommendation': 'Balanced fertilizer in early spring and after harvest.',
        'npk': 'N: 10, P: 10, K: 10',
        'notes': 'Avoid high nitrogen to reduce leaf scorch and fruit rot.'
    },
    'Tomato': {
        'recommendation': 'Low nitrogen, high phosphorus, and high potassium to promote fruiting.',
        'npk': 'N: 5, P: 10, K: 10',
        'notes': 'Provide calcium (e.g., bone meal) to prevent blossom end rot and improve resilience.'
    }
}

def get_fertilizer_info(disease_name):
    # Extract the plant name from the disease string (e.g., 'Apple___Apple_scab' -> 'Apple')
    plant_name = disease_name.split('___')[0]
    
    if plant_name in fertilizer_data:
        return fertilizer_data[plant_name]
    else:
        return {
            'recommendation': 'Use a balanced 10-10-10 fertilizer.',
            'npk': 'N: 10, P: 10, K: 10',
            'notes': 'Ensure soil is well-draining.'
        }
