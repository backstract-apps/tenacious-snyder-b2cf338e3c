from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Applicants(BaseModel):
    assigned_agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    lead_source: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadApplicants(BaseModel):
    assigned_agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    lead_source: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LoanApplications(BaseModel):
    applicant_id: Optional[int]=None
    processor_agent_id: Optional[int]=None
    requested_amount: Optional[float]=None
    term_months: Optional[int]=None
    application_status: Optional[str]=None
    submission_date: Optional[Any]=None
    decision_date: Optional[Any]=None


class ReadLoanApplications(BaseModel):
    applicant_id: Optional[int]=None
    processor_agent_id: Optional[int]=None
    requested_amount: Optional[float]=None
    term_months: Optional[int]=None
    application_status: Optional[str]=None
    submission_date: Optional[Any]=None
    decision_date: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    applicant_id: Optional[int]=None
    agent_id: Optional[int]=None
    activity_type: Optional[str]=None
    details: Optional[str]=None
    activity_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadActivities(BaseModel):
    applicant_id: Optional[int]=None
    agent_id: Optional[int]=None
    activity_type: Optional[str]=None
    details: Optional[str]=None
    activity_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostActivities(BaseModel):
    applicant_id: Optional[int]=None
    agent_id: Optional[int]=None
    activity_type: Optional[str]=None
    details: Optional[str]=None
    activity_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    applicant_id: Optional[int]=None
    agent_id: Optional[int]=None
    activity_type: Optional[str]=None
    details: Optional[str]=None
    activity_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplicants(BaseModel):
    assigned_agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    lead_source: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicantsId(BaseModel):
    id: Optional[int]=None
    assigned_agent_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    lead_source: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    applicant_id: Optional[int]=None
    processor_agent_id: Optional[int]=None
    requested_amount: Optional[Any]=None
    term_months: Optional[int]=None
    application_status: Optional[str]=None
    submission_date: Optional[str]=None
    decision_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsId(BaseModel):
    id: Optional[int]=None
    applicant_id: Optional[int]=None
    processor_agent_id: Optional[int]=None
    requested_amount: Optional[Any]=None
    term_months: Optional[int]=None
    application_status: Optional[str]=None
    submission_date: Optional[str]=None
    decision_date: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetApplicantsIdQueryParams(BaseModel):
    """Query parameter validation for get_applicants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApplicantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_applicants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLoanApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_loan_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLoanApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_loan_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
