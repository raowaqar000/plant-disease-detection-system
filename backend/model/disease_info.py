"""
Disease information database — mapped to the 30 classes of:
  Roboflow: floragenic-9v9os / plant-disease-detection-3anip

Class names are used exactly as returned by the model.
"""

# ── Per-class info ─────────────────────────────────────────────────────────────
DISEASE_INFO: dict = {

    # ── HEALTHY LEAVES ─────────────────────────────────────────────────────────
    "Tomato leaf": {
        "display_name": "Healthy Tomato Leaf",
        "plant": "Tomato", "type": "Healthy", "severity": "None",
        "description": "The tomato leaf appears healthy with no visible disease.",
        "symptoms": [],
        "treatment": [],
        "prevention": ["Scout twice weekly", "Rotate crops annually",
                       "Use drip irrigation to keep foliage dry"],
        "urgency": "No action required",
    },
    "Apple leaf": {
        "display_name": "Healthy Apple Leaf",
        "plant": "Apple", "type": "Healthy", "severity": "None",
        "description": "The apple leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Monitor for scab and rust in spring",
                       "Prune annually for airflow"],
        "urgency": "No action required",
    },
    "grape leaf": {
        "display_name": "Healthy Grape Leaf",
        "plant": "Grape", "type": "Healthy", "severity": "None",
        "description": "The grape leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Maintain open canopy through summer pruning",
                       "Monitor for downy and powdery mildew"],
        "urgency": "No action required",
    },
    "Strawberry leaf": {
        "display_name": "Healthy Strawberry Leaf",
        "plant": "Strawberry", "type": "Healthy", "severity": "None",
        "description": "The strawberry leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Renovate beds annually after harvest",
                       "Monitor for Botrytis during wet conditions"],
        "urgency": "No action required",
    },
    "Peach leaf": {
        "display_name": "Healthy Peach Leaf",
        "plant": "Peach", "type": "Healthy", "severity": "None",
        "description": "The peach leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Apply dormant copper sprays before bud break",
                       "Thin fruit to reduce disease pressure"],
        "urgency": "No action required",
    },
    "Cherry leaf": {
        "display_name": "Healthy Cherry Leaf",
        "plant": "Cherry", "type": "Healthy", "severity": "None",
        "description": "The cherry leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Prune dead wood annually",
                       "Maintain balanced fertilization"],
        "urgency": "No action required",
    },
    "Soyabean leaf": {
        "display_name": "Healthy Soybean Leaf",
        "plant": "Soybean", "type": "Healthy", "severity": "None",
        "description": "The soybean leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Practice crop rotation with non-host crops",
                       "Use disease-resistant varieties"],
        "urgency": "No action required",
    },
    "Blueberry leaf": {
        "display_name": "Healthy Blueberry Leaf",
        "plant": "Blueberry", "type": "Healthy", "severity": "None",
        "description": "The blueberry leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Maintain soil pH 4.5–5.5",
                       "Monitor for mummy berry and fungal diseases"],
        "urgency": "No action required",
    },
    "Raspberry leaf": {
        "display_name": "Healthy Raspberry Leaf",
        "plant": "Raspberry", "type": "Healthy", "severity": "None",
        "description": "The raspberry leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Remove old canes after fruiting",
                       "Ensure good drainage and trellis airflow"],
        "urgency": "No action required",
    },
    "Bell_pepper leaf": {
        "display_name": "Healthy Bell Pepper Leaf",
        "plant": "Bell Pepper", "type": "Healthy", "severity": "None",
        "description": "The bell pepper leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Monitor for bacterial spot during warm, wet weather",
                       "Maintain soil pH 6.0–7.0"],
        "urgency": "No action required",
    },
    "Potato leaf": {
        "display_name": "Healthy Potato Leaf",
        "plant": "Potato", "type": "Healthy", "severity": "None",
        "description": "The potato leaf appears healthy.",
        "symptoms": [], "treatment": [],
        "prevention": ["Scout fields weekly during growing season",
                       "Monitor for late blight risk in humid weather"],
        "urgency": "No action required",
    },

    # ── APPLE DISEASES ─────────────────────────────────────────────────────────
    "Apple rust leaf": {
        "display_name": "Cedar Apple Rust",
        "plant": "Apple", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Cedar apple rust (Gymnosporangium juniperi-virginianae) requires two "
            "hosts: apple and Eastern red cedar/juniper. It causes bright orange-yellow "
            "spots on leaves and fruit during spring."
        ),
        "symptoms": [
            "Bright orange-yellow spots on upper leaf surface",
            "Tube-like aecia (spore horns) on leaf undersides",
            "Deformed or spotted fruit",
            "Early defoliation in severe cases",
        ],
        "treatment": [
            "Apply myclobutanil or propiconazole fungicides at petal fall",
            "Remove nearby cedar or juniper host plants if feasible",
            "Apply protective fungicide sprays every 7–10 days during bloom",
        ],
        "prevention": [
            "Plant rust-resistant apple varieties (e.g. Liberty, Redfree)",
            "Avoid planting apple trees near cedars/junipers",
            "Apply preventative fungicide sprays in spring",
        ],
        "urgency": "Treat during spring bloom period",
    },
    "Apple Scab Leaf": {
        "display_name": "Apple Scab",
        "plant": "Apple", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Apple scab (Venturia inaequalis) produces olive-green to brown lesions "
            "on leaves and fruit, leading to premature defoliation and reduced fruit quality."
        ),
        "symptoms": [
            "Olive-green to brown circular spots on leaves",
            "Velvety or fuzzy texture on lesions",
            "Distorted or cracked fruit surface",
            "Premature leaf drop in severe infections",
        ],
        "treatment": [
            "Apply captan, myclobutanil, or mancozeb at bud break",
            "Remove and destroy infected leaves and fruit",
            "Thin fruit clusters to improve air circulation",
            "Apply sulfur-based sprays during wet periods",
        ],
        "prevention": [
            "Plant resistant varieties (Liberty, Enterprise, Redfree)",
            "Rake and dispose of fallen leaves in autumn",
            "Prune trees for good airflow and light penetration",
            "Use drip irrigation instead of overhead watering",
        ],
        "urgency": "Treat within 1–2 weeks",
    },

    # ── BELL PEPPER DISEASE ────────────────────────────────────────────────────
    "Bell_pepper leaf spot": {
        "display_name": "Bacterial Leaf Spot",
        "plant": "Bell Pepper", "type": "Bacterial", "severity": "High",
        "description": (
            "Bacterial spot (Xanthomonas euvesicatoria) causes water-soaked lesions "
            "on leaves and fruit, leading to premature defoliation and significant "
            "yield reduction in warm, wet conditions."
        ),
        "symptoms": [
            "Small, water-soaked spots on leaves that turn dark brown",
            "Yellow halos surrounding leaf lesions",
            "Raised scab-like lesions on fruit",
            "Defoliation leading to sunscald of fruit",
        ],
        "treatment": [
            "Apply copper bactericides mixed with mancozeb",
            "Remove and destroy infected plant material",
            "Reduce overhead watering frequency",
            "Use fixed copper sprays at 7–10 day intervals",
        ],
        "prevention": [
            "Use certified disease-free or treated seed",
            "Rotate crops — avoid pepper in same location for 2+ years",
            "Avoid working in the field when plants are wet",
            "Practice strict sanitation in transplant production",
        ],
        "urgency": "Treat within 1 week",
    },

    # ── CORN (MAIZE) DISEASES ──────────────────────────────────────────────────
    "Corn Gray leaf spot": {
        "display_name": "Gray Leaf Spot",
        "plant": "Corn (Maize)", "type": "Fungal", "severity": "High",
        "description": (
            "Gray leaf spot (Cercospora zeae-maydis) thrives in warm, humid conditions, "
            "causing rectangular lesions that coalesce to blight entire leaves "
            "and significantly reduce grain yield."
        ),
        "symptoms": [
            "Tan to gray rectangular lesions parallel to leaf veins",
            "Lesions with yellow halos in early stages",
            "Coalescing lesions leading to complete leaf blight",
            "Premature senescence of lower leaves first",
        ],
        "treatment": [
            "Apply strobilurin or triazole fungicides at early tasseling",
            "Use foliar fungicides (azoxystrobin, propiconazole) when disease is present",
            "Adjust planting density to improve air circulation",
        ],
        "prevention": [
            "Plant resistant or tolerant hybrid varieties",
            "Rotate crops — avoid consecutive corn plantings",
            "Till crop residue to reduce inoculum",
            "Avoid planting in areas with poor drainage",
        ],
        "urgency": "Treat promptly to protect yield",
    },
    "Corn leaf blight": {
        "display_name": "Northern Leaf Blight",
        "plant": "Corn (Maize)", "type": "Fungal", "severity": "High",
        "description": (
            "Northern leaf blight (Exserohilum turcicum) produces long cigar-shaped "
            "lesions that can devastate leaf tissue during warm, humid weather."
        ),
        "symptoms": [
            "Long, cigar-shaped tan to gray-green lesions (3–15 cm)",
            "Lesions with wavy or irregular edges",
            "Extensive blighting of leaf canopy in severe infections",
            "Dark green, water-soaked lesions in early stages",
        ],
        "treatment": [
            "Apply strobilurin fungicides (azoxystrobin, pyraclostrobin) at tasseling",
            "Use foliar sprays when disease reaches upper leaves",
            "Reduce plant density to improve canopy airflow",
        ],
        "prevention": [
            "Select hybrids with resistance to NLB",
            "Practice crop rotation to reduce soil-borne inoculum",
            "Deep till infected crop residue after harvest",
        ],
        "urgency": "Act immediately — high yield loss potential",
    },
    "Corn rust leaf": {
        "display_name": "Common Rust",
        "plant": "Corn (Maize)", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Common rust (Puccinia sorghi) produces brick-red to brown pustules "
            "on both leaf surfaces. Heavy infections reduce photosynthesis "
            "and can significantly impact yield."
        ),
        "symptoms": [
            "Small, powdery brick-red pustules scattered on both leaf surfaces",
            "Pustules turn dark brown to black as they mature",
            "Yellowing of leaves around pustule clusters",
        ],
        "treatment": [
            "Apply fungicides (mancozeb, chlorothalonil) early in infection",
            "Use triazole fungicides for established infections",
            "Remove heavily infected leaves if localized",
        ],
        "prevention": [
            "Plant rust-resistant hybrid varieties",
            "Monitor fields regularly during humid weather",
            "Apply preventative fungicide sprays in high-risk areas",
        ],
        "urgency": "Monitor closely; treat if spreading rapidly",
    },

    # ── GRAPE DISEASE ──────────────────────────────────────────────────────────
    "grape leaf black rot": {
        "display_name": "Black Rot",
        "plant": "Grape", "type": "Fungal", "severity": "High",
        "description": (
            "Grape black rot (Guignardia bidwellii) is one of the most destructive "
            "grape diseases in humid climates, causing mummified fruit and extensive "
            "crop losses if not managed early."
        ),
        "symptoms": [
            "Tan to brown circular leaf spots with dark borders",
            "Black, shriveled mummified berries on the vine",
            "Black cankers on shoots and tendrils",
            "Small dark pycnidia visible in lesion centers",
        ],
        "treatment": [
            "Apply myclobutanil, mancozeb, or captan from bud break",
            "Remove mummified fruit and infected canes immediately",
            "Spray every 10–14 days during wet weather",
        ],
        "prevention": [
            "Choose resistant varieties where available",
            "Train vines for airflow and light penetration",
            "Clean up and destroy all infected plant material post-harvest",
        ],
        "urgency": "Act immediately — can cause total crop loss",
    },

    # ── POTATO DISEASES ────────────────────────────────────────────────────────
    "Potato leaf early blight": {
        "display_name": "Early Blight",
        "plant": "Potato", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Early blight (Alternaria solani) primarily affects older leaves, "
            "causing distinctive target-board lesions. It reduces photosynthetic "
            "capacity and can significantly affect tuber yield."
        ),
        "symptoms": [
            "Dark brown circular lesions with concentric rings (target pattern)",
            "Yellow halo surrounding the lesions",
            "Lower and older leaves affected first",
            "Premature defoliation starting from the bottom of the plant",
        ],
        "treatment": [
            "Apply chlorothalonil, mancozeb, or azoxystrobin fungicides",
            "Remove and destroy infected lower leaves",
            "Apply foliar sprays at 7–14 day intervals",
            "Ensure adequate potassium nutrition",
        ],
        "prevention": [
            "Use certified disease-free seed potatoes",
            "Rotate crops — minimum 3-year rotation",
            "Plant in well-drained soil with good air circulation",
            "Avoid overhead irrigation; use drip or furrow irrigation",
        ],
        "urgency": "Treat within 2 weeks",
    },
    "Potato leaf late blight": {
        "display_name": "Late Blight",
        "plant": "Potato", "type": "Fungal/Oomycete", "severity": "Critical",
        "description": (
            "Late blight (Phytophthora infestans) caused the Irish Potato Famine. "
            "It can destroy an entire crop within days under cool, wet conditions."
        ),
        "symptoms": [
            "Water-soaked, pale green to brown irregular lesions on leaves",
            "White fuzzy sporulation on leaf undersides in humid conditions",
            "Dark brown, firm rot extending into tubers",
            "Rapid collapse and blackening of entire plant in severe cases",
        ],
        "treatment": [
            "Apply mancozeb, chlorothalonil, or metalaxyl-M immediately",
            "Use systemic fungicides (cymoxanil, fluopicolide) for active infections",
            "Remove and destroy infected plant material away from field",
            "Apply copper hydroxide as a protective spray",
        ],
        "prevention": [
            "Use certified blight-resistant varieties",
            "Plant only certified disease-free seed potatoes",
            "Destroy volunteer potato plants",
            "Monitor weather forecasts — blight thrives in cool, wet weather",
        ],
        "urgency": "CRITICAL — Act immediately to prevent total crop loss",
    },

    # ── SQUASH DISEASE ─────────────────────────────────────────────────────────
    "Squash Powdery mildew leaf": {
        "display_name": "Powdery Mildew",
        "plant": "Squash", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Squash powdery mildew (Podosphaera xanthii) forms white powder on "
            "leaves, reducing photosynthesis and weakening plants."
        ),
        "symptoms": [
            "White powdery patches on upper and lower leaf surfaces",
            "Yellowing and browning of affected leaf tissue",
            "Distorted new growth in severe infections",
            "Premature leaf senescence and vine decline",
        ],
        "treatment": [
            "Apply potassium bicarbonate, neem oil, or sulfur fungicides",
            "Use myclobutanil or trifloxystrobin for resistant strains",
            "Remove heavily infected leaves to slow spread",
        ],
        "prevention": [
            "Plant in full sun with good air circulation",
            "Choose powdery mildew-resistant squash varieties",
            "Avoid excessive nitrogen fertilization",
            "Water at the base of plants in the morning",
        ],
        "urgency": "Treat within 1–2 weeks",
    },

    # ── TOMATO DISEASES ────────────────────────────────────────────────────────
    "Tomato Early blight leaf": {
        "display_name": "Early Blight",
        "plant": "Tomato", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Tomato early blight (Alternaria solani) causes the characteristic "
            "bulls-eye concentric ring pattern on older leaves, progressing upward."
        ),
        "symptoms": [
            "Dark brown lesions with concentric rings (target/bulls-eye pattern)",
            "Yellow halo surrounding brown lesions",
            "Lower leaves affected first, progressing upward",
            "Stem lesions (collar rot) at soil level in young plants",
        ],
        "treatment": [
            "Apply chlorothalonil or mancozeb fungicides",
            "Use azoxystrobin or difenoconazole for resistant strains",
            "Remove infected lower leaves promptly",
            "Mulch around plants to reduce soil splash",
        ],
        "prevention": [
            "Use resistant or tolerant varieties",
            "Rotate crops annually",
            "Water at the base of plants to keep foliage dry",
            "Stake or cage plants to improve air circulation",
        ],
        "urgency": "Treat within 2 weeks",
    },
    "Tomato leaf bacterial spot": {
        "display_name": "Bacterial Spot",
        "plant": "Tomato", "type": "Bacterial", "severity": "High",
        "description": (
            "Tomato bacterial spot (Xanthomonas vesicatoria) causes small "
            "water-soaked leaf spots and raised scab-like fruit lesions. "
            "It spreads rapidly during warm, wet conditions."
        ),
        "symptoms": [
            "Small, water-soaked spots on leaves with yellow halos",
            "Spots turn dark brown to black with greasy centers",
            "Raised, rough, scab-like lesions on green fruit",
            "Defoliation exposing fruit to sunscald",
        ],
        "treatment": [
            "Apply copper bactericides mixed with mancozeb",
            "Use streptomycin sulfate in severe cases (where permitted)",
            "Remove infected leaves and fruit",
            "Reduce overhead irrigation frequency",
        ],
        "prevention": [
            "Use certified disease-free or treated seed",
            "Avoid working in fields when plants are wet",
            "Rotate crops — minimum 2-year rotation away from solanaceous crops",
            "Destroy crop residue after harvest",
        ],
        "urgency": "Treat within 1 week",
    },
    "Tomato leaf late blight": {
        "display_name": "Late Blight",
        "plant": "Tomato", "type": "Fungal/Oomycete", "severity": "Critical",
        "description": (
            "Tomato late blight (Phytophthora infestans) can destroy plants within "
            "days. It produces pale green water-soaked lesions with white fuzzy "
            "sporulation in humid conditions."
        ),
        "symptoms": [
            "Pale green, water-soaked spots on leaves that turn brown",
            "White mold growth on undersides of leaves in humid conditions",
            "Dark, oily-looking lesions on stems",
            "Brown, firm rot on green fruit with rough surface",
        ],
        "treatment": [
            "Apply metalaxyl-M + mancozeb or chlorothalonil immediately",
            "Use cymoxanil-based products for active infections",
            "Remove and destroy all infected plant material",
            "Do NOT compost infected material",
        ],
        "prevention": [
            "Use resistant varieties (e.g. Defiant, Mountain Magic)",
            "Avoid overhead irrigation",
            "Monitor blight forecasting services during cool, wet weather",
            "Apply preventative copper sprays in high-risk conditions",
        ],
        "urgency": "CRITICAL — Act immediately",
    },
    "Tomato leaf mosaic virus": {
        "display_name": "Tomato Mosaic Virus (ToMV)",
        "plant": "Tomato", "type": "Viral", "severity": "High",
        "description": (
            "Tomato Mosaic Virus is highly contagious and spreads through mechanical "
            "contact, infected seed, and contaminated tools. It causes mosaic "
            "patterns and reduces fruit quality."
        ),
        "symptoms": [
            "Light and dark green mottled mosaic pattern on leaves",
            "Leaf distortion and fern-leaf appearance",
            "Stunted plant growth",
            "Yellow spots or streaks on fruit",
        ],
        "treatment": [
            "No curative treatment available — remove infected plants",
            "Disinfect tools with 10% bleach or 70% alcohol between plants",
            "Wash hands thoroughly before handling healthy plants",
        ],
        "prevention": [
            "Use certified virus-free seed or ToMV-resistant transplants",
            "Disinfect all tools, pots, and equipment regularly",
            "Avoid tobacco products near tomato plants",
            "Control aphid and thrip vectors",
        ],
        "urgency": "Act immediately — highly contagious",
    },
    "Tomato leaf yellow virus": {
        "display_name": "Yellow Leaf Curl Virus (TYLCV)",
        "plant": "Tomato", "type": "Viral", "severity": "Critical",
        "description": (
            "Tomato Yellow Leaf Curl Virus (TYLCV) is transmitted by the silverleaf "
            "whitefly (Bemisia tabaci). Infected plants are severely stunted and "
            "rarely produce marketable fruit."
        ),
        "symptoms": [
            "Upward curling and yellowing of young leaves",
            "Severe stunting of plant growth",
            "Small, chlorotic (yellowed) leaves",
            "Reduced or absent fruit set",
        ],
        "treatment": [
            "No curative treatment — infected plants should be removed",
            "Control whitefly populations with imidacloprid or spiromesifen",
            "Use yellow sticky traps to monitor whitefly levels",
            "Apply reflective mulch to deter whitefly landing",
        ],
        "prevention": [
            "Plant TYLCV-resistant tomato varieties",
            "Use insect-proof nets in transplant nurseries",
            "Implement strict whitefly management programs",
            "Remove and destroy infected plants immediately",
        ],
        "urgency": "CRITICAL — Remove infected plants immediately",
    },
    "Tomato mold leaf": {
        "display_name": "Leaf Mold",
        "plant": "Tomato", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Tomato leaf mold (Passalora fulva) is common in high-humidity "
            "environments like greenhouses, causing olive-green sporulation "
            "on leaf undersides."
        ),
        "symptoms": [
            "Pale green to yellow spots on upper leaf surface",
            "Olive-green to gray velvety mold on leaf undersides",
            "Leaves curl, turn brown, and may die",
        ],
        "treatment": [
            "Reduce humidity by improving ventilation",
            "Apply chlorothalonil, mancozeb, or copper fungicides",
            "Remove infected leaves to slow spread",
        ],
        "prevention": [
            "Use resistant greenhouse varieties",
            "Maintain humidity below 85%",
            "Ensure adequate ventilation and plant spacing",
        ],
        "urgency": "Treat within 1–2 weeks",
    },
    "Tomato Septoria leaf spot": {
        "display_name": "Septoria Leaf Spot",
        "plant": "Tomato", "type": "Fungal", "severity": "Moderate",
        "description": (
            "Septoria leaf spot (Septoria lycopersici) produces distinctive small "
            "circular spots with light centers and dark borders. "
            "It spreads upward from lower leaves."
        ),
        "symptoms": [
            "Small circular spots (3–5 mm) with white or grey centers",
            "Dark brown to black borders around spots",
            "Small black specks (pycnidia) visible in lesion centers",
            "Lower leaves affected first, spreading upward",
        ],
        "treatment": [
            "Apply chlorothalonil, mancozeb, or copper fungicides",
            "Remove infected lower leaves immediately",
            "Apply fungicides every 7–10 days during wet weather",
        ],
        "prevention": [
            "Rotate crops — avoid tomatoes in same location for 3 years",
            "Mulch around plants to prevent soil splash",
            "Stake plants to keep leaves off the ground",
            "Water in the morning using drip irrigation",
        ],
        "urgency": "Treat within 2 weeks",
    },
    "Tomato two spotted spider mites leaf": {
        "display_name": "Two-Spotted Spider Mite",
        "plant": "Tomato", "type": "Pest", "severity": "Moderate",
        "description": (
            "Two-spotted spider mites (Tetranychus urticae) are tiny arachnids "
            "that cause stippling, bronzing, and webbing on tomato leaves. "
            "Populations explode in hot, dry conditions."
        ),
        "symptoms": [
            "Tiny yellow or white stippling on upper leaf surface",
            "Fine silky webbing on leaf undersides and between leaves",
            "Bronzing or russeting of affected leaves",
            "Leaf drop in severe infestations",
        ],
        "treatment": [
            "Apply insecticidal soap or neem oil",
            "Use abamectin or bifenazate miticides for heavy infestations",
            "Introduce predatory mites (Phytoseiulus persimilis) as biocontrol",
            "Spray plant undersides thoroughly",
        ],
        "prevention": [
            "Maintain adequate soil moisture — drought favors mites",
            "Monitor undersides of leaves weekly in hot weather",
            "Avoid broad-spectrum insecticides that kill natural enemies",
        ],
        "urgency": "Treat promptly — populations double every few days",
    },
}

# ── Fallback ───────────────────────────────────────────────────────────────────
_DEFAULT_INFO = {
    "display_name": "Unknown Condition",
    "plant": "Unknown", "type": "Unknown", "severity": "Unknown",
    "description": (
        "This condition was not recognised in the database. "
        "Please consult a local agricultural extension service for diagnosis."
    ),
    "symptoms": ["Refer to a local agricultural expert for evaluation"],
    "treatment": ["Consult a plant pathologist or agricultural extension service"],
    "prevention": ["Regular scouting and monitoring", "Maintain overall plant health"],
    "urgency": "Consult an expert",
}

SEVERITY_ORDER = {"None": 0, "Low": 1, "Moderate": 2, "High": 3, "Critical": 4, "Unknown": 2}


def get_disease_info(class_name: str) -> dict:
    """Return structured disease info for a given model class name."""
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]
    # Case-insensitive fallback
    for key in DISEASE_INFO:
        if key.lower() == class_name.lower().strip():
            return DISEASE_INFO[key]
    return _DEFAULT_INFO.copy()


def is_healthy(class_name: str) -> bool:
    info = get_disease_info(class_name)
    return info.get("severity") == "None"
