from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    applicant_id: int = raw_data.applicant_id
    agent_id: int = raw_data.agent_id
    activity_type: str = raw_data.activity_type
    details: str = raw_data.details
    activity_date: str = convert_to_datetime(raw_data.activity_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "details": details,
        "agent_id": agent_id,
        "created_at": created_at,
        "applicant_id": applicant_id,
        "activity_date": activity_date,
        "activity_type": activity_type,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    applicant_id: int = raw_data.applicant_id
    agent_id: int = raw_data.agent_id
    activity_type: str = raw_data.activity_type
    details: str = raw_data.details
    activity_date: str = convert_to_datetime(raw_data.activity_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "details": details,
            "agent_id": agent_id,
            "created_at": created_at,
            "applicant_id": applicant_id,
            "activity_date": activity_date,
            "activity_type": activity_type,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_applicants_id(db: Session, id: int):

    query = db.query(models.Applicants)
    query = query.filter(and_(models.Applicants.id == id))

    applicants_one = query.first()

    applicants_one = (
        (
            applicants_one.to_dict()
            if hasattr(applicants_one, "to_dict")
            else vars(applicants_one)
        )
        if applicants_one
        else applicants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applicants_one": applicants_one},
    }
    return res


async def post_applicants(db: Session, raw_data: schemas.PostApplicants):
    assigned_agent_id: int = raw_data.assigned_agent_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    email: str = raw_data.email
    lead_source: str = raw_data.lead_source
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "lead_source": lead_source,
        "phone_number": phone_number,
        "assigned_agent_id": assigned_agent_id,
    }
    new_applicants = models.Applicants(**record_to_be_added)
    db.add(new_applicants)
    db.commit()
    db.refresh(new_applicants)
    applicants_inserted_record = new_applicants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applicants_inserted_record": applicants_inserted_record},
    }
    return res


async def put_applicants_id(db: Session, raw_data: schemas.PutApplicantsId):
    id: int = raw_data.id
    assigned_agent_id: int = raw_data.assigned_agent_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    email: str = raw_data.email
    lead_source: str = raw_data.lead_source
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Applicants)
    query = query.filter(and_(models.Applicants.id == id))
    applicants_edited_record = query.first()

    if applicants_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "lead_source": lead_source,
            "phone_number": phone_number,
            "assigned_agent_id": assigned_agent_id,
        }.items():
            setattr(applicants_edited_record, key, value)

        db.commit()
        db.refresh(applicants_edited_record)

        applicants_edited_record = (
            applicants_edited_record.to_dict()
            if hasattr(applicants_edited_record, "to_dict")
            else vars(applicants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applicants_edited_record": applicants_edited_record},
    }
    return res


async def delete_applicants_id(db: Session, id: int):

    query = db.query(models.Applicants)
    query = query.filter(and_(models.Applicants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        applicants_deleted = record_to_delete.to_dict()
    else:
        applicants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applicants_deleted": applicants_deleted},
    }
    return res


async def post_loan_applications(db: Session, raw_data: schemas.PostLoanApplications):
    applicant_id: int = raw_data.applicant_id
    processor_agent_id: int = raw_data.processor_agent_id
    requested_amount: float = raw_data.requested_amount
    term_months: int = raw_data.term_months
    application_status: str = raw_data.application_status
    submission_date: str = convert_to_datetime(raw_data.submission_date)
    decision_date: str = convert_to_datetime(raw_data.decision_date)

    record_to_be_added = {
        "term_months": term_months,
        "applicant_id": applicant_id,
        "decision_date": decision_date,
        "submission_date": submission_date,
        "requested_amount": requested_amount,
        "application_status": application_status,
        "processor_agent_id": processor_agent_id,
    }
    new_loan_applications = models.LoanApplications(**record_to_be_added)
    db.add(new_loan_applications)
    db.commit()
    db.refresh(new_loan_applications)
    loan_applications_inserted_record = new_loan_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_applications_inserted_record": loan_applications_inserted_record
        },
    }
    return res


async def put_loan_applications_id(
    db: Session, raw_data: schemas.PutLoanApplicationsId
):
    id: int = raw_data.id
    applicant_id: int = raw_data.applicant_id
    processor_agent_id: int = raw_data.processor_agent_id
    requested_amount: float = raw_data.requested_amount
    term_months: int = raw_data.term_months
    application_status: str = raw_data.application_status
    submission_date: str = convert_to_datetime(raw_data.submission_date)
    decision_date: str = convert_to_datetime(raw_data.decision_date)

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))
    loan_applications_edited_record = query.first()

    if loan_applications_edited_record:
        for key, value in {
            "id": id,
            "term_months": term_months,
            "applicant_id": applicant_id,
            "decision_date": decision_date,
            "submission_date": submission_date,
            "requested_amount": requested_amount,
            "application_status": application_status,
            "processor_agent_id": processor_agent_id,
        }.items():
            setattr(loan_applications_edited_record, key, value)

        db.commit()
        db.refresh(loan_applications_edited_record)

        loan_applications_edited_record = (
            loan_applications_edited_record.to_dict()
            if hasattr(loan_applications_edited_record, "to_dict")
            else vars(loan_applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_edited_record": loan_applications_edited_record},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_loan_applications(db: Session):

    query = db.query(models.LoanApplications)

    loan_applications_all = query.all()
    loan_applications_all = (
        [new_data.to_dict() for new_data in loan_applications_all]
        if loan_applications_all
        else loan_applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_all": loan_applications_all},
    }
    return res


async def get_applicants(db: Session):

    query = db.query(models.Applicants)

    applicants_all = query.all()
    applicants_all = (
        [new_data.to_dict() for new_data in applicants_all]
        if applicants_all
        else applicants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applicants_all": applicants_all},
    }
    return res


async def delete_loan_applications_id(db: Session, id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_applications_deleted = record_to_delete.to_dict()
    else:
        loan_applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_deleted": loan_applications_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_loan_applications_id(db: Session, id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))

    loan_applications_one = query.first()

    loan_applications_one = (
        (
            loan_applications_one.to_dict()
            if hasattr(loan_applications_one, "to_dict")
            else vars(loan_applications_one)
        )
        if loan_applications_one
        else loan_applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_one": loan_applications_one},
    }
    return res
