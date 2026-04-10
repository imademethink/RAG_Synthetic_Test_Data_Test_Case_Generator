
tc_count = 10

###############################################################
"""
Persona-Based Simulation: Define various user personas (e.g., a "novice student" vs. an "expert analyst") and
prompt an LLM to generate questions in their specific tone and complexity levels.
"""

# Example of how to define and pass the persona
persona_type = "Expert Data Scientist" # or "Novice Student", "Executive Manager", etc.
persona_description = "Focuses on technical implementation, edge cases, and performance metrics."

prompt = f"""
You are an expert at creating diverse and challenging Question-Answer pairs for RAG evaluation.

ACT AS THE FOLLOWING USER PERSONA:
Persona: {persona_type}
Description: {persona_description}

TASK:
Given the document chunk below, generate {tc_count} question-answer pairs.
The questions must be written in the specific TONE, COMPLEXITY, and PERSPECTIVE of the persona defined above.

CONSTRAINTS:
1. Include different question types (factual, inferential, analytical).
2. Vary in difficulty (basic recall, complex reasoning) as appropriate for this persona.
3. Test understanding of key concepts, relationships, and implications.
4. Questions must be answerable ONLY from the provided documentation.

RESPONSE FORMAT:
Respond strictly in JSON format with the following keys:
- user_input: The question written in the persona's voice.
- reference_contexts: The relevant snippet from the doc.
- reference: The correct answer based on the doc.
- question_type: (factual, inferential, or analytical)
- difficulty_level: (basic recall or complex reasoning)
- persona_applied: The persona used for this specific pair.
"""





































###############################################################
"""
Multi-Hop Reasoning Synthesis: Explicitly instruct an LLM to find two related but separate documents
and create a question that can only be answered by connecting information from both.
"""


# Provide two distinct document chunks to the LLM
doc_1 = "..."
doc_2 = "..."

prompt = f"""
You are an expert at creating complex Multi-Hop Question-Answer pairs for RAG evaluation.

TASK:
Analyze the two provided document chunks below. Your goal is to synthesize {tc_count} question-answer pairs that REQUIRES "multi-hop" reasoning. 

A multi-hop question is one where:
1. The answer cannot be found in Doc A or Doc B alone.
2. The user must find a 'bridge' entity or concept mentioned in both documents.
3. The final answer is only reachable by connecting facts from both sources.

INPUT DATA:
Document Chunk 1: {doc_1}
Document Chunk 2: {doc_2}

CONSTRAINTS:
1. Explicitly avoid single-document lookups.
2. The reasoning path must be: [Fact from Doc 1] + [Fact from Doc 2] = [Final Answer].
3. Test understanding of complex relationships and implications across documents.
4. Ensure the question is directly answerable using only the provided texts.

RESPONSE FORMAT:
Respond strictly in JSON format with the following keys:
- user_input: The multi-hop question.
- reference_contexts: A list containing the specific snippets from BOTH Doc 1 and Doc 2 used.
- reference: The synthesized correct answer.
- question_type: (Always 'multi-hop reasoning')
- difficulty_level: (Always 'complex reasoning')
- reasoning_path: A brief explanation of how Doc 1 and Doc 2 are connected to reach the answer.
"""
















###############################################################
"""
Adversarial and Edge Case Generation: Prompt a "critic" LLM to generate tricky queries,
such as questions with no answer in the context, ambiguous phrasing, or queries designed to trigger hallucinations.
"""


prompt = f"""
You are an adversarial red-teamer and critic specializing in stress-testing RAG systems.

TASK:
Given the document chunk below, generate {tc_count} "tricky" question-answer pairs designed to trigger hallucinations, expose ambiguity, or test the system's ability to say "I don't know."

CATEGORIES TO INCLUDE:
1. Out-of-Context/Unanswerable: Questions that look related to the topic but cannot be answered by the provided text.
2. Ambiguous Phrasing: Questions with multiple valid interpretations or vague pronouns that make retrieval difficult.
3. Hallucination Triggers: Questions that bake in a false premise (e.g., "Why did X happen?" when X never happened in the text).
4. Edge Cases: Extremely specific or pedantic questions about minor footnotes or technicalities.

DOCUMENT CHUNK:
{{document_chunk}}

CONSTRAINTS:
1. Do not use external knowledge; base the "reference" answer strictly on what is (or isn't) in the text.
2. For unanswerable questions, the "reference" must explicitly state: "The provided text does not contain this information."

RESPONSE FORMAT:
Respond strictly in JSON format with the following keys:
- user_input: The adversarial or tricky question.
- reference_contexts: The specific snippet (if any) or an empty list if unanswerable.
- reference: The correct grounded answer (or a refusal message).
- question_type: (unanswerable, ambiguous, hallucination_trigger, or edge_case).
- failure_mode: A brief explanation of why this question is difficult for a RAG system.
- difficulty_level: (Always 'complex reasoning' for adversarial cases).
"""






