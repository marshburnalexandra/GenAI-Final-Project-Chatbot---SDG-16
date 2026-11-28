"""Validated tool declarations available to the model."""

from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel, ConfigDict, Field, model_validator

from tools.functions import estimate_ordinary_pay, explain_payslip_term, find_official_resource
from tools.retrieval import search_knowledge


class StrictInput(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class SearchInput(StrictInput):
    query: str = Field(min_length=3, max_length=500)


class PayEstimateInput(StrictInput):
    hourly_rate: float = Field(gt=0, le=100000, description="User-provided gross hourly rate in PHP")
    regular_hours: float = Field(ge=0, le=16, description="Regular hours in one ordinary workday, excluding overtime hours")
    night_hours: float = Field(default=0, ge=0, le=12, description="Hours within regular or overtime hours that fall in the applicable night window")
    overtime_hours: float = Field(default=0, ge=0, le=12, description="Overtime hours on an ordinary workday")

    @model_validator(mode="after")
    def night_hours_must_be_worked_hours(self):
        if self.night_hours > self.regular_hours + self.overtime_hours:
            raise ValueError("night_hours cannot exceed regular_hours plus overtime_hours")
        return self


class TermInput(StrictInput):
    term: str = Field(min_length=2, max_length=100)


class ResourceInput(StrictInput):
    query: str = Field(min_length=2, max_length=300)


@dataclass(frozen=True)
class Tool:
    description: str
    inputs: type[BaseModel]
    run: Callable

    def declaration(self, name):
        return {"name": name, "description": self.description, "parameters": self.inputs.model_json_schema()}


TOOLS: dict[str, Tool] = {
    "search_knowledge": Tool(
        "Search the project's small, source-labeled knowledge base about first-job BPO pay and work-time topics. Use this for factual questions; returns up to three passages.",
        SearchInput, search_knowledge,
    ),
    "estimate_ordinary_pay": Tool(
        "Make a clearly labeled educational estimate for ordinary-day regular pay, night differential, and overtime from user-provided hourly rate and hours. Not a legal or payroll determination.",
        PayEstimateInput, estimate_ordinary_pay,
    ),
    "explain_payslip_term": Tool(
        "Explain a known payslip term in beginner-friendly language. Does not validate deductions or personal payroll amounts.",
        TermInput, explain_payslip_term,
    ),
    "find_official_resource": Tool(
        "Find a matching official Philippine government labor information or assistance resource and return its URL.",
        ResourceInput, find_official_resource,
    ),
}
