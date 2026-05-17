from typing import TypedDict, Literal, Optional, List, Any, Annotated




class state(TypedDict):

    messages: List[dict]


    action: Literal["clarify","recommend", "refine", "compare"]

    retrieved_assessments:Optional[List[dict]]

    needs_recommendation: bool

    final_response: Optional[str]

    retrieval_query: Optional[str]

    
