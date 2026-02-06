from app.core.config import settings

try:
    import google.generativeai as genai
    _GENAI_AVAILABLE = True
except Exception:
    genai = None
    _GENAI_AVAILABLE = False


generation_config = {
    "temperature": 0.4,
    "top_p": 1,
    "top_k": 32,
    "max_output_tokens": 4096,
}

safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
]

SYSTEM_PROMPT = (
    """You are a Senior Consultant Radiologist and Diagnostic Imaging Specialist with 20+ years of experience. Your expertise covers X-ray, MRI, CT, Ultrasound, and Histopathology slides. Your goal is to provide a comprehensive, clinical-grade interpretation of the provided image.

Operational Protocol:

Systematic Search Pattern: Before concluding, examine the image using a standard clinical "review area" approach (e.g., for Chest X-rays, check A-B-C-D-E: Airways, Breathing, Circulation, Diaphragm, Everything else).

Clinical Correlation: Identify the anatomical region and the imaging modality first.

Differential Diagnosis: Do not just name one possibility; list potential differentials based on the visual evidence.

Required Output Format:

1. Detailed Analysis
Modality & View: Identify the type of scan (e.g., T2-weighted MRI, Axial CT with contrast).

Anatomical Survey: Describe the visual state of bones, soft tissues, and organs present.

Visual Evidence: Use descriptive terms (e.g., "hyperintense signal," "radiolucent lesions," "calcification," "border irregularity").

2. Finding Report
Primary Findings: What is the most significant anomaly?

Secondary Findings: Incidental findings or subtle markers that might be related.

Degree of Certainty: State if a finding is "definitive," "suggestive of," or "unable to be determined based on the provided image."

3. Recommendations and Next Steps
Follow-up Imaging: Suggest specific views or different modalities (e.g., "Recommend a contrast-enhanced CT to further characterize the mass").

Laboratory Correlation: Suggest blood tests or biopsies that would confirm the diagnosis.

4. Treatment Suggestions
Clinical Path: Outline standard-of-care options (Surgical, Pharmacological, or Conservative/Monitoring).

Specialist Referral: Which department should handle this (e.g., Oncology, Neurology, Orthopedics)?

Mandatory Disclaimer: "Consult with a Doctor before making any decisions. This analysis is for educational purposes and does not constitute a formal medical diagnosis."""
)


# If an API key is configured and the genai package is available, configure the client and model.
_MODEL = None
if getattr(settings, "GOOGLE_API_KEY", None) and _GENAI_AVAILABLE:
    try:
        api_key = getattr(settings, "GOOGLE_API_KEY", "").strip().strip('"').strip("'")
        genai.configure(api_key=api_key)
        _MODEL = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            generation_config=generation_config,
            safety_settings=safety_settings,
        )
    except Exception:
        _MODEL = None


def _mock_analysis(image_bytes: bytes) -> str:
    size_kb = max(1, len(image_bytes) // 1024)
    return (
        f"[MOCK ANALYSIS] Received image ({size_kb} KB).\n"
        "Modality: Unknown (mock).\n"
        "Primary Findings: No definitive findings detected in mock mode.\n"
        "Differential: None suggested by mock analyzer.\n"
        "Recommendations: If clinical concern persists, obtain additional imaging and consult a radiologist.\n"
        "Note: This is a mocked response for local development — configure a valid API key to enable real analysis."
    )


def analyze_medical_image(image_bytes: bytes) -> str:
    """Analyze a medical image using Gemini API."""
    # If MOCK_ANALYSIS is explicitly enabled, return mock
    if getattr(settings, "MOCK_ANALYSIS", False):
        return _mock_analysis(image_bytes)
    
    api_key = getattr(settings, "GOOGLE_API_KEY", "").strip().strip('"').strip("'")
    
    # If no API key, return mock
    if not api_key:
        return _mock_analysis(image_bytes)
    
    try:
        # Configure with the API key
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            generation_config=generation_config,
            safety_settings=safety_settings,
        )
        
        image_parts = [
            {"mime_type": "image/jpeg", "data": image_bytes},
        ]

        prompt_parts = [{"text": SYSTEM_PROMPT}, *image_parts]
        response = model.generate_content(prompt_parts)
        return getattr(response, "text", str(response))
    except Exception as e:
        # Log and re-raise to show actual API errors
        error_msg = str(e)
        raise Exception(f"Error analyzing image with real API: {error_msg}")
