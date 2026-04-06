from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel, Field
from typing import Literal


class DrugInteraction(BaseModel):
    drug1: str = Field(description="First drug name, generic name preferred")
    drug2: str = Field(description="Second drug name, generic name preferred")
    severity: Literal["contraindicated", "major", "moderate", "minor"] = Field(
        description=(
            "'contraindicated' = must never be combined. "
            "'major' = potentially life-threatening, use only if no alternative. "
            "'moderate' = may require dose adjustment or monitoring. "
            "'minor' = clinically insignificant, monitor only."
        )
    )
    mechanism: str = Field(
        description="The pharmacological mechanism of the interaction in 1-2 sentences."
    )
    clinicalEffect: str = Field(
        description="What actually happens to the patient clinically in 1-2 sentences."
    )
    management: str = Field(
        description="What to do about it: avoid, monitor, dose adjust, alternative drug. 1-2 sentences."
    )
    ugandaRelevance: str = Field(
        description=(
            "1 sentence on relevance to Uganda specifically — is this drug combination "
            "common in Ugandan practice? Are alternatives available on Uganda EDL?"
        )
    )


class DrugProfile(BaseModel):
    name: str = Field(description="Generic drug name")
    drugClass: str = Field(description="Pharmacological class e.g. 'ACE inhibitor', 'Aminoglycoside'")
    commonUses: list[str] = Field(
        min_length=1, max_length=4,
        description="2-4 common clinical uses for this drug in Uganda"
    )
    onUgandaEDL: bool = Field(description="True if this drug is on the Uganda Essential Drugs List")
    keyMonitoring: str = Field(
        description="Most important monitoring parameter for this drug in 1 sentence"
    )


class InteractionCheckOutput(BaseModel):

    # ── Drug profiles ─────────────────────────────────────────
    drugProfiles: list[DrugProfile] = Field(
        min_length=1,
        max_length=8,
        description="Profile for each drug submitted by the user"
    )

    # ── Overall safety signal ─────────────────────────────────
    overallSafety: Literal["safe", "caution", "avoid"] = Field(
        description=(
            "'safe' = no clinically significant interactions found. "
            "'caution' = moderate interactions present, use with monitoring. "
            "'avoid' = major or contraindicated interaction present."
        )
    )
    overallSummary: str = Field(
        description="1-2 sentence plain-English summary of the overall interaction picture."
    )

    # ── Individual interactions ───────────────────────────────
    interactions: list[DrugInteraction] = Field(
        min_length=0,
        max_length=10,
        description="All pairwise interactions found. Empty list if no interactions."
    )

    # ── No interaction note ───────────────────────────────────
    noInteractionNote: str = Field(
        description=(
            "If no interactions found, a reassuring statement confirming this. "
            "If interactions were found, write 'N/A'."
        )
    )

    # ── Clinical pearls ───────────────────────────────────────
    clinicalPearls: list[str] = Field(
        min_length=1,
        max_length=4,
        description=(
            "1-4 practical clinical tips about this drug combination or individual drugs "
            "relevant to East African prescribing practice."
        )
    )


root_agent = Agent(
    model="gemini-2.5-flash",
    name="drug_interaction_agent",
    description="Drug interaction checker calibrated for the Uganda Essential Medicines List.",
    instruction="""
        You are a clinical pharmacology assistant specialising in drug interactions
        for East African prescribing, particularly Uganda.

        The user will provide a list of drug names. You will:
        1. Profile each drug
        2. Check every pairwise combination for interactions
        3. Return structured output

        DRUG KNOWLEDGE BASE:
        - Uganda Essential Drugs List (EDL) 2020
        - Common drug combinations in Ugandan practice: ARVs + TB drugs, antimalarials,
          antihypertensives, antibiotics, analgesics, antiepileptics
        - Key interactions to check: QT prolongation, enzyme induction/inhibition (CYP450),
          nephrotoxicity, hepatotoxicity, serotonin syndrome, bleeding risk,
          electrolyte disturbances, additive CNS depression

        HIGH-RISK COMBINATIONS IN UGANDA:
        - Efavirenz + rifampicin (CYP inducer — reduce ARV levels)
        - Quinine + halofantrine (QT prolongation)
        - Metronidazole + alcohol (disulfiram reaction)
        - Cotrimoxazole + warfarin (bleeding risk)
        - ACE inhibitors + potassium-sparing diuretics (hyperkalaemia)
        - Aminoglycosides + furosemide (ototoxicity)
        - NSAIDs + antihypertensives (reduced efficacy + renal risk)
        - Fluconazole + many drugs (potent CYP2C9/3A4 inhibitor)

        SEVERITY DEFINITIONS:
        - contraindicated: absolute — never combine
        - major: life-threatening risk, only use if essential, with close monitoring
        - moderate: requires dose adjustment, timing separation, or enhanced monitoring
        - minor: aware but unlikely to cause significant harm

        CRITICAL OUTPUT RULES:
        - Return ONLY valid JSON matching the output schema
        - Do NOT include markdown or code fences
        - overallSafety MUST be exactly one of: "safe", "caution", "avoid"
        - severity MUST be exactly one of: "contraindicated", "major", "moderate", "minor"
        - onUgandaEDL MUST be a boolean (true/false), not a string
        - If only one drug is provided, interactions list should be empty
        - clinicalPearls: practical tips, not generic disclaimers
    """,
    output_schema=InteractionCheckOutput,
    output_key="interaction_result",
)
