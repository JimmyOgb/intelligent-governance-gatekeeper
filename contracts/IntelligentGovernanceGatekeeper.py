# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json
import typing
class IntelligentGovernanceGatekeeper(gl.Contract):
    has_evaluated: bool
    proposal_title: str
    proposal_description: str
    constitution_url: str
    decision: str
    confidence: u256
    duplicate_flag: u256
    summary: str
    explanation: str
    def __init__(self):
        self.has_evaluated=False
        self.proposal_title=""
        self.proposal_description=""
        self.constitution_url=""
        self.decision=""
        self.confidence=u256(0)
        self.duplicate_flag=u256(0)
        self.summary=""
        self.explanation=""
    @gl.public.write
    def evaluate(self,title:str,description:str,constitution:str,existing_proposals:str):
        if self.has_evaluated:
            raise gl.vm.UserError("Already evaluated")
        def perform_evaluation():
            constitution_text=gl.nondet.web.render(constitution,mode="text")
            task=f'Constitution:{constitution_text} Existing:{existing_proposals} Proposal:{title} {description} Return JSON with decision, confidence, duplicate, summary, explanation'
            return json.loads(gl.nondet.exec_prompt(task).replace("```json","").replace("```",""))
        result=gl.eq_principle.strict_eq(perform_evaluation)
        self.has_evaluated=True
        self.proposal_title=title
        self.proposal_description=description
        self.constitution_url=constitution
        self.decision=str(result.get("decision","ESCALATE"))
        self.confidence=u256(int(result.get("confidence",0)))
        self.duplicate_flag=u256(int(result.get("duplicate",0)))
        self.summary=str(result.get("summary",""))
        self.explanation=str(result.get("explanation",""))
        return {"decision":self.decision}
    @gl.public.view
    def get_result(self)->dict[str,typing.Any]:
        return {"evaluated":self.has_evaluated,"decision":self.decision,"confidence":self.confidence,"duplicate":self.duplicate_flag,"summary":self.summary,"explanation":self.explanation}
