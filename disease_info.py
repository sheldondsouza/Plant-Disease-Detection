disease_data = {
    'Apple___Apple_scab': {
        'description': 'Fungal disease causing dark olive-green spots on leaves.',
        'organic': 'Neem oil spray and remove infected leaves.',
        'chemical': 'Apply captan or sulfur fungicide.',
        'prevention': 'Ensure proper spacing and prune trees to improve air circulation.'
    },
    'Apple___Black_rot': {
        'description': 'Fungal disease causing brown circular spots on leaves and fruit rot.',
        'organic': 'Remove and destroy mummified fruit and infected wood.',
        'chemical': 'Apply fungicides like Captan or Mancozeb early in the season.',
        'prevention': 'Prune dead wood and maintain orchard hygiene.'
    },
    'Apple___Cedar_apple_rust': {
        'description': 'Fungal disease causing yellow-orange spots on leaves.',
        'organic': 'Remove nearby cedar trees which act as alternate hosts.',
        'chemical': 'Apply myclobutanil or propiconazole fungicides.',
        'prevention': 'Plant rust-resistant apple varieties.'
    },
    'Apple___healthy': {
        'description': 'The apple plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Background_without_leaves': {
        'description': 'No leaf detected in the image.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'N/A'
    },
    'Blueberry___healthy': {
        'description': 'The blueberry plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Maintain acidic soil pH and regular watering.'
    },
    'Cherry___Powdery_mildew': {
        'description': 'Fungal disease causing white powdery growth on leaves.',
        'organic': 'Spray with baking soda solution or neem oil.',
        'chemical': 'Apply sulfur-based or myclobutanil fungicides.',
        'prevention': 'Ensure good air circulation and avoid overhead watering.'
    },
    'Cherry___healthy': {
        'description': 'The cherry plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Corn___Cercospora_leaf_spot Gray_leaf_spot': {
        'description': 'Fungal disease causing rectangular, gray-to-tan lesions on leaves.',
        'organic': 'Crop rotation and deep plowing of crop residues.',
        'chemical': 'Apply foliar fungicides such as azoxystrobin.',
        'prevention': 'Plant resistant corn hybrids.'
    },
    'Corn___Common_rust': {
        'description': 'Fungal disease causing reddish-brown pustules on leaves.',
        'organic': 'Use resistant varieties; rust rarely requires chemical treatment in organic farming.',
        'chemical': 'Apply fungicides like pyraclostrobin if severe.',
        'prevention': 'Plant rust-resistant hybrids.'
    },
    'Corn___Northern_Leaf_Blight': {
        'description': 'Fungal disease causing long, elliptical, grayish-green or tan lesions.',
        'organic': 'Crop rotation and tillage to bury crop debris.',
        'chemical': 'Apply mancozeb or propiconazole fungicides.',
        'prevention': 'Use resistant hybrids and manage crop residue.'
    },
    'Corn___healthy': {
        'description': 'The corn plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Maintain balanced fertilization and regular watering.'
    },
    'Grape___Black_rot': {
        'description': 'Fungal disease causing circular brown spots with dark borders.',
        'organic': 'Prune for canopy management and remove mummies.',
        'chemical': 'Apply mancozeb or captan fungicides.',
        'prevention': 'Ensure good air circulation and sanitation.'
    },
    'Grape___Esca_(Black_Measles)': {
        'description': 'Fungal trunk disease causing tiger-stripe patterns on leaves.',
        'organic': 'Remove and burn infected vines.',
        'chemical': 'No highly effective chemical cure; focus on prevention.',
        'prevention': 'Protect pruning wounds with pruning sealers.'
    },
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {
        'description': 'Fungal disease causing large irregular brown spots on leaves.',
        'organic': 'Remove infected leaves and improve air flow.',
        'chemical': 'Apply copper-based fungicides.',
        'prevention': 'Ensure proper vine spacing and canopy management.'
    },
    'Grape___healthy': {
        'description': 'The grape plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Orange___Haunglongbing_(Citrus_greening)': {
        'description': 'Bacterial disease causing yellow shoots, mottling, and misshapen fruit.',
        'organic': 'Control Asian citrus psyllid with parasitic wasps.',
        'chemical': 'Use insecticides to control the psyllid vector.',
        'prevention': 'Plant disease-free trees and monitor for psyllids.'
    },
    'Peach___Bacterial_spot': {
        'description': 'Bacterial disease causing angular purple-red spots on leaves.',
        'organic': 'Plant resistant varieties and use copper sprays early.',
        'chemical': 'Apply copper or oxytetracycline bactericides.',
        'prevention': 'Avoid planting near infected orchards.'
    },
    'Peach___healthy': {
        'description': 'The peach plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Pepper,_bell___Bacterial_spot': {
        'description': 'Bacterial disease causing small, water-soaked spots on leaves.',
        'organic': 'Use disease-free seeds and rotate crops.',
        'chemical': 'Apply copper-based bactericides.',
        'prevention': 'Avoid overhead irrigation and working in wet fields.'
    },
    'Pepper,_bell___healthy': {
        'description': 'The bell pepper plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Potato___Early_blight': {
        'description': 'Fungal disease causing concentric brown rings on leaves.',
        'organic': 'Crop rotation and compost tea.',
        'chemical': 'Apply chlorothalonil or mancozeb.',
        'prevention': 'Provide adequate fertilization and avoid plant stress.'
    },
    'Potato___Late_blight': {
        'description': 'Water-mold disease causing dark lesions and rotting.',
        'organic': 'Copper sprays and destroy infected plants.',
        'chemical': 'Apply chlorothalonil or fluopicolide.',
        'prevention': 'Plant certified disease-free seed potatoes.'
    },
    'Potato___healthy': {
        'description': 'The potato plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Raspberry___healthy': {
        'description': 'The raspberry plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Prune old canes to ensure good air flow.'
    },
    'Soybean___healthy': {
        'description': 'The soybean plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard crop rotation and care.'
    },
    'Squash___Powdery_mildew': {
        'description': 'Fungal disease causing white powdery spots on leaves.',
        'organic': 'Spray with milk solution or neem oil.',
        'chemical': 'Apply sulfur or potassium bicarbonate fungicides.',
        'prevention': 'Plant resistant varieties and space plants properly.'
    },
    'Strawberry___Leaf_scorch': {
        'description': 'Fungal disease causing irregular purple-to-brown spots.',
        'organic': 'Remove infected leaves and improve drainage.',
        'chemical': 'Apply captan or myclobutanil.',
        'prevention': 'Use drip irrigation to keep foliage dry.'
    },
    'Strawberry___healthy': {
        'description': 'The strawberry plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    },
    'Tomato___Bacterial_spot': {
        'description': 'Bacterial disease causing dark, water-soaked spots on leaves.',
        'organic': 'Crop rotation and use disease-free seed.',
        'chemical': 'Apply copper-based sprays.',
        'prevention': 'Avoid overhead watering and handle plants when dry.'
    },
    'Tomato___Early_blight': {
        'description': 'Fungal disease causing bullseye-patterned brown spots.',
        'organic': 'Remove affected lower leaves and mulch.',
        'chemical': 'Apply chlorothalonil or copper fungicides.',
        'prevention': 'Ensure proper spacing and staking.'
    },
    'Tomato___Late_blight': {
        'description': 'Serious water-mold disease causing rapid wilting and dark lesions.',
        'organic': 'Remove and destroy affected plants immediately.',
        'chemical': 'Apply preventative copper or chlorothalonil.',
        'prevention': 'Keep foliage dry and use resistant varieties.'
    },
    'Tomato___Leaf_Mold': {
        'description': 'Fungal disease causing pale green to yellow spots with olive-green mold underneath.',
        'organic': 'Improve ventilation and use copper spray.',
        'chemical': 'Apply chlorothalonil or mancozeb.',
        'prevention': 'Space plants adequately and prune lower leaves.'
    },
    'Tomato___Septoria_leaf_spot': {
        'description': 'Fungal disease causing numerous small circular spots with dark borders.',
        'organic': 'Remove infected leaves and avoid overhead watering.',
        'chemical': 'Apply chlorothalonil-based fungicides.',
        'prevention': 'Mulch around the base of the plant.'
    },
    'Tomato___Spider_mites Two-spotted_spider_mite': {
        'description': 'Pest causing tiny yellow spots on leaves and fine webbing.',
        'organic': 'Use insecticidal soap, neem oil, or predatory mites.',
        'chemical': 'Apply abamectin or bifenthrin miticides.',
        'prevention': 'Keep plants well-watered, as mites thrive in hot, dry conditions.'
    },
    'Tomato___Target_Spot': {
        'description': 'Fungal disease causing concentric rings on leaves and fruit.',
        'organic': 'Ensure good air circulation and prune plants.',
        'chemical': 'Apply mancozeb or chlorothalonil.',
        'prevention': 'Use drip irrigation to keep foliage dry.'
    },
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
        'description': 'Viral disease transmitted by whiteflies causing stunted growth and yellow curled leaves.',
        'organic': 'Use reflective mulches and neem oil for whiteflies.',
        'chemical': 'Apply insecticides like imidacloprid for whitefly control.',
        'prevention': 'Plant resistant varieties and control whitefly populations.'
    },
    'Tomato___Tomato_mosaic_virus': {
        'description': 'Viral disease causing mottled light and dark green patterns on leaves.',
        'organic': 'Remove and destroy infected plants. Wash hands and tools.',
        'chemical': 'No chemical cure for viral diseases.',
        'prevention': 'Disinfect tools and avoid smoking near plants (tobacco mosaic transfer).'
    },
    'Tomato___healthy': {
        'description': 'The tomato plant is healthy.',
        'organic': 'N/A',
        'chemical': 'N/A',
        'prevention': 'Continue standard care and monitoring.'
    }
}