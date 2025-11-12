"""
Fact Verification Module - Hallucination Reduction
Implements verification techniques to reduce LLM hallucinations
"""

import re
from typing import Dict, Any, List, Tuple
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain


class FactVerifier:
    """
    Fact verification system to reduce hallucinations
    Uses grounding and cross-referencing techniques
    """

    def __init__(self, llm: ChatGoogleGenerativeAI):
        """
        Initialize fact verifier

        Args:
            llm: Language model for verification
        """
        self.llm = llm
        self.verification_chain = self._setup_verification_chain()

    def _setup_verification_chain(self) -> LLMChain:
        """Setup verification chain with specialized prompt"""

        verification_prompt = PromptTemplate(
            input_variables=["claim", "context"],
            template="""You are a fact-checking assistant. Your job is to verify claims against provided context.

Claim to verify: {claim}

Context/Evidence: {context}

Instructions:
1. Analyze if the claim is supported by the evidence
2. Look for contradictions or inconsistencies
3. Consider the source reliability
4. Be critical and precise

Provide your verification in this format:
VERDICT: [SUPPORTED/PARTIALLY_SUPPORTED/NOT_SUPPORTED/INSUFFICIENT_EVIDENCE]
CONFIDENCE: [0-100]%
REASONING: [Your detailed reasoning]
CONCERNS: [Any concerns about accuracy or potential hallucinations]

Verification:"""
        )

        return LLMChain(llm=self.llm, prompt=verification_prompt)

    def verify(self, claim: str, context: str = "") -> str:
        """
        Verify a factual claim

        Args:
            claim: The claim to verify
            context: Supporting context or evidence

        Returns:
            Verification result
        """
        try:
            if not context:
                return (
                    "VERDICT: INSUFFICIENT_EVIDENCE\n"
                    "CONFIDENCE: 0%\n"
                    "REASONING: No context provided for verification. "
                    "Please search for information first.\n"
                    "CONCERNS: Cannot verify claims without evidence."
                )

            result = self.verification_chain.run(claim=claim, context=context)
            return result

        except Exception as e:
            return f"Error during verification: {str(e)}"

    def cross_verify(
        self,
        claim: str,
        sources: List[Dict[str, str]]
    ) -> Dict[str, Any]:
        """
        Cross-verify a claim against multiple sources

        Args:
            claim: Claim to verify
            sources: List of sources with 'content' and 'url' keys

        Returns:
            Cross-verification results
        """
        if not sources:
            return {
                "verdict": "INSUFFICIENT_EVIDENCE",
                "confidence": 0,
                "supporting_sources": 0,
                "contradicting_sources": 0,
                "reasoning": "No sources provided for cross-verification"
            }

        # Combine all sources
        combined_context = "\n\n".join([
            f"Source {i+1} ({source.get('url', 'Unknown')}):\n{source.get('content', '')}"
            for i, source in enumerate(sources)
        ])

        # Verify against combined context
        result = self.verify(claim, combined_context)

        # Parse result
        verdict = self._extract_field(result, "VERDICT")
        confidence = self._extract_confidence(result)

        return {
            "verdict": verdict,
            "confidence": confidence,
            "sources_checked": len(sources),
            "detailed_result": result
        }

    def _extract_field(self, text: str, field: str) -> str:
        """Extract a field from verification result"""
        pattern = f"{field}:\\s*(.+?)(?:\n|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else "UNKNOWN"

    def _extract_confidence(self, text: str) -> int:
        """Extract confidence score from verification result"""
        pattern = r"CONFIDENCE:\s*(\d+)"
        match = re.search(pattern, text, re.IGNORECASE)
        return int(match.group(1)) if match else 0

    def detect_hallucination_patterns(self, text: str) -> Dict[str, Any]:
        """
        Detect common hallucination patterns in generated text

        Args:
            text: Text to analyze

        Returns:
            Dictionary with hallucination indicators
        """
        hallucination_indicators = {
            "vague_language": 0,
            "lack_of_sources": 0,
            "overconfident_claims": 0,
            "concerns": []
        }

        # Check for vague language
        vague_phrases = [
            "some experts say", "it is believed", "many people think",
            "studies show", "research indicates", "it is widely known"
        ]
        for phrase in vague_phrases:
            if phrase.lower() in text.lower():
                hallucination_indicators["vague_language"] += 1
                hallucination_indicators["concerns"].append(
                    f"Vague language detected: '{phrase}'"
                )

        # Check for lack of sources
        url_pattern = r'https?://[^\s]+'
        urls = re.findall(url_pattern, text)
        if len(urls) < 2:
            hallucination_indicators["lack_of_sources"] = 1
            hallucination_indicators["concerns"].append(
                "Few or no sources cited in response"
            )

        # Check for overconfident claims without evidence
        confident_phrases = [
            "definitely", "certainly", "without a doubt", "absolutely",
            "it is proven", "the fact is"
        ]
        for phrase in confident_phrases:
            if phrase.lower() in text.lower():
                hallucination_indicators["overconfident_claims"] += 1
                hallucination_indicators["concerns"].append(
                    f"Overconfident language detected: '{phrase}'"
                )

        # Calculate hallucination risk score
        risk_score = (
            hallucination_indicators["vague_language"] * 10 +
            hallucination_indicators["lack_of_sources"] * 30 +
            hallucination_indicators["overconfident_claims"] * 20
        )

        hallucination_indicators["risk_score"] = min(risk_score, 100)
        hallucination_indicators["risk_level"] = self._get_risk_level(risk_score)

        return hallucination_indicators

    def _get_risk_level(self, score: int) -> str:
        """Determine risk level from score"""
        if score < 20:
            return "LOW"
        elif score < 50:
            return "MEDIUM"
        else:
            return "HIGH"


# Test the verifier
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv

    load_dotenv()

    gemini_api_key = os.getenv("GEMINI_API_KEY")

    if not gemini_api_key:
        print("Error: GEMINI_API_KEY not found")
        exit(1)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-preview-04-17",
        google_api_key=gemini_api_key,
        temperature=0.1,
    )

    verifier = FactVerifier(llm)

    print("Testing Fact Verifier\n")
    print("="*80)

    # Test 1: Verify with context
    print("\nTest 1: Claim Verification")
    print("-"*80)
    claim = "Python was created by Guido van Rossum"
    context = "Python is a programming language that was created by Guido van Rossum in 1991."
    result = verifier.verify(claim, context)
    print(result)

    # Test 2: Hallucination pattern detection
    print("\n\nTest 2: Hallucination Pattern Detection")
    print("-"*80)
    text = "Some experts say that this is definitely the best approach without a doubt."
    patterns = verifier.detect_hallucination_patterns(text)
    print(f"Risk Score: {patterns['risk_score']}")
    print(f"Risk Level: {patterns['risk_level']}")
    print(f"Concerns: {patterns['concerns']}")
