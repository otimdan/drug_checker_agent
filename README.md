# DrugCheck — Drug Interaction Checker

A clinical pharmacology tool that checks drug interactions with context-specific guidance for East African prescribing practices, particularly calibrated for Uganda's Essential Medicines List (EDL).

## Overview

DrugCheck is an AI-powered web application that helps clinicians quickly assess potential drug interactions. It provides:

- **Drug Profiles**: Pharmacological class, common uses, monitoring requirements, and EDL status
- **Interaction Severity**: Classified as contraindicated, major, moderate, or minor
- **Clinical Guidance**: Mechanism, clinical effects, and management recommendations
- **Uganda-Specific Context**: Relevance to local prescribing practices and available alternatives

## Features

- ✅ Multi-drug interaction checking (up to 8 drugs at once)
- ✅ Detailed drug profiles with Uganda EDL status
- ✅ Severity-based color-coded results (red for contraindicated, orange for major, etc.)
- ✅ Pharmacological mechanism explanations
- ✅ Clinical management recommendations
- ✅ East African prescribing practice context
- ✅ Real-time processing with streaming responses
- ✅ Clean, intuitive web interface

## Technology Stack

- **Backend**: FastAPI (Python)
- **AI Model**: Google Gemini 2.5 Flash with Agent Development Kit (ADK)
- **Frontend**: HTML/CSS/JavaScript with Jinja2 templating
- **Session Management**: In-Memory Session Service
- **Data Validation**: Pydantic

## Project Structure

```
drugInt_agent/
├── main.py              # FastAPI application and routes
├── agent.py             # AI agent configuration and output schemas
├── __init__.py          # Package initialization
├── templates/
│   └── index.html       # Frontend UI
├── static/              # Static assets (CSS, JS, images)
└── README.md            # This file
```

## Setup Instructions

### Prerequisites

- Python 3.9+
- FastAPI
- Google ADK and Genai packages
- Virtual environment (recommended)

### Installation

1. **Clone or navigate to the project directory**:

   ```bash
   cd drugInt_agent
   ```

2. **Create and activate a virtual environment**:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install fastapi uvicorn python-dotenv google-adk google-genai pydantic jinja2
   ```

4. **Set up environment variables**:
   - Create a `.env` file in the project root
   - Add your Google API credentials (required for ADK and Gemini API)

### Running the Application

```bash
uvicorn main:app --reload
```

The application will be available at `http://localhost:8000`

## API Endpoints

### `GET /`

Returns the main HTML interface.

**Response**: HTML page with the DrugCheck UI

### `POST /check`

Checks drug interactions for a list of drugs.

**Request Body**:

```json
{
  "drugs": ["metformin", "lisinopril", "atorvastatin"]
}
```

**Response**:

```json
{
  "drugProfiles": [
    {
      "name": "metformin",
      "drugClass": "Biguanide",
      "commonUses": ["Type 2 diabetes", "Polycystic ovary syndrome"],
      "onUgandaEDL": true,
      "keyMonitoring": "Renal function (eGFR)"
    }
  ],
  "overallSafety": "safe|caution|avoid",
  "overallSummary": "Plain-English summary of interactions",
  "interactions": [
    {
      "drug1": "drug1_name",
      "drug2": "drug2_name",
      "severity": "contraindicated|major|moderate|minor",
      "mechanism": "Mechanism description",
      "clinicalEffect": "What happens clinically",
      "management": "How to manage it",
      "ugandaRelevance": "Relevance to Uganda"
    }
  ],
  "noInteractionNote": "Confirmation if no interactions found",
  "clinicalPearls": ["Practical tip 1", "Practical tip 2"]
}
```

## Usage

1. **Open the web interface** at `http://localhost:8000`
2. **Enter drug names** in the input fields (generic names preferred)
3. **Click "Check Interactions"** to run the analysis
4. **Review results**:
   - Drug profiles for each medication
   - Overall safety assessment
   - Pairwise interactions (if any)
   - Management recommendations
   - Clinical pearls for East African practice

## Data Structures

### DrugProfile

- `name`: Generic drug name
- `drugClass`: Pharmacological class
- `commonUses`: 2-4 common clinical uses in Uganda
- `onUgandaEDL`: Whether the drug is on Uganda's Essential Drugs List
- `keyMonitoring`: Most important monitoring parameter

### DrugInteraction

- `drug1`, `drug2`: Drug names
- `severity`: One of `contraindicated`, `major`, `moderate`, `minor`
- `mechanism`: Pharmacological mechanism
- `clinicalEffect`: Clinical manifestations
- `management`: Recommended action
- `ugandaRelevance`: Local context and alternatives

### InteractionCheckOutput

- `drugProfiles`: Array of drug profiles
- `overallSafety`: Safe, caution, or avoid
- `overallSummary`: Plain-English safety summary
- `interactions`: Array of pairwise interactions
- `noInteractionNote`: Reassurance if no interactions found
- `clinicalPearls`: Practical prescribing tips

## Configuration

The application is configured with:

- **Model**: Gemini 2.5 Flash
- **App Name**: DrugCheck
- **User ID**: clinician
- **Max drugs per check**: 8
- **Max interactions returned**: 10

## Session Management

Each session is tracked with:

- Unique session ID
- App name (DrugCheck)
- User ID (clinician)
- In-memory state storage

Sessions are created on application startup and used for multi-turn interactions.

## CORS Configuration

The application allows requests from all origins (`allow_origins=["*"]`). Update this in production for security.

## Error Handling

The API returns appropriate HTTP error codes:

- `400 Bad Request`: Missing or invalid drug list
- `500 Internal Server Error`: Agent processing or output parsing errors

## Development

### Adding New Features

1. **Update agent.py** for new output schemas or fields
2. **Update main.py** for new endpoints or logic
3. **Update templates/index.html** for frontend changes
4. **Test with sample drug combinations**

### Testing

Test the API with curl or Postman:

```bash
curl -X POST http://localhost:8000/check \
  -H "Content-Type: application/json" \
  -d '{"drugs": ["paracetamol", "ibuprofen"]}'
```

## Notes

- Drug names should be generic names (e.g., "paracetamol" not "Panadol")
- The system is calibrated for East African prescribing context
- Uganda Essential Medicines List data is incorporated in responses
- Results are generated using AI and should be verified by clinical judgment

## License

[Add your license information here]

## Support

For issues, questions, or contributions, please [specify contact or contribution method].

---

**Disclaimer**: DrugCheck is a clinical decision support tool. Always verify drug interactions through official sources and apply clinical judgment. Not intended as a substitute for professional medical advice.
